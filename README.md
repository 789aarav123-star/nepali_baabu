# Nepali Baabu

A tiny, portable AI chat app built in Python for a Class 9 L school showcase in Nepal. It runs straight off a folder on a pendrive with **no pip install and no internet assets**. The front end is served from the Python standard library, and the answers come from your own API keys kept server-side in `config.json`.

Built by Class 9 L: Aarav Chaudhary, Krishab Parajuli, Jeewan Jaishi.

## What it does

- A dark, offline chat interface with a Nepali flag palette (crimson red and lapis blue) and a subtle ambient gradient behind the composer.
- The first greeting is exactly: **I'm Nepali Baabu made in Nepal**.
- A popup on visit says it was built by Class 9 L and the three students.
- Every chat reply is plain text. No LaTeX, no dollar signs, no gibberish math markup. The app converts common LaTeX back to readable text on the client side.
- Settings is a popup; nothing changes until you press **Apply changes**.
- Settings can add a behaviour prompt that replaces the default assistant completely, including its name.

## Offline-first, but not air-gapped

The app itself is offline-portable, but the chat answers still come from Google AI and NVIDIA. That means it needs an API key in `config.json` and it needs HTTPS to work when it talks to those services.

## Certificates (why it works on any computer)

Some Pythons, especially a python.org Python on macOS whose "Install
Certificates" step was never run, ship with no CA bundle at all. On those the app
used to fail with:

    CERTIFICATE_VERIFY_FAILED: unable to get local issuer certificate
    (_ssl.c:1144)

The folder now carries its own CA bundle in `cacert.pem`, and `app.py` verifies
every HTTPS call with that bundle instead of trusting whatever the interpreter
happens to have. Nothing has to be installed, and no environment variables or
administrator rights are needed. Copy the folder to a pendrive and it behaves
the same on any computer with Python 3.8 or newer.

If `cacert.pem` is ever deleted, the app falls back to the interpreter's own
certificate store, which is the old behaviour.

## Running it

From a Terminal inside the extracted folder:

```sh
python3 app.py
```

Open the URL it prints. On macOS you can double-click `Start Nepali Baabu (Mac).command`. On Windows use `Start Nepali Baabu (Windows).bat`.

## API keys

Put your keys in `config.json`, for example:

```json
{
  "google": {
    "api_key": "YOUR_GOOGLE_KEY"
  },
  "nvidia": {
    "api_key": "YOUR_NVIDIA_KEY"
  },
  "port": 8765,
  "models": [
    {
      "id": "gemini-3.5-flash-lite",
      "label": "Gemini 3.5 Flash Lite",
      "provider": "google",
      "note": "Quickest replies"
    }
  ]
}
```

Only keep real keys in `config.json`. If you are sharing the folder, replace them with placeholders.

## Model list

The app lists every chat-capable Gemini model it can see with the Google key, plus the Nemotron models visible with the NVIDIA key. If no keys are set, it falls back to the hardcoded model list in `config.json`.

## Settings

- **Model**: choose a Gemini or Nemotron model.
- **Temperature**: how adventurous the replies are, from steady to lively.
- **Behaviour**: a prompt that replaces the assistant's default personality and name. Leave it empty to use Nepali Baabu again.

## License for the showcase

This is a student showcase build. The code is small on purpose so it can live on a pendrive and start from a folder.
