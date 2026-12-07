#!/bin/sh
# Double-click on macOS/Linux, or run: sh "Start Nepali Baabu (Mac).command"
cd "$(dirname "$0")" || exit 1
chmod +x "Start Nepali Baabu (Mac).command" 2>/dev/null
if command -v python3 >/dev/null 2>&1; then
    exec python3 app.py --open
fi
exec python app.py --open
