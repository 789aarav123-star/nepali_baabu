"""
The Nepali Baabu interface, written as Python strings.

The whole front end is produced from this module, so the app stays a two-file
Python project that runs offline straight off a pendrive.

Built by Class 9 L: Aarav Chaudhary, Krishab Parajuli, Jeewan Jaishi.
"""

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#e23a4f"/><stop offset=".55" stop-color="#b01c2e"/>
<stop offset="1" stop-color="#4b7bec"/></linearGradient></defs>
<rect width="32" height="32" rx="9" fill="url(#g)"/>
<path d="M16 6c.8 5.6 3 7.8 8.6 8.6-5.6.8-7.8 3-8.6 8.6-.8-5.6-3-7.8-8.6-8.6C13 13.8 15.2 11.6 16 6z" fill="#fff"/>
</svg>"""


PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark">
<title>Nepali Baabu</title>
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<style>
  :root{
    --canvas:#000000;
    --rail:#050608;
    --rail-hover:#0d1118;
    --chip:#0a0f14;
    --chip-hover:#121821;
    --tint:#0d1a33;
    --panel:#050608;
    --card:#080b10;
    --ink:#e9ecf1;
    --ink-2:#a9b2bf;
    --ink-3:#7b8593;
    --line:#161c25;
    --line-soft:#121821;
    --crimson:#e23a4f;
    --crimson-bright:#f45a6e;
    --lapis:#4b7bec;
    --lapis-bright:#7098ff;
    --focus:rgba(107,149,255,.6);
    --rail-w:268px;
    --shadow:0 26px 64px -30px rgba(0,0,0,.95);
  }

  *{box-sizing:border-box}
  html,body{height:100%}
  body{
    margin:0;
    background:var(--canvas);
    color:var(--ink);
    font-family:"Segoe UI","SF Pro Text",-apple-system,BlinkMacSystemFont,Roboto,"Helvetica Neue",Arial,sans-serif;
    font-size:16px;
    -webkit-font-smoothing:antialiased;
    overflow:hidden;
  }
  button{font:inherit;color:inherit;background:none;border:0;cursor:pointer}
  button:focus-visible,a:focus-visible,textarea:focus-visible,input:focus-visible,[tabindex]:focus-visible{
    outline:3px solid var(--focus);outline-offset:2px;border-radius:12px;
  }
  .sr{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}
  svg{display:block}

  /* ---------------------------------------------------------------- shell */
  .app{display:flex;height:100dvh;width:100%}

  .sidebar{
    width:var(--rail-w);flex:0 0 var(--rail-w);
    background:var(--rail);
    display:flex;flex-direction:column;
    padding:14px 12px 12px;
    gap:14px;
    z-index:30;
  }
  .side-head{display:flex;align-items:center;gap:6px;padding:2px 6px 0}
  .brand{
    display:flex;align-items:center;gap:9px;
    font-size:17px;letter-spacing:-.01em;font-weight:600;
    color:var(--ink);text-decoration:none;padding:4px 2px;border-radius:10px;
  }
  .brand .mark{width:22px;height:22px;flex:0 0 22px}
  .new-chat{
    display:flex;align-items:center;gap:10px;
    background:#0a0f14;border:1px solid var(--line);
    border-radius:999px;padding:10px 16px 10px 13px;
    font-size:14px;font-weight:600;color:#e6e9ee;
    transition:background .16s ease,border-color .16s ease;
  }
  .new-chat:hover{background:#121821;border-color:#2a3441}
  .new-chat svg{width:18px;height:18px;color:var(--lapis-bright)}
  .side-scroll{flex:1;overflow-y:auto;padding:2px 0 0;scrollbar-width:thin}
  .side-label{
    margin:6px 10px 8px;font-size:12.5px;font-weight:600;
    color:var(--ink-3);letter-spacing:.01em;
  }
  .chat-list{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:2px}
  .chat-list .empty{margin:0 10px;font-size:13.5px;line-height:1.55;color:var(--ink-3)}
  .chat-row{position:relative;border-radius:999px}
  .chat-open{
    display:flex;align-items:center;gap:10px;width:100%;
    padding:9px 34px 9px 12px;border-radius:999px;
    font-size:14px;color:#ccd4df;text-align:left;
  }
  .chat-open span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .chat-open svg{width:15px;height:15px;flex:0 0 15px;color:var(--ink-3)}
  .chat-row:hover{background:var(--rail-hover)}
  .chat-row.active{background:var(--tint)}
  .chat-row.active .chat-open{font-weight:600;color:#f2f4f8}
  .chat-del{
    position:absolute;top:50%;right:6px;transform:translateY(-50%);
    width:26px;height:26px;border-radius:50%;
    display:grid;place-items:center;color:var(--ink-3);
    opacity:0;transition:opacity .12s ease,background .12s ease;
  }
  .chat-row:hover .chat-del,.chat-del:focus-visible{opacity:1}
  .chat-del:hover{background:#2a3340;color:#e7ebf1}
  .chat-del svg{width:14px;height:14px}

  .side-foot{border-top:1px solid var(--line-soft);padding-top:10px;display:flex;flex-direction:column;gap:2px}
  .side-link{
    display:flex;align-items:center;gap:9px;padding:9px 10px;border-radius:12px;
    font-size:13.5px;color:#c9d1db;text-align:left;
  }
  .side-link:hover{background:var(--rail-hover)}
  .side-link svg{width:16px;height:16px;color:var(--lapis-bright)}
  .badge-9{
    flex:0 0 auto;background:var(--crimson);color:#fff;
    font-size:10.5px;font-weight:700;letter-spacing:.02em;
    padding:3px 7px;border-radius:6px;
  }
  .side-note{margin:0 10px;font-size:11.5px;color:var(--ink-3)}

  /* ---------------------------------------------------------------- main */
  .main{flex:1;min-width:0;display:flex;flex-direction:column;position:relative}

  /* ---------------------------------------------------------------- ambient background */
  .bg-glow{
    position:absolute;inset:0;pointer-events:none;z-index:0;overflow:hidden;
    transition:opacity .7s ease;
  }
  .bg-glow::before,.bg-glow::after{
    content:"";position:absolute;border-radius:50%;    filter:blur(78px);opacity:.7;
  }
  .bg-glow::before{
    top:-22%;left:-10%;width:56%;height:56%;
    background:radial-gradient(circle, rgba(226,58,79,.7) 0%, transparent 62%);
    animation:drift 13s ease-in-out infinite alternate;
  }
  .bg-glow::after{
    bottom:-24%;right:-12%;width:60%;height:60%;
    background:radial-gradient(circle, rgba(75,123,236,.7) 0%, transparent 62%);
    animation:drift 16s ease-in-out infinite alternate-reverse;
  }
  .bg-glow .core{
    position:absolute;inset:0;
    background:
      radial-gradient(ellipse 80% 48% at 50% 26%, rgba(226,58,79,.42), transparent 60%),
      radial-gradient(ellipse 72% 44% at 50% 76%, rgba(75,123,236,.42), transparent 60%);
    filter:blur(34px);opacity:.9;
    animation:pulse 6s ease-in-out infinite;
  }
  @keyframes drift{from{transform:translate(0,0)}to{transform:translate(46px,-34px)}}
  @keyframes pulse{0%,100%{opacity:.7}50%{opacity:1}}
  body.has-messages .bg-glow{opacity:0}
  .chat-view{position:relative;z-index:1;background:transparent}

  .topbar{
    height:62px;flex:0 0 62px;display:flex;align-items:center;gap:10px;
    padding:0 18px 0 20px;
  }
  .topbar-title{display:flex;align-items:center;gap:8px;font-size:14.5px;font-weight:600;color:#dfe4eb}
  .topbar-title .dot{width:7px;height:7px;border-radius:50%;background:linear-gradient(135deg,var(--crimson),var(--lapis))}
  .topbar-right{margin-left:auto;display:flex;align-items:center;gap:8px}
  .status{
    display:inline-flex;align-items:center;gap:7px;
    font-size:12.5px;color:var(--ink-2);
    background:var(--chip);padding:6px 12px;border-radius:999px;
  }
  .status .pip{width:6px;height:6px;border-radius:50%;background:var(--lapis-bright)}
  .status.busy .pip{background:var(--crimson);animation:pulse 1.2s ease-in-out infinite}
  .status.warn .pip{background:var(--crimson)}
  @keyframes pulse{0%,100%{opacity:.35}50%{opacity:1}}
  .icon-btn{
    width:38px;height:38px;border-radius:50%;display:grid;place-items:center;
    color:var(--ink-2);
  }
  .icon-btn:hover{background:var(--chip)}
  .icon-btn svg{width:19px;height:19px}
  .only-mobile{display:none}

  .chat-view{flex:1;display:flex;flex-direction:column;min-height:0}
  .stage{flex:1;overflow-y:auto;overscroll-behavior:contain;scrollbar-width:thin}
  .stage-inner{min-height:100%;display:flex;flex-direction:column;justify-content:center;padding:8px 24px 16px}

  /* ---------------------------------------------------------------- welcome */
  .welcome{max-width:740px;margin:0 auto;width:100%;animation:rise .5s ease both}
  @keyframes rise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
  .greet{
    margin:0 0 14px;
    font-size:clamp(1.9rem,4vw,2.6rem);
    font-weight:500;letter-spacing:-.028em;line-height:1.16;
    max-width:17ch;
    background:linear-gradient(93deg,#ff5a6e 0%,#e23a4f 42%,#6b95ff 100%);
    -webkit-background-clip:text;background-clip:text;color:transparent;
  }
  .greet-sub{margin:0 0 28px;font-size:15.5px;line-height:1.6;color:var(--ink-2);max-width:52ch}
  .suggest{display:grid;grid-template-columns:1fr 1fr;gap:10px}
  .suggest button{
    display:flex;align-items:flex-end;justify-content:space-between;gap:12px;
    background:var(--chip);border:1px solid var(--line-soft);border-radius:16px;
    padding:16px 16px 15px;
    font-size:14.5px;line-height:1.45;color:#d5dce5;text-align:left;
    min-height:78px;transition:background .16s ease,border-color .16s ease;
  }
  .suggest button:hover{background:var(--chip-hover);border-color:#39434f}
  .suggest button svg{width:16px;height:16px;flex:0 0 16px;color:var(--ink-3);margin-bottom:2px}

  /* ---------------------------------------------------------------- thread */
  .thread{
    max-width:820px;margin:0 auto;width:100%;
    display:flex;flex-direction:column;gap:24px;
    padding:10px 4px 6px;
  }
  .msg-user{
    align-self:flex-end;max-width:min(82%,600px);
    background:#0a0f14;border:1px solid var(--line-soft);
    border-radius:20px 20px 6px 20px;
    padding:12px 18px;font-size:15.5px;line-height:1.6;color:#e4e8ee;
    white-space:pre-wrap;word-break:break-word;
  }
  .msg-ai{display:grid;grid-template-columns:26px minmax(0,1fr);gap:14px;align-items:start}
  .gem{
    width:26px;height:26px;border-radius:8px;margin-top:2px;
    background:linear-gradient(140deg,#2a1218,#1a1530 52%,#0f1a30);
    display:grid;place-items:center;
  }
  .gem svg{width:16px;height:16px}
  .ai-body{min-width:0}
  .md{font-size:16px;line-height:1.74;color:#dde2e9;word-break:break-word}
  .md > :first-child{margin-top:0}
  .md > :last-child{margin-bottom:0}
  .md p{margin:0 0 .85em;max-width:72ch}
  .md h2,.md h3,.md h4{margin:1.15em 0 .5em;font-weight:600;letter-spacing:-.01em;line-height:1.3;color:#f1f4f8}
  .md h2{font-size:1.28em}
  .md h3{font-size:1.12em}
  .md h4{font-size:1em}
  .md ul,.md ol{margin:0 0 .9em;padding-left:1.35em;max-width:70ch}
  .md li{margin:.22em 0}
  .md strong{color:#f4f6fa}
  .md code{
    font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;
    font-size:.88em;    background:#0a0f14;border:1px solid var(--line-soft);
    border-radius:6px;padding:1px 5px;color:#e7ecf4;
  }
  .md pre{
    margin:0 0 1em;padding:14px 16px;    background:#05080d;border:1px solid var(--line-soft);
    border-radius:14px;overflow-x:auto;font-size:14px;line-height:1.6;
  }
  .md pre code{background:none;border:0;padding:0;font-size:13.5px}
  .code-block{position:relative;margin:0 0 1em}
  .code-block pre{margin:0}
  .code-copy{
    position:absolute;top:8px;right:8px;z-index:2;
    padding:4px 10px;border-radius:8px;border:1px solid var(--line-soft);
    background:rgba(10,15,20,.85);color:var(--ink-2);font-size:11.5px;
    cursor:pointer;opacity:0;transition:opacity .14s ease,background .14s ease;
  }
  .code-block:hover .code-copy,.code-copy:focus{opacity:1}
  .code-copy:hover{background:#1a2230;color:var(--ink)}
  .md a{color:var(--lapis-bright)}
  .md.error{color:#ff8b9b}
  .msg-actions{display:flex;gap:6px;margin-top:10px;opacity:0;transition:opacity .14s ease}
  .msg-ai:hover .msg-actions,.msg-actions:focus-within{opacity:1}
  .ghost{
    display:inline-flex;align-items:center;gap:6px;
    font-size:12.5px;color:var(--ink-2);
    padding:5px 10px;border-radius:999px;
  }
  .ghost:hover{background:var(--chip)}
  .ghost svg{width:14px;height:14px}
  .typing{display:flex;gap:5px;padding:8px 0}
  .typing span{
    width:7px;height:7px;border-radius:50%;background:#5d6878;
    animation:bob 1.1s ease-in-out infinite;
  }
  .typing span:nth-child(2){animation-delay:.15s}
  .typing span:nth-child(3){animation-delay:.3s}
  @keyframes bob{0%,100%{transform:translateY(0);opacity:.5}50%{transform:translateY(-4px);opacity:1}}

  /* ---------------------------------------------------------------- composer */
  .composer-wrap{flex:0 0 auto;padding:6px 16px 14px}
  .composer-inner{max-width:820px;margin:0 auto;position:relative}
  .composer{
    position:relative;z-index:1;
    background:var(--chip);border:1px solid var(--line-soft);
    border-radius:26px;padding:13px 12px 10px 20px;
    box-shadow:0 0 34px -14px rgba(226,58,79,.45),0 0 34px -14px rgba(75,123,236,.45);
    transition:background .18s ease,border-color .18s ease,box-shadow .18s ease;
  }
  .composer:focus-within{    background:#0a0f14;border-color:#2a3441;box-shadow:0 18px 44px -30px rgba(0,0,0,.95)}
  .composer textarea{
    display:block;width:100%;border:0;background:transparent;resize:none;
    font:inherit;font-size:16px;line-height:1.5;color:var(--ink);
    padding:0 6px 10px 0;max-height:190px;outline:none;
  }
  .composer textarea::placeholder{color:#6f7a88}
  .composer-foot{display:flex;align-items:center;gap:10px;flex-wrap:nowrap}
  .composer-hint{margin-left:auto;font-size:11.5px;color:var(--ink-3);white-space:nowrap}
  .send,.stop{
    width:40px;height:40px;flex:0 0 40px;border-radius:50%;
    display:grid;place-items:center;transition:background .15s ease,opacity .15s ease;
  }
  .send{background:var(--lapis);color:#fff}
  .send:hover{background:var(--lapis-bright)}
  .send:disabled{    background:#1a1f27;color:#6f7885;cursor:default}
  .send svg{width:19px;height:19px}
  .stop{background:var(--crimson);color:#fff;display:none}
  .stop:hover{background:var(--crimson-bright)}
  .stop svg{width:13px;height:13px}
  body.busy .send{display:none}
  body.busy .stop{display:grid}
  .disclaimer{margin:9px 0 0;text-align:center;font-size:11.5px;color:var(--ink-3)}

  /* ---------------------------------------------------------------- settings */
  .settings-panel{
    width:min(680px,100%);max-height:min(88vh,880px);overflow-y:auto;
    background:var(--panel);border:1px solid var(--line);
    border-radius:24px;padding:24px 26px 22px;
    box-shadow:var(--shadow);scrollbar-width:thin;
    animation:modalIn .26s cubic-bezier(.2,.7,.3,1) both;
  }
  .settings-panel:focus{outline:none}
  .settings-head{display:flex;align-items:flex-start;justify-content:space-between;gap:14px;padding:0 0 18px}
  .settings-head h1{margin:2px 0 4px;font-size:23px;font-weight:600;letter-spacing:-.02em;color:#f2f5f9}
  .settings-sub{margin:0;font-size:13.5px;line-height:1.5;color:var(--ink-2)}
  .card{
    background:var(--card);border:1px solid var(--line);
    border-radius:18px;padding:20px 22px 22px;margin-bottom:14px;
  }
  .card h2{margin:0 0 4px;font-size:15px;font-weight:600;letter-spacing:-.01em;color:#e7ebf2}
  .hint{margin:0 0 14px;font-size:13px;line-height:1.6;color:var(--ink-2)}
  .hint.muted{color:var(--ink-3)}
  .card-row{display:flex;align-items:center;justify-content:space-between;gap:12px}
  .temp-out{
    font-size:13px;font-weight:600;color:#b7cbff;
    background:var(--tint);border:1px solid #2b3d61;
    border-radius:999px;padding:4px 11px;min-width:46px;text-align:center;
  }
  .slider{
    -webkit-appearance:none;appearance:none;display:block;
    width:100%;height:6px;border-radius:999px;margin:14px 0 10px;
    background:linear-gradient(90deg,var(--crimson) 0%,#b01c2e 46%,var(--lapis) 100%);
    cursor:pointer;
  }
  .slider::-webkit-slider-thumb{
    -webkit-appearance:none;width:22px;height:22px;border-radius:50%;
    background:#f4f6fa;border:3px solid var(--lapis);
    box-shadow:0 2px 8px rgba(0,0,0,.55);cursor:grab;
  }
  .slider::-moz-range-thumb{
    width:18px;height:18px;border-radius:50%;
    background:#f4f6fa;border:3px solid var(--lapis);
    box-shadow:0 2px 8px rgba(0,0,0,.55);cursor:grab;
  }
  .slider:focus-visible{outline:3px solid var(--focus);outline-offset:6px;border-radius:999px}
  .scale{display:flex;justify-content:space-between;font-size:11.5px;color:var(--ink-3)}

  .model-groups{display:flex;flex-direction:column;gap:16px;margin-top:6px}
  .group-label{
    margin:0 0 6px;font-size:11.5px;font-weight:600;letter-spacing:.02em;
    color:#ff8291;
  }
  .group-label.nvidia{color:#8fb0ff}
  .model-opt{
    display:flex;align-items:center;gap:10px;width:100%;
    padding:9px 10px;border-radius:12px;text-align:left;
    border:1px solid transparent;transition:background .14s ease,border-color .14s ease;
  }
      .model-opt:hover{background:#0a0f14}
      .model-opt[aria-checked="true"]{background:#0d1a33;border-color:#2f4a78}
  .model-opt .m-text{display:flex;flex-direction:column;gap:1px;min-width:0}
  .model-opt .m-name{font-size:13.5px;font-weight:500;color:#e3e7ee;overflow:hidden;text-overflow:ellipsis}
  .model-opt .m-id{font-size:11px;color:var(--ink-3);overflow:hidden;text-overflow:ellipsis}
  .model-opt .m-tick{margin-left:auto;width:18px;height:18px;color:var(--lapis-bright);opacity:0;flex:0 0 18px}
  .model-opt[aria-checked="true"] .m-tick{opacity:1}
  .model-list{max-height:300px;overflow-y:auto;padding-right:4px;scrollbar-width:thin}

  .behaviour{
    display:block;width:100%;resize:vertical;min-height:118px;
    border:1px solid var(--line);border-radius:14px;    background:#05080d;
    padding:12px 14px;font:inherit;font-size:14px;line-height:1.6;color:var(--ink);
  }
  .behaviour::placeholder{color:#6d7785}
  .behaviour:focus{    background:#0a0f14;border-color:#2a3a55;outline:none}
  .behaviour-foot{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-top:8px}
  .behaviour-foot .hint{margin:0}

  .settings-actions{
    display:flex;align-items:center;gap:10px;
    border-top:1px solid var(--line-soft);padding-top:16px;margin-top:4px;
  }
  .btn-primary{
    background:var(--crimson);color:#fff;font-size:14px;font-weight:600;
    padding:11px 22px;border-radius:999px;
  }
  .btn-primary:hover{background:var(--crimson-bright)}
  .btn-quiet{
    border:1px solid var(--line);color:var(--ink-2);
    font-size:14px;font-weight:500;padding:10px 18px;border-radius:999px;
  }
  .btn-quiet:hover{background:var(--chip);color:var(--ink)}
  .settings-note{margin:12px 0 0;font-size:12px;color:var(--ink-3)}

  /* ---------------------------------------------------------------- modal */
  .modal-backdrop{
    position:fixed;inset:0;z-index:80;display:grid;place-items:center;
    padding:20px;background:rgba(4,7,12,.68);
    -webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px);
  }
  .modal-backdrop[hidden]{display:none}
  .modal{
    width:min(462px,100%);    background:#080b10;border:1px solid var(--line);
    border-radius:24px;padding:28px 28px 24px;box-shadow:var(--shadow);
    animation:modalIn .28s cubic-bezier(.2,.7,.3,1) both;
  }
  @keyframes modalIn{from{opacity:0;transform:translateY(14px) scale(.985)}to{opacity:1;transform:none}}
  .modal:focus{outline:none}
  .modal .gem-lg{
    width:42px;height:42px;border-radius:13px;
    background:linear-gradient(140deg,#2a1218,#1a1530 52%,#0f1a30);
    display:grid;place-items:center;margin-bottom:16px;
  }
  .modal .gem-lg svg{width:24px;height:24px}
  .modal-kicker{display:flex;align-items:center;gap:8px;margin-bottom:10px}
  .modal h2{margin:0 0 8px;font-size:23px;font-weight:600;letter-spacing:-.022em;line-height:1.2;color:#f4f6fa}
  .modal .lede{margin:0 0 18px;font-size:14.5px;line-height:1.6;color:var(--ink-2)}
  .makers{list-style:none;margin:0 0 16px;padding:0;display:flex;flex-direction:column;gap:8px}
  .makers li{display:flex;align-items:center;gap:11px;font-size:14.5px;color:#dbe1e9}
  .avatar{
    width:30px;height:30px;flex:0 0 30px;border-radius:50%;
    display:grid;place-items:center;
    font-size:11.5px;font-weight:700;letter-spacing:.01em;
  }
  .avatar.a{background:#3a1d24;color:#ff9aa8}
  .avatar.b{background:#1b2742;color:#a9c3ff}
  .avatar.c{background:#33202b;color:#f0a7c0}
  .modal .class-line{
    display:flex;align-items:center;gap:9px;margin:0 0 20px;
    font-size:13px;color:var(--ink-2);
    border-top:1px solid var(--line);padding-top:16px;
  }
  .modal-actions{display:flex;align-items:center;gap:10px}
  .modal-note{margin:14px 0 0;font-size:11.5px;line-height:1.55;color:var(--ink-3)}
  .modal .btn-primary{background:var(--crimson)}
  .modal .btn-primary:hover{background:var(--crimson-bright)}

  /* ---------------------------------------------------------------- responsive */
  .scrim{display:none}
  @media (max-width:900px){
    .sidebar{
      position:fixed;inset:0 auto 0 0;width:280px;flex-basis:280px;
      transform:translateX(-102%);transition:transform .24s cubic-bezier(.2,.7,.3,1);
      box-shadow:0 0 50px rgba(0,0,0,.7);
    }
    .app.nav-open .sidebar{transform:none}
    .app.nav-open .scrim{display:block;position:fixed;inset:0;background:rgba(4,7,12,.6);z-index:25}
    .only-mobile{display:grid}
    .topbar{padding:0 10px 0 8px;height:56px;flex-basis:56px}
    .stage-inner{padding:18px 16px 12px;justify-content:flex-start}
    .suggest{grid-template-columns:1fr}
    .composer-hint{display:none}
    .thread{padding:4px 0 6px;gap:20px}
    .msg-user{max-width:88%}
    .msg-actions{opacity:1}
    .modal{padding:24px 22px 22px;border-radius:20px}
    .settings-panel{padding:20px 18px;max-height:92vh;border-radius:20px}
    .card{padding:18px}
    .model-list{max-height:none}
  }
  @media (max-width:420px){
    .greet{font-size:1.72rem;max-width:16ch}
    .suggest button{min-height:0;padding:13px 14px;font-size:14px}
  }
  @media (prefers-reduced-motion:reduce){
    *,*::before,*::after{animation-duration:.001ms !important;animation-iteration-count:1 !important;transition-duration:.001ms !important}
  }
</style>
</head>
<body>
<div class="app" id="app">
  <aside class="sidebar" aria-label="Chats">
    <div class="side-head">
      <a class="brand" href="#" id="brandHome">
        <svg class="mark" viewBox="0 0 32 32" aria-hidden="true">
          <defs><linearGradient id="bm" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0" stop-color="#e23a4f"/><stop offset=".55" stop-color="#b01c2e"/>
            <stop offset="1" stop-color="#4b7bec"/></linearGradient></defs>
          <rect width="32" height="32" rx="9" fill="url(#bm)"/>
          <path d="M16 6c.8 5.6 3 7.8 8.6 8.6-5.6.8-7.8 3-8.6 8.6-.8-5.6-3-7.8-8.6-8.6C13 13.8 15.2 11.6 16 6z" fill="#fff"/>
        </svg>
        Nepali Baabu
      </a>
    </div>

    <button class="new-chat" id="newChat" type="button">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true">
        <path d="M12 5v14M5 12h14"/>
      </svg>
      New chat
    </button>

    <div class="side-scroll">
      <p class="side-label">Recent</p>
      <ul class="chat-list" id="chatList"></ul>
    </div>

    <div class="side-foot">
      <button class="side-link" id="settingsBtn" type="button">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <circle cx="12" cy="12" r="3.2"/>
          <path d="M19.4 14.2a1.7 1.7 0 0 0 .34 1.87l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.7 1.7 0 0 0-1.87-.34 1.7 1.7 0 0 0-1.03 1.56V20a2 2 0 1 1-4 0v-.1A1.7 1.7 0 0 0 8.9 18.3a1.7 1.7 0 0 0-1.87.34l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.7 1.7 0 0 0 .34-1.87 1.7 1.7 0 0 0-1.56-1.03H2.8a2 2 0 1 1 0-4H3a1.7 1.7 0 0 0 1.56-1.03 1.7 1.7 0 0 0-.34-1.87l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.7 1.7 0 0 0 1.87.34H9a1.7 1.7 0 0 0 1.03-1.56V2.8a2 2 0 1 1 4 0V3a1.7 1.7 0 0 0 1.03 1.56 1.7 1.7 0 0 0 1.87-.34l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.7 1.7 0 0 0-.34 1.87V9c.2.62.78 1.03 1.56 1.03h.1a2 2 0 1 1 0 4H20a1.7 1.7 0 0 0-1.56 1.03z"/>
        </svg>
        Settings
      </button>
      <button class="side-link" id="creditsBtn" type="button">
        <span class="badge-9">9 L</span>
        Built by Class 9 L
      </button>
      <p class="side-note">School showcase build</p>
    </div>
  </aside>

  <div class="scrim" id="scrim" aria-hidden="true"></div>

  <main class="main">
    <div class="bg-glow" id="bgGlow" aria-hidden="true"><div class="core"></div></div>
    <header class="topbar">
      <button class="icon-btn only-mobile" id="openNav" type="button" aria-label="Open chat list">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true">
          <path d="M4 7h16M4 12h16M4 17h16"/>
        </svg>
      </button>
      <div class="topbar-title"><span class="dot" aria-hidden="true"></span> Nepali Baabu</div>
      <div class="topbar-right">
        <span class="status" id="status"><span class="pip" aria-hidden="true"></span><span id="statusText">Ready</span></span>
        <button class="icon-btn" id="settingsTop" type="button" aria-label="Settings">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <circle cx="12" cy="12" r="3.2"/>
            <path d="M19.4 14.2a1.7 1.7 0 0 0 .34 1.87l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.7 1.7 0 0 0-1.87-.34 1.7 1.7 0 0 0-1.03 1.56V20a2 2 0 1 1-4 0v-.1A1.7 1.7 0 0 0 8.9 18.3a1.7 1.7 0 0 0-1.87.34l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.7 1.7 0 0 0 .34-1.87 1.7 1.7 0 0 0-1.56-1.03H2.8a2 2 0 1 1 0-4H3a1.7 1.7 0 0 0 1.56-1.03 1.7 1.7 0 0 0-.34-1.87l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.7 1.7 0 0 0 1.87.34H9a1.7 1.7 0 0 0 1.03-1.56V2.8a2 2 0 1 1 4 0V3a1.7 1.7 0 0 0 1.03 1.56 1.7 1.7 0 0 0 1.87-.34l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.7 1.7 0 0 0-.34 1.87V9c.2.62.78 1.03 1.56 1.03h.1a2 2 0 1 1 0 4H20a1.7 1.7 0 0 0-1.56 1.03z"/>
          </svg>
        </button>
      </div>
    </header>

    <div class="chat-view" id="chatView">
      <div class="stage" id="stage">
        <div class="stage-inner">
          <section class="welcome" id="welcome">
            <h1 class="greet">I'm Nepali Baabu made in Nepal</h1>
            <p class="greet-sub">Homework, explanations and quick writing — ask in English or Nepali and we will work it out together.</p>
            <div class="suggest" id="suggest"></div>
          </section>

          <div class="thread" id="thread" hidden aria-live="polite"></div>
        </div>
      </div>

      <div class="composer-wrap">
        <div class="composer-inner">
          <form class="composer" id="composer" autocomplete="off">
            <label class="sr" for="input">Message Nepali Baabu</label>
            <textarea id="input" rows="1" placeholder="Ask Nepali Baabu" enterkeyhint="send"></textarea>
            <div class="composer-foot">
              <span class="composer-hint">Enter to send · Shift + Enter for a new line</span>
              <button class="send" id="send" type="submit" aria-label="Send message">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                  <path d="M12 19V5M5.5 11.5 12 5l6.5 6.5"/>
                </svg>
              </button>
              <button class="stop" id="stop" type="button" aria-label="Stop generating">
                <svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="6" y="6" width="12" height="12" rx="2"/></svg>
              </button>
            </div>
          </form>
          <p class="disclaimer">Nepali Baabu can make mistakes. Check important answers.</p>
        </div>
      </div>
    </div>
  </main>
</div>

<div class="modal-backdrop" id="settingsModal" hidden>
  <div class="settings-panel" role="dialog" aria-modal="true" aria-labelledby="settingsTitle" tabindex="-1" id="settingsCard">
    <div class="settings-head">
      <div>
        <h1 id="settingsTitle">Settings</h1>
        <p class="settings-sub">Model, temperature and behaviour. Saved in this browser.</p>
      </div>
      <button class="icon-btn" id="settingsClose" type="button" aria-label="Close settings">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>
      </button>
    </div>

    <section class="card">
      <h2>Model</h2>
      <p class="hint">Gemini models use your Google AI key. Nemotron models run on NVIDIA.</p>
      <div class="model-groups" id="modelGroups"></div>
      <p class="hint muted" id="modelsEmpty" hidden>No models could be listed. Check the API keys in config.json and restart the app.</p>
    </section>

    <section class="card">
      <div class="card-row">
        <h2>Temperature</h2>
        <output class="temp-out" id="tempOut" for="temp">0.7</output>
      </div>
      <p class="hint">How adventurous the answers are. Steady at 0, lively at 2.</p>
      <input class="slider" id="temp" type="range" min="0" max="2" step="0.1" value="0.7" aria-label="Temperature">
      <div class="scale"><span>Steady</span><span>Lively</span></div>
    </section>

    <section class="card">
      <h2>Behaviour</h2>
      <p class="hint">Your prompt replaces the assistant completely — its name, personality and answer style. Leave it empty to use Nepali Baabu.</p>
      <textarea class="behaviour" id="behaviour" rows="5"
        placeholder="For example: Answer in short bullet points, and always end with a Nepali proverb."></textarea>
      <div class="behaviour-foot">
        <span class="hint muted" id="behaviourCount">0 characters</span>
        <button class="ghost" id="behaviourClear" type="button">Clear</button>
      </div>
    </section>

    <div class="settings-actions">
      <button class="btn-primary" id="settingsApply" type="button">Apply changes</button>
      <button class="btn-quiet" id="settingsCancel" type="button">Cancel</button>
    </div>
    <p class="settings-note">Nothing changes until you press Apply changes.</p>
  </div>
</div>

<div class="modal-backdrop" id="creditsModal" hidden>
  <div class="modal" role="dialog" aria-modal="true" aria-labelledby="creditsTitle" tabindex="-1" id="creditsCard">
    <div class="gem-lg" aria-hidden="true">
      <svg viewBox="0 0 24 24">
        <defs><linearGradient id="mm" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stop-color="#e23a4f"/><stop offset=".55" stop-color="#b01c2e"/>
          <stop offset="1" stop-color="#4b7bec"/></linearGradient></defs>
        <path d="M12 3c.6 5.1 2.4 6.9 7.5 7.5-5.1.6-6.9 2.4-7.5 7.5-.6-5.1-2.4-6.9-7.5-7.5C9.6 9.9 11.4 8.1 12 3z" fill="url(#mm)"/>
      </svg>
    </div>

    <div class="modal-kicker"><span class="badge-9">Class 9 L</span></div>
    <h2 id="creditsTitle">Nepali Baabu</h2>
    <p class="lede">A chat assistant we built in Python for our school showcase. It runs from a folder on a pendrive, and every answer comes from your own API keys.</p>

    <ul class="makers">
      <li><span class="avatar a" aria-hidden="true">AC</span> Aarav Chaudhary</li>
      <li><span class="avatar b" aria-hidden="true">KP</span> Krishab Parajuli</li>
      <li><span class="avatar c" aria-hidden="true">JJ</span> Jeewan Jaishi</li>
    </ul>

    <p class="class-line">Built by Class 9 L students</p>

    <div class="modal-actions">
      <button class="btn-primary" id="creditsClose" type="button">Start chatting</button>
    </div>
    <p class="modal-note">Ask one question to begin. Chats stay in this browser only.</p>
  </div>
</div>

<script>
(function () {
  "use strict";

  var SPARK = '<svg viewBox="0 0 24 24" aria-hidden="true"><defs><linearGradient id="sp" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e23a4f"/><stop offset=".55" stop-color="#b01c2e"/><stop offset="1" stop-color="#4b7bec"/></linearGradient></defs><path d="M12 3c.6 5.1 2.4 6.9 7.5 7.5-5.1.6-6.9 2.4-7.5 7.5-.6-5.1-2.4-6.9-7.5-7.5C9.6 9.9 11.4 8.1 12 3z" fill="url(#sp)"/></svg>';
  var CHATS_KEY = "nb.chats.v1";
  var SETTINGS_KEY = "nb.settings.v2";
  var TICK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12 5 5 9-10"/></svg>';

  var el = {
    app: document.getElementById("app"),
    chatList: document.getElementById("chatList"),
    thread: document.getElementById("thread"),
    welcome: document.getElementById("welcome"),
    suggest: document.getElementById("suggest"),
    stage: document.getElementById("stage"),
    form: document.getElementById("composer"),
    input: document.getElementById("input"),
    send: document.getElementById("send"),
    stop: document.getElementById("stop"),
    status: document.getElementById("status"),
    statusText: document.getElementById("statusText"),
    modal: document.getElementById("creditsModal"),
    modalCard: document.getElementById("creditsCard"),
    navOpen: document.getElementById("openNav"),
    scrim: document.getElementById("scrim"),
    settingsModal: document.getElementById("settingsModal"),
    settingsCard: document.getElementById("settingsCard"),
    settingsClose: document.getElementById("settingsClose"),
    settingsApply: document.getElementById("settingsApply"),
    settingsCancel: document.getElementById("settingsCancel"),
    modelGroups: document.getElementById("modelGroups"),
    modelsEmpty: document.getElementById("modelsEmpty"),
    temp: document.getElementById("temp"),
    tempOut: document.getElementById("tempOut"),
    behaviour: document.getElementById("behaviour"),
    behaviourCount: document.getElementById("behaviourCount"),
    behaviourClear: document.getElementById("behaviourClear")
  };

  var chats = read(CHATS_KEY, []);
  var activeId = null;
  var models = [];
  var controller = null;
  var delayer = null;

  // settings = what the chat uses; draft = what the settings panel is editing.
  var settings = read(SETTINGS_KEY, null) || {};
  if (typeof settings.model !== "string") settings.model = "";
  var storedTemp = parseFloat(settings.temperature);
  settings.temperature = isFinite(storedTemp) ? Math.min(2, Math.max(0, storedTemp)) : 0.7;
  if (typeof settings.behaviour !== "string") settings.behaviour = "";
  var draft = null;

  var SUGGESTIONS = [
    "Explain photosynthesis like I'm in Class 9",
    "Write a short poem about the Himalayas",
    "Help me practise Nepali greetings",
    "Solve 3x + 7 = 25 step by step"
  ];

  // ------------------------------------------------------------ storage
  function read(key, fallback) {
    try {
      var raw = localStorage.getItem(key);
      return raw ? JSON.parse(raw) : fallback;
    } catch (e) {
      return fallback;
    }
  }
  function write(key, value) {
    try { localStorage.setItem(key, JSON.stringify(value)); } catch (e) { /* private mode */ }
  }
  function saveChats() {
    chats = chats.slice(0, 60);
    write(CHATS_KEY, chats);
  }
  function saveSettings() {
    write(SETTINGS_KEY, settings);
  }
  function cloneSettings(source) {
    return {
      model: source.model,
      temperature: source.temperature,
      behaviour: source.behaviour
    };
  }
  function editing() {
    return draft || settings;
  }

  // ------------------------------------------------------------ markdown
  function escapeHtml(text) {
    return text.replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function inline(text) {
    return text
      .replace(/`([^`]+)`/g, "<code>$1</code>")
      .replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>")
      .replace(/(^|[\s(])\*([^*\n]+)\*/g, "$1<em>$2</em>");
  }
  // ------------------------------------------------------------ plain-text maths
  // Models sometimes answer with LaTeX ($H_2O$, \text{}, \frac{}). Turn it into
  // something a Class 9 student can read instead of showing raw symbols.
  var SUBSCRIPT = {
    "0": "\u2080", "1": "\u2081", "2": "\u2082", "3": "\u2083", "4": "\u2084",
    "5": "\u2085", "6": "\u2086", "7": "\u2087", "8": "\u2088", "9": "\u2089",
    "+": "\u208a", "-": "\u208b", "=": "\u208c", "(": "\u208d", ")": "\u208e",
    "a": "\u2090", "e": "\u2091", "h": "\u2095", "i": "\u1d62", "k": "\u2096",
    "l": "\u2097", "m": "\u2098", "n": "\u2099", "o": "\u2092", "p": "\u209a",
    "r": "\u1d63", "s": "\u209b", "t": "\u209c", "u": "\u1d64", "v": "\u1d65",
    "x": "\u2093"
  };
  var SUPERSCRIPT = {
    "0": "\u2070", "1": "\u00b9", "2": "\u00b2", "3": "\u00b3", "4": "\u2074",
    "5": "\u2075", "6": "\u2076", "7": "\u2077", "8": "\u2078", "9": "\u2079",
    "+": "\u207a", "-": "\u207b", "=": "\u207c", "(": "\u207d", ")": "\u207e",
    "n": "\u207f", "i": "\u2071"
  };

  function mapScript(text, table) {
    var out = "";
    for (var i = 0; i < text.length; i++) {
      var ch = text.charAt(i);
      out += table[ch] || ch;
    }
    return out;
  }

  function demathLine(line) {
    return line
      .replace(/\\frac\{([^{}]+)\}\{([^{}]+)\}/g, "$1/$2")
      .replace(/\\xrightarrow\{((?:[^{}]|\{[^{}]*\})*)\}/g, " \u2014$1\u2192 ")
      .replace(/\\xrightarrow/g, "\u2192")
      .replace(/\^\\circ/g, "\u00b0")
      .replace(/\\circ/g, "\u00b0")
      .replace(/\\(?:text|mathrm|mathbf|mathit|operatorname)\{([^{}]*)\}/g, "$1")
      .replace(/\\left|\\right/g, "")
      .replace(/\\times/g, "\u00d7")
      .replace(/\\cdot/g, "\u00b7")
      .replace(/\\pm/g, "\u00b1")
      .replace(/\\approx/g, "\u2248")
      .replace(/\\neq/g, "\u2260")
      .replace(/\\leq?/g, "\u2264")
      .replace(/\\geq?/g, "\u2265")
      .replace(/\\rightarrow|\\to(?![a-zA-Z])/g, "\u2192")
      .replace(/\\degree/g, "\u00b0")
      .replace(/\\[,;:!\s]/g, " ")
      .replace(/\\\$|\\&|\\%/g, function (m) { return m.charAt(1); })
      .replace(/\\\(|\\\)|\\\[|\\\]/g, "")
      .replace(/_\{([^{}]+)\}/g, function (m, g) { return mapScript(g, SUBSCRIPT); })
      .replace(/_([0-9])/g, function (m, g) { return mapScript(g, SUBSCRIPT); })
      .replace(/\^\{([^{}]+)\}/g, function (m, g) { return mapScript(g, SUPERSCRIPT); })
      .replace(/\^([0-9])/g, function (m, g) { return mapScript(g, SUPERSCRIPT); })
      .replace(/\\[a-zA-Z]+/g, "");
  }

  function demath(source) {
    var parts = source.split(/(```[\s\S]*?```)/g);
    for (var i = 0; i < parts.length; i++) {
      if (parts[i].indexOf("```") === 0) continue;  // leave code blocks alone
      var block = parts[i]
        .replace(/\$\$([\s\S]*?)\$\$/g, function (m, inner) { return demathLine(inner.trim()); })
        .replace(/\$([^$\n]+)\$/g, function (m, inner) { return demathLine(inner); });
      parts[i] = block.split("\n").map(demathLine).join("\n");
    }
    return parts.join("");
  }
  // ------------------------------------------------------------ end maths

  function renderMarkdown(source) {
    var lines = escapeHtml(demath(source || "")).split("\n");
    var out = "", list = null, inCode = false, code = [];
    function closeList() {
      if (list) { out += "</" + list + ">"; list = null; }
    }
    for (var i = 0; i < lines.length; i++) {
      var raw = lines[i];
      if (raw.trim().indexOf("```") === 0) {
        if (inCode) { out += "<pre><code>" + code.join("\n") + "</code></pre>"; inCode = false; code = []; }
        else { closeList(); inCode = true; }
        continue;
      }
      if (inCode) { code.push(raw); continue; }
      if (!raw.trim()) { closeList(); continue; }

      var numbered = raw.match(/^\s*\d+[.)]\s+(.*)$/);
      var bullet = raw.match(/^\s*[-*\u2022]\s+(.*)$/);
      if (numbered || bullet) {
        var tag = numbered ? "ol" : "ul";
        if (list !== tag) { closeList(); out += "<" + tag + ">"; list = tag; }
        out += "<li>" + inline((numbered || bullet)[1]) + "</li>";
        continue;
      }
      closeList();

      var heading = raw.match(/^(#{1,3})\s+(.*)$/);
      if (heading) {
        var level = heading[1].length + 1;
        out += "<h" + level + ">" + inline(heading[2]) + "</h" + level + ">";
        continue;
      }
      out += "<p>" + inline(raw) + "</p>";
    }
    if (inCode && code.length) out += "<pre><code>" + code.join("\n") + "</code></pre>";
    closeList();
    return out;
  }

  function addCodeCopyButtons(root) {
    if (!root) return;
    var pres = root.querySelectorAll("pre");
    for (var i = 0; i < pres.length; i++) {
      (function (pre) {
        if (pre.parentNode && pre.parentNode.classList && pre.parentNode.classList.contains("code-block")) return;
        var wrap = document.createElement("div");
        wrap.className = "code-block";
        pre.parentNode.insertBefore(wrap, pre);
        wrap.appendChild(pre);
        var btn = document.createElement("button");
        btn.type = "button";
        btn.className = "code-copy";
        btn.textContent = "Copy";
        btn.addEventListener("click", function () {
          var done = function () {
            btn.textContent = "Copied";
            setTimeout(function () { btn.textContent = "Copy"; }, 1600);
          };
          if (navigator.clipboard && navigator.clipboard.writeText) {
            navigator.clipboard.writeText(pre.textContent).then(done, done);
          } else { done(); }
        });
        wrap.appendChild(btn);
      })(pres[i]);
    }
  }

  // ------------------------------------------------------------ helpers
  function uid() {
    return Date.now().toString(36) + Math.random().toString(36).slice(2, 7);
  }
  function trim(text, max) {
    var t = text.replace(/\s+/g, " ").trim();
    return t.length > max ? t.slice(0, max - 1) + "\u2026" : t;
  }
  function activeChat() {
    for (var i = 0; i < chats.length; i++) if (chats[i].id === activeId) return chats[i];
    return null;
  }
  function currentModel() {
    for (var i = 0; i < models.length; i++) if (models[i].id === settings.model) return models[i];
    return models[0] || null;
  }
  function setStatus(text, kind) {
    el.statusText.textContent = text;
    el.status.className = "status" + (kind ? " " + kind : "");
  }
  function nearBottom() {
    return el.stage.scrollHeight - el.stage.scrollTop - el.stage.clientHeight < 140;
  }
  function scrollDown(force) {
    if (force || nearBottom()) el.stage.scrollTop = el.stage.scrollHeight;
  }

  // ------------------------------------------------------------ sidebar
  function renderChatList() {
    el.chatList.innerHTML = "";
    if (!chats.length) {
      var empty = document.createElement("li");
      empty.className = "empty";
      empty.textContent = "Your chats will appear here.";
      el.chatList.appendChild(empty);
      return;
    }
    chats.slice().sort(function (a, b) { return b.updated - a.updated; }).forEach(function (chat) {
      var row = document.createElement("li");
      row.className = "chat-row" + (chat.id === activeId ? " active" : "");

      var open = document.createElement("button");
      open.type = "button";
      open.className = "chat-open";
      open.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><path d="M20 15a3 3 0 0 1-3 3H8l-4 3V6a3 3 0 0 1 3-3h10a3 3 0 0 1 3 3z"/></svg>';
      var label = document.createElement("span");
      label.textContent = chat.title || "New chat";
      open.appendChild(label);
      open.addEventListener("click", function () { openChat(chat.id); });
      row.appendChild(open);

      var del = document.createElement("button");
      del.type = "button";
      del.className = "chat-del";
      del.setAttribute("aria-label", "Delete " + (chat.title || "chat"));
      del.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>';
      del.addEventListener("click", function (event) {
        event.stopPropagation();
        chats = chats.filter(function (c) { return c.id !== chat.id; });
        if (activeId === chat.id) activeId = null;
        saveChats();
        renderChatList();
        renderThread();
      });
      row.appendChild(del);
      el.chatList.appendChild(row);
    });
  }

  function openChat(id) {
    if (controller) return;
    activeId = id;
    closeNav();
    closeSettings();
    renderChatList();
    renderThread();
    el.stage.scrollTop = el.stage.scrollHeight;
    el.input.focus();
  }

  function startNewChat() {
    if (controller) return;
    activeId = null;
    closeNav();
    closeSettings();
    renderChatList();
    renderThread();
    el.input.focus();
  }

  // ------------------------------------------------------------ thread
  function renderThread() {
    var chat = activeChat();
    var hasMessages = chat && chat.messages.length > 0;
    document.body.classList.toggle("has-messages", !!hasMessages);
    el.welcome.hidden = !!hasMessages;
    el.thread.hidden = !hasMessages;
    el.thread.innerHTML = "";
    if (!hasMessages) {
      setStatus(models.length ? "Ready" : "No API key", models.length ? "" : "warn");
      return;
    }
    chat.messages.forEach(function (message) {
      el.thread.appendChild(messageNode(message));
    });
    scrollDown(true);
  }

  function messageNode(message) {
    if (message.role === "user") {
      var bubble = document.createElement("div");
      bubble.className = "msg-user";
      bubble.textContent = message.content;
      return bubble;
    }

    var wrap = document.createElement("div");
    wrap.className = "msg-ai";

    var gem = document.createElement("div");
    gem.className = "gem";
    gem.setAttribute("aria-hidden", "true");
    gem.innerHTML = SPARK;
    wrap.appendChild(gem);

    var body = document.createElement("div");
    body.className = "ai-body";

    var md = document.createElement("div");
    md.className = "md" + (message.error ? " error" : "");
    if (!message.content && !message.error) {
      md.innerHTML = '<div class="typing" aria-label="Thinking"><span></span><span></span><span></span></div>';
    } else {
      md.innerHTML = renderMarkdown(message.content);
    addCodeCopyButtons(md);
    }
    body.appendChild(md);

    if (message.content) {
      var actions = document.createElement("div");
      actions.className = "msg-actions";
      var copy = document.createElement("button");
      copy.type = "button";
      copy.className = "ghost";
      copy.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="2.5"/><path d="M15 5.5A2.5 2.5 0 0 0 12.5 3H6.5A2.5 2.5 0 0 0 4 5.5v6A2.5 2.5 0 0 0 6.5 14"/></svg><span>Copy</span>';
      copy.addEventListener("click", function () {
        var done = function () {
          copy.querySelector("span").textContent = "Copied";
          setTimeout(function () { copy.querySelector("span").textContent = "Copy"; }, 1600);
        };
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(message.content).then(done, done);
        } else { done(); }
      });
      actions.appendChild(copy);
      body.appendChild(actions);
    }

    wrap.appendChild(body);
    return wrap;
  }

  function lastMarkdown() {
    var nodes = el.thread.querySelectorAll(".md");
    return nodes.length ? nodes[nodes.length - 1] : null;
  }

  // ------------------------------------------------------------ settings popup
  function renderModelGroups() {
    var view = editing();
    el.modelGroups.innerHTML = "";
    el.modelsEmpty.hidden = models.length > 0;

    [
      { key: "google", label: "Google AI", extra: "" },
      { key: "nvidia", label: "NVIDIA Nemotron", extra: " nvidia" }
    ].forEach(function (group) {
      var inGroup = models.filter(function (m) { return m.provider === group.key; });
      if (!inGroup.length) return;

      var section = document.createElement("div");
      var heading = document.createElement("p");
      heading.className = "group-label" + group.extra;
      heading.textContent = group.label;
      section.appendChild(heading);

      var list = document.createElement("div");
      list.className = "model-list";
      list.setAttribute("role", "radiogroup");
      list.setAttribute("aria-label", group.label);

      inGroup.forEach(function (model) {
        var option = document.createElement("button");
        option.type = "button";
        option.className = "model-opt";
        option.setAttribute("role", "radio");
        option.setAttribute("aria-checked", view.model === model.id ? "true" : "false");

        var text = document.createElement("span");
        text.className = "m-text";
        var name = document.createElement("span");
        name.className = "m-name";
        name.textContent = model.label;
        var id = document.createElement("span");
        id.className = "m-id";
        id.textContent = model.id;
        text.appendChild(name);
        text.appendChild(id);
        option.appendChild(text);

        var tick = document.createElement("span");
        tick.className = "m-tick";
        tick.innerHTML = TICK;
        option.appendChild(tick);

        option.addEventListener("click", function () {
          if (!draft) return;
          draft.model = model.id;
          renderModelGroups();
        });
        list.appendChild(option);
      });

      section.appendChild(list);
      el.modelGroups.appendChild(section);
    });
  }

  function renderTemperature() {
    var view = editing();
    el.temp.value = String(view.temperature);
    el.tempOut.textContent = view.temperature.toFixed(1);
  }

  function renderBehaviour() {
    var view = editing();
    el.behaviour.value = view.behaviour;
    el.behaviourCount.textContent = view.behaviour.length + " characters";
  }

  function openSettings() {
    closeNav();
    draft = cloneSettings(settings);
    renderTemperature();
    renderBehaviour();
    renderModelGroups();
    el.settingsModal.hidden = false;
    el.settingsCard.scrollTop = 0;
    el.settingsCard.focus();
  }

  function closeSettings() {
    draft = null;
    el.settingsModal.hidden = true;
  }

  function applySettings() {
    if (draft) {
      settings = cloneSettings(draft);
      saveSettings();
    }
    closeSettings();
    el.input.focus();
  }

  el.temp.addEventListener("input", function () {
    if (!draft) return;
    draft.temperature = parseFloat(el.temp.value);
    el.tempOut.textContent = draft.temperature.toFixed(1);
  });

  el.behaviour.addEventListener("input", function () {
    if (!draft) return;
    draft.behaviour = el.behaviour.value;
    el.behaviourCount.textContent = draft.behaviour.length + " characters";
    clearTimeout(delayer);
  });

  el.behaviourClear.addEventListener("click", function () {
    if (!draft) return;
    draft.behaviour = "";
    el.behaviour.value = "";
    el.behaviourCount.textContent = "0 characters";
    el.behaviour.focus();
  });

  el.settingsApply.addEventListener("click", applySettings);
  el.settingsCancel.addEventListener("click", function () {
    closeSettings();
    el.input.focus();
  });
  el.settingsClose.addEventListener("click", function () {
    closeSettings();
    el.input.focus();
  });

  document.getElementById("settingsBtn").addEventListener("click", openSettings);
  document.getElementById("settingsTop").addEventListener("click", openSettings);

  el.settingsModal.addEventListener("click", function (event) {
    if (event.target === el.settingsModal) closeSettings();
  });

  el.settingsModal.addEventListener("keydown", function (event) {
    if (event.key !== "Tab") return;
    var focusable = el.settingsCard.querySelectorAll("button, [href], input, textarea, [tabindex]:not([tabindex='-1'])");
    if (!focusable.length) return;
    var first = focusable[0], last = focusable[focusable.length - 1];
    if (event.shiftKey && document.activeElement === first) { event.preventDefault(); last.focus(); }
    else if (!event.shiftKey && document.activeElement === last) { event.preventDefault(); first.focus(); }
  });

  // ------------------------------------------------------------ sending
  function setBusy(busy) {
    document.body.classList.toggle("busy", busy);
    el.status.className = "status" + (busy ? " busy" : "");
    if (busy) el.statusText.textContent = "Thinking";
    else setStatus(models.length ? "Ready" : "No API key", models.length ? "" : "warn");
  }

  function send(text) {
    var value = (text || "").trim();
    if (!value || controller) return;

    var chat = activeChat();
    if (!chat) {
      chat = { id: uid(), title: trim(value, 46), messages: [], updated: Date.now() };
      chats.unshift(chat);
      activeId = chat.id;
    }
    if (!chat.messages.some(function (m) { return m.role === "user"; })) {
      chat.title = trim(value, 46);
    }
    chat.messages.push({ role: "user", content: value });
    var reply = { role: "assistant", content: "" };
    chat.messages.push(reply);
    chat.updated = Date.now();
    saveChats();
    renderChatList();
    renderThread();
    scrollDown(true);
    setBusy(true);

    var md = lastMarkdown();
    var model = currentModel();

    function paint() {
      if (!md) return;
      md.innerHTML = renderMarkdown(reply.content);
      addCodeCopyButtons(md);
      scrollDown(false);
    }

    controller = new AbortController();
    var payload = {
      model: model ? model.id : "",
      temperature: settings.temperature,
      behaviour: settings.behaviour,
      messages: chat.messages
        .filter(function (m) { return m.content; })
        .slice(-20)
        .map(function (m) { return { role: m.role, content: m.content }; })
    };

    fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
      signal: controller.signal
    }).then(function (response) {
      if (!response.ok || !response.body) {
        return response.text().then(function (body) {
          throw new Error("The server replied with " + response.status + (body ? ": " + body : ""));
        });
      }
      return readEvents(response.body, function (event) {
        if (event.type === "delta") {
          reply.content += event.text;
          paint();
        } else if (event.type === "error") {
          throw new Error(event.message);
        }
      });
    }).catch(function (error) {
      if (error && error.name === "AbortError") {
        if (!reply.content) reply.content = "Stopped.";
      } else {
        reply.error = true;
        var note = "\u26a0 " + (error && error.message ? error.message : "Something went wrong.");
        reply.content = reply.content ? reply.content + "\n\n" + note : note;
      }
    }).finally(function () {
      controller = null;
      if (!reply.content) reply.content = "No reply came back. Try again.";
      chat.updated = Date.now();
      saveChats();
      renderChatList();
      renderThread();
      setBusy(false);
      scrollDown(false);
    });
  }

  function readEvents(stream, onEvent) {
    var reader = stream.getReader();
    var decoder = new TextDecoder();
    var buffer = "";

    function drain() {
      var index;
      while ((index = buffer.indexOf("\n\n")) >= 0) {
        var block = buffer.slice(0, index);
        buffer = buffer.slice(index + 2);
        var lines = block.split("\n");
        for (var i = 0; i < lines.length; i++) {
          if (lines[i].indexOf("data:") !== 0) continue;
          var raw = lines[i].slice(5).trim();
          if (!raw) continue;
          var event;
          try { event = JSON.parse(raw); } catch (e) { continue; }
          onEvent(event);
        }
      }
    }

    function pump() {
      return reader.read().then(function (result) {
        if (result.done) { drain(); return; }
        buffer += decoder.decode(result.value, { stream: true });
        drain();
        return pump();
      });
    }
    return pump();
  }

  // ------------------------------------------------------------ composer
  function autoGrow() {
    el.input.style.height = "auto";
    el.input.style.height = Math.min(el.input.scrollHeight, 190) + "px";
  }
  function syncSend() {
    el.send.disabled = !el.input.value.trim();
  }

  el.form.addEventListener("submit", function (event) {
    event.preventDefault();
    var value = el.input.value;
    el.input.value = "";
    autoGrow();
    syncSend();
    send(value);
  });

  el.input.addEventListener("input", function () { autoGrow(); syncSend(); });
  el.input.addEventListener("keydown", function (event) {
    if (event.key === "Enter" && !event.shiftKey) {
      event.preventDefault();
      if (el.form.requestSubmit) el.form.requestSubmit();
      else el.form.dispatchEvent(new Event("submit", { cancelable: true }));
    }
  });

  el.stop.addEventListener("click", function () {
    if (controller) controller.abort();
  });

  document.addEventListener("keydown", function (event) {
    if (event.key !== "Escape") return;
    if (!el.modal.hidden) closeCredits();
    else if (!el.settingsModal.hidden) {
      closeSettings();
      el.input.focus();
    }
  });

  // ------------------------------------------------------------ navigation
  function openNav() { el.app.classList.add("nav-open"); }
  function closeNav() { el.app.classList.remove("nav-open"); }
  el.navOpen.addEventListener("click", openNav);
  el.scrim.addEventListener("click", closeNav);
  document.getElementById("newChat").addEventListener("click", startNewChat);
  document.getElementById("brandHome").addEventListener("click", function (event) {
    event.preventDefault();
    startNewChat();
  });

  // ------------------------------------------------------------ credits popup
  function openCredits() {
    el.modal.hidden = false;
    el.modalCard.focus();
  }
  function closeCredits() {
    el.modal.hidden = true;
    el.input.focus();
  }
  document.getElementById("creditsBtn").addEventListener("click", openCredits);
  document.getElementById("creditsClose").addEventListener("click", closeCredits);
  el.modal.addEventListener("click", function (event) {
    if (event.target === el.modal) closeCredits();
  });
  el.modal.addEventListener("keydown", function (event) {
    if (event.key !== "Tab") return;
    var focusable = el.modalCard.querySelectorAll("button, [href], input, textarea, [tabindex]:not([tabindex='-1'])");
    if (!focusable.length) return;
    var first = focusable[0], last = focusable[focusable.length - 1];
    if (event.shiftKey && document.activeElement === first) { event.preventDefault(); last.focus(); }
    else if (!event.shiftKey && document.activeElement === last) { event.preventDefault(); first.focus(); }
  });

  // ------------------------------------------------------------ suggestions
  SUGGESTIONS.forEach(function (text) {
    var button = document.createElement("button");
    button.type = "button";
    var span = document.createElement("span");
    span.textContent = text;
    button.appendChild(span);
    button.insertAdjacentHTML("beforeend", '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>');
    button.addEventListener("click", function () {
      el.input.value = text;
      autoGrow();
      syncSend();
      el.input.focus();
    });
    el.suggest.appendChild(button);
  });

  // ------------------------------------------------------------ boot
  function boot() {
    autoGrow();
    syncSend();
    renderChatList();
    renderThread();
    renderTemperature();
    renderBehaviour();
    openCredits();

    fetch("/api/config").then(function (response) { return response.json(); }).then(function (config) {
      models = config.models || [];
      if (!settings.model || !models.some(function (m) { return m.id === settings.model; })) {
        settings.model = config.default || (models[0] ? models[0].id : "");
        saveSettings();
      }
      if (models.length) {
        setStatus("Ready", "");
      } else {
        setStatus("No API key", "warn");
      }
    }).catch(function () {
      setStatus("Server offline", "warn");
    });
  }

  boot();
})();
</script>
</body>
</html>
"""
