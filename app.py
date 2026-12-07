#!/usr/bin/env python3
"""
Nepali Baabu - a tiny, portable AI chat app for a school showcase.

Runs on the Python standard library only (no pip install, no internet assets),
so the whole folder can live on a pendrive and start with `python app.py`.

The chat itself is answered by the student's own API keys, kept server-side in
config.json and never sent to the browser.

Built by Class 9 L: Aarav Chaudhary, Krishab Parajuli, Jeewan Jaishi.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import socket
import ssl
import sys
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib import request as urlrequest
from urllib.error import HTTPError, URLError

from ui import FAVICON, PAGE

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(BASE_DIR, "config.json")
CA_BUNDLE = os.path.join(BASE_DIR, "cacert.pem")
DEFAULT_PORT = 8765
_SSL_CONTEXT = None


def ssl_context():
    """The TLS context used for every outbound request.

    A python.org Python whose "Install Certificates" step was never run has no
    CA bundle of its own, which is where

        CERTIFICATE_VERIFY_FAILED: unable to get local issuer certificate
        (_ssl.c:1144)

    comes from. So the app does not trust whatever store the interpreter
    happens to have: it verifies with the cacert.pem that sits next to
    app.py, which makes the folder work from a pendrive on any machine.
    """
    global _SSL_CONTEXT
    if _SSL_CONTEXT is not None:
        return _SSL_CONTEXT
    try:
        _SSL_CONTEXT = ssl.create_default_context(cafile=CA_BUNDLE)
    except (OSError, ssl.SSLError):
        # Bundle missing or unreadable: fall back to the interpreter's store.
        _SSL_CONTEXT = ssl.create_default_context()
    return _SSL_CONTEXT



IDENTITY = (
    "You are Nepali Baabu, an AI chat assistant made by Class 9 L students "
    "(Aarav Chaudhary, Krishab Parajuli and Jeewan Jaishi) for their school "
    "showcase in Nepal. Say plainly that you are a student project if asked. "
    "Write formulas and equations in plain readable text (H2O, CO2, x^2, "
    "3x + 7 = 25). Never use LaTeX, dollar signs, \\text{}, \\frac{} or "
    "similar markup."
)

DEFAULT_STYLE = (
    "You are a friendly study buddy. You help with homework, explain ideas "
    "simply, and write short creative pieces. Keep replies clear and reasonably "
    "short (around 200 words unless asked for more). Use simple Nepali words "
    "when it genuinely helps."
)

SYSTEM_PROMPT = IDENTITY + "\n\n" + DEFAULT_STYLE

MODEL_FALLBACKS = [
    {"id": "gemini-3.5-flash-lite", "label": "Gemini 3.5 Flash Lite", "provider": "google", "note": "Quickest replies"},
    {"id": "gemini-3.5-flash", "label": "Gemini 3.5 Flash", "provider": "google", "note": "Thinking answers"},
    {"id": "nvidia/nemotron-3.5-lightning-30b-a3b", "label": "Nemotron 3.5 Lightning", "provider": "nvidia", "note": "Runs on NVIDIA"},
]


class ProviderError(Exception):
    """A message we are happy to show the student in the chat window."""


# --------------------------------------------------------------------------- #
# Configuration
# --------------------------------------------------------------------------- #

def load_config() -> dict:
    """Read config.json from beside this script (works from any directory)."""
    cfg = {}
    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as fh:
            cfg = json.load(fh)
    except FileNotFoundError:
        cfg = {}
    except (OSError, ValueError) as exc:
        print(f"[nepali-baabu] Could not read config.json: {exc}")

    nvidia = cfg.get("nvidia") or {}
    google = cfg.get("google") or {}

    nvidia_key = str(nvidia.get("api_key") or os.environ.get("NVIDIA_API_KEY") or "").strip()
    google_key = str(google.get("api_key") or os.environ.get("GOOGLE_API_KEY") or "").strip()

    models = cfg.get("models") or MODEL_FALLBACKS
    clean_models = []
    for item in models:
        if not isinstance(item, dict) or not item.get("id"):
            continue
        provider = str(item.get("provider") or "google").lower()
        if provider not in ("google", "nvidia"):
            continue
        ready = bool(google_key) if provider == "google" else bool(nvidia_key)
        clean_models.append({
            "id": str(item["id"]),
            "label": str(item.get("label") or item["id"]),
            "provider": provider,
            "note": str(item.get("note") or ""),
            "ready": ready,
        })

    return {
        "nvidia_key": nvidia_key,
        "google_key": google_key,
        "models": clean_models,
        "system": str(cfg.get("system_prompt") or SYSTEM_PROMPT),
        "port": int(cfg.get("port") or DEFAULT_PORT),
    }


# Models that cannot hold a plain text conversation are hidden from the picker.
GOOGLE_SKIP = (
    "image", "tts", "embed", "lyria", "transcribe", "nano-banana",
    "audio", "realtime", "native-audio", "antigravity", "deep-research",
    "robotics", "veo", "imagen",
)
NVIDIA_SKIP = (
    "embed", "safety", "guard", "retriever", "clip", "calibration",
    "topic-control", "ocr", "translate",
)
_MODEL_CACHE = {"at": 0.0, "models": []}
_MODEL_LOCK = threading.Lock()
MODEL_TTL = 600


def _pretty_model(model_id: str) -> str:
    """'gemini-3.5-flash-lite' -> 'Gemini 3.5 Flash Lite'."""
    name = model_id.split("/")[-1].replace("_", "-")
    words = []
    for token in name.split("-"):
        if not token:
            continue
        if token.lower() == "it":
            words.append("IT")
        elif re.search(r"\d", token):
            words.append(token.upper())
        else:
            words.append(token.capitalize())
    return " ".join(words)


def _get_json(url: str, headers: dict) -> dict:
    req = urlrequest.Request(url, headers=headers)
    with urlrequest.urlopen(req, timeout=25, context=ssl_context()) as response:
        return json.load(response)


def discover_models(cfg: dict) -> list:
    """List every chat-capable Gemini model and every Nemotron model the keys can see."""
    now = time.time()
    with _MODEL_LOCK:
        if _MODEL_CACHE["models"] and now - _MODEL_CACHE["at"] < MODEL_TTL:
            return list(_MODEL_CACHE["models"])

    found = []

    if cfg["google_key"]:
        try:
            data = _get_json(
                "https://generativelanguage.googleapis.com/v1beta/models?pageSize=200",
                {"x-goog-api-key": cfg["google_key"]},
            )
            for item in data.get("models", []):
                model_id = str(item.get("name", "")).split("/")[-1]
                methods = item.get("supportedGenerationMethods") or []
                if not model_id or "generateContent" not in methods:
                    continue
                lowered = model_id.lower()
                if any(skip in lowered for skip in GOOGLE_SKIP):
                    continue
                # Retired 2.5 models are still listed but refuse new keys.
                if "-2.5" in lowered:
                    continue
                found.append({
                    "id": model_id,
                    "label": _pretty_model(model_id),
                    "provider": "google",
                    "note": "Google AI",
                    "ready": True,
                })
        except Exception as exc:  # noqa: BLE001 - listing is best effort
            print(f"[nepali-baabu] Could not list Google models: {exc}")

    if cfg["nvidia_key"]:
        try:
            data = _get_json(
                "https://integrate.api.nvidia.com/v1/models",
                {"Authorization": f"Bearer {cfg['nvidia_key']}"},
            )
            for item in data.get("data", []):
                model_id = str(item.get("id", ""))
                lowered = model_id.lower()
                if "nemotron" not in lowered:
                    continue
                if any(skip in lowered for skip in NVIDIA_SKIP):
                    continue
                found.append({
                    "id": model_id,
                    "label": _pretty_model(model_id),
                    "provider": "nvidia",
                    "note": "NVIDIA",
                    "ready": True,
                })
        except Exception as exc:  # noqa: BLE001 - listing is best effort
            print(f"[nepali-baabu] Could not list NVIDIA models: {exc}")

    if not found:
        found = list(cfg["models"])

    found.sort(key=lambda m: (m["provider"], m["label"].lower()))
    with _MODEL_LOCK:
        _MODEL_CACHE["models"] = list(found)
        _MODEL_CACHE["at"] = now
    return found


def build_system(base: str, behaviour: str) -> str:
    """A behaviour prompt replaces the entire system prompt, name included."""
    behaviour = (behaviour or "").strip()
    if not behaviour:
        return base
    return behaviour


def clean_messages(raw) -> list:
    """Keep only what the providers accept, bounded in size."""
    messages = []
    if not isinstance(raw, list):
        return messages
    for item in raw[-20:]:
        if not isinstance(item, dict):
            continue
        role = str(item.get("role") or "").strip().lower()
        content = item.get("content")
        if role not in ("user", "assistant") or not isinstance(content, str):
            continue
        content = content.strip()
        if not content:
            continue
        messages.append({"role": role, "content": content[:8000]})
    return messages


# --------------------------------------------------------------------------- #
# Providers (streamed with the standard library)
# --------------------------------------------------------------------------- #

def _error_text(exc: HTTPError) -> str:
    try:
        body = exc.read().decode("utf-8", "replace")
    except Exception:  # noqa: BLE001 - best effort only
        body = ""
    detail = ""
    try:
        parsed = json.loads(body)
        if isinstance(parsed, dict):
            err = parsed.get("error")
            if isinstance(err, dict):
                detail = str(err.get("message") or "")
            elif err:
                detail = str(err)
            detail = detail or str(parsed.get("message") or "")
    except ValueError:
        detail = body.strip()[:300]

    if exc.code in (401, 403):
        head = "The API key was refused"
    elif exc.code == 429:
        head = "Too many requests - the API is rate limiting us"
    elif exc.code == 404:
        head = "That model is not available for this key"
    elif exc.code >= 500:
        head = "The AI service had a problem"
    else:
        head = f"The AI service replied with {exc.code}"
    return f"{head}. {detail}".strip()


def _post(url: str, headers: dict, payload: dict, timeout: int = 180):
    body = json.dumps(payload).encode("utf-8")
    req = urlrequest.Request(url, data=body, method="POST")
    for key, value in headers.items():
        req.add_header(key, value)
    req.add_header("Content-Type", "application/json")
    req.add_header("Accept", "text/event-stream")
    return urlrequest.urlopen(req, timeout=timeout, context=ssl_context())


def stream_nvidia(api_key: str, model_id: str, messages: list, system: str, temperature: float = 0.7):
    payload = {
        "model": model_id,
        "messages": [{"role": "system", "content": system}] + messages,
        "stream": True,
        "temperature": temperature,
        "max_tokens": 1200,
    }
    headers = {"Authorization": f"Bearer {api_key}", "User-Agent": "NepaliBaabu/1.0"}
    try:
        response = _post("https://integrate.api.nvidia.com/v1/chat/completions", headers, payload)
    except HTTPError as exc:
        raise ProviderError(_error_text(exc)) from exc
    except URLError as exc:
        raise ProviderError(f"Could not reach NVIDIA: {exc.reason}") from exc
    except socket.timeout as exc:
        raise ProviderError("NVIDIA took too long to answer.") from exc

    with response:
        for raw in response:
            line = raw.decode("utf-8", "replace").strip()
            if not line or not line.startswith("data:"):
                continue
            data = line[5:].strip()
            if data == "[DONE]":
                break
            try:
                chunk = json.loads(data)
            except ValueError:
                continue
            for choice in chunk.get("choices") or []:
                text = (choice.get("delta") or {}).get("content")
                if text:
                    yield text


def stream_google(api_key: str, model_id: str, messages: list, system: str, temperature: float = 0.7):
    contents = [
        {"role": "model" if m["role"] == "assistant" else "user",
         "parts": [{"text": m["content"]}]}
        for m in messages
    ]
    payload = {
        "systemInstruction": {"parts": [{"text": system}]},
        "contents": contents,
        "generationConfig": {"temperature": temperature, "maxOutputTokens": 2048},
    }
    url = (f"https://generativelanguage.googleapis.com/v1beta/models/{model_id}"
           ":streamGenerateContent?alt=sse")
    headers = {"x-goog-api-key": api_key, "User-Agent": "NepaliBaabu/1.0"}
    try:
        response = _post(url, headers, payload)
    except HTTPError as exc:
        raise ProviderError(_error_text(exc)) from exc
    except URLError as exc:
        raise ProviderError(f"Could not reach Google AI: {exc.reason}") from exc
    except socket.timeout as exc:
        raise ProviderError("Google AI took too long to answer.") from exc

    with response:
        for raw in response:
            line = raw.decode("utf-8", "replace").strip()
            if not line or not line.startswith("data:"):
                continue
            data = line[5:].strip()
            if not data or data == "[DONE]":
                continue
            try:
                chunk = json.loads(data)
            except ValueError:
                continue
            for candidate in chunk.get("candidates") or []:
                for part in (candidate.get("content") or {}).get("parts") or []:
                    text = part.get("text")
                    if text:
                        yield text
            feedback = chunk.get("promptFeedback") or {}
            if feedback.get("blockReason"):
                raise ProviderError(
                    "That prompt was blocked by the safety filter. Try rewording it."
                )


# --------------------------------------------------------------------------- #
# HTTP server
# --------------------------------------------------------------------------- #

class NepaliBaabuHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.0"
    server_version = "NepaliBaabu/1.0"

    # -- helpers ----------------------------------------------------------- #

    def log_message(self, fmt, *args):  # keep the console tidy
        if "/favicon" in self.path:
            return
        sys.stdout.write(f"[nepali-baabu] {self.address_string()} {fmt % args}\n")

    def _send_bytes(self, status: int, body: bytes, content_type: str) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        try:
            self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def _send_json(self, status: int, data: dict) -> None:
        self._send_bytes(status, json.dumps(data).encode("utf-8"), "application/json; charset=utf-8")

    def _sse(self, event: dict) -> None:
        chunk = f"data: {json.dumps(event, ensure_ascii=False)}\n\n".encode("utf-8")
        self.wfile.write(chunk)
        self.wfile.flush()

    # -- routes ------------------------------------------------------------ #

    def do_GET(self):  # noqa: N802 - BaseHTTPRequestHandler API
        path = self.path.split("?")[0]
        if path in ("/", "/index.html"):
            self._send_bytes(200, PAGE.encode("utf-8"), "text/html; charset=utf-8")
        elif path == "/favicon.svg":
            self._send_bytes(200, FAVICON.encode("utf-8"), "image/svg+xml")
        elif path == "/api/config":
            cfg = load_config()
            models = discover_models(cfg)
            ready = [m for m in models if m["ready"]]
            preferred = next(
                (m for m in ready if m["id"] == "gemini-3.5-flash-lite"),
                ready[0] if ready else None,
            )
            self._send_json(200, {
                "models": ready,
                "default": preferred["id"] if preferred else "",
                "anyReady": bool(ready),
            })
        elif path == "/healthz":
            self._send_json(200, {"ok": True})
        else:
            self._send_json(404, {"error": "Not found"})

    def do_POST(self):  # noqa: N802 - BaseHTTPRequestHandler API
        if self.path.split("?")[0] != "/api/chat":
            self._send_json(404, {"error": "Not found"})
            return

        try:
            length = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            length = 0
        if length <= 0 or length > 2_000_000:
            self._send_json(400, {"error": "Bad request size"})
            return

        try:
            payload = json.loads(self.rfile.read(length).decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            self._send_json(400, {"error": "Body must be JSON"})
            return

        messages = clean_messages(payload.get("messages"))
        model_id = str(payload.get("model") or "").strip()
        cfg = load_config()

        try:
            temperature = max(0.0, min(2.0, float(payload.get("temperature", 0.7))))
        except (TypeError, ValueError):
            temperature = 0.7
        behaviour = str(payload.get("behaviour") or "")

        models = discover_models(cfg)
        model = next((m for m in models if m["id"] == model_id), None)

        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Accel-Buffering", "no")
        self.end_headers()

        if not messages:
            self._sse({"type": "error", "message": "There was nothing to send."})
            return
        if model is None:
            self._sse({"type": "error", "message": "Pick a model from the list first."})
            return
        if not model["ready"]:
            name = "NVIDIA" if model["provider"] == "nvidia" else "Google AI"
            self._sse({"type": "error",
                       "message": f"No {name} API key is set in config.json yet."})
            return

        system = build_system(cfg["system"], behaviour)
        emitted = False
        try:
            if model["provider"] == "nvidia":
                pieces = stream_nvidia(
                    cfg["nvidia_key"], model["id"], messages, system, temperature)
            else:
                pieces = stream_google(
                    cfg["google_key"], model["id"], messages, system, temperature)
            for piece in pieces:
                emitted = True
                self._sse({"type": "delta", "text": piece})
            if not emitted:
                self._sse({"type": "delta", "text": "The model returned an empty reply. Try again."})
            self._sse({"type": "done"})
        except ProviderError as exc:
            self._sse({"type": "error", "message": str(exc)})
        except (BrokenPipeError, ConnectionResetError):
            # The student pressed Stop or closed the tab - nothing to report.
            return
        except Exception as exc:  # noqa: BLE001 - never crash the server thread
            self._sse({"type": "error", "message": f"Something went wrong: {exc}"})
        return


def _free_port(start: int) -> int:
    for port in range(start, start + 25):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
            probe.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                probe.bind(("127.0.0.1", port))
            except OSError:
                continue
            return port
    return start


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the Nepali Baabu chat app.")
    parser.add_argument("--port", type=int, default=None, help="port to listen on")
    parser.add_argument("--host", default="127.0.0.1", help="address to bind (default 127.0.0.1)")
    parser.add_argument("--open", action="store_true", help="open the browser once the server is ready")
    args = parser.parse_args()

    cfg = load_config()
    port = _free_port(args.port or cfg["port"])
    url = f"http://{args.host}:{port}/"

    try:
        server = ThreadingHTTPServer((args.host, port), NepaliBaabuHandler)
    except OSError as exc:
        print(f"Could not start the server on port {port}: {exc}")
        return 1
    server.daemon_threads = True

    ready = [m["label"] for m in cfg["models"] if m["ready"]]
    print("")
    print("  Nepali Baabu is running")
    print(f"  Open {url}")
    print("")
    print("  Built by Class 9 L: Aarav Chaudhary, Krishab Parajuli, Jeewan Jaishi")
    print(f"  Models ready: {', '.join(ready) if ready else 'none - add an API key to config.json'}")
    print("  Press Ctrl+C to stop.")
    print("")

    if args.open:
        threading.Timer(0.7, lambda: webbrowser.open(url)).start()

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n  Stopped. Dhan'yabaad!")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
