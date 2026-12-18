"""Jedna polityka startu dla diagnostyki i testów. Nie powtarzaj asercji."""
import os
import shutil
import sys
from playwright.sync_api import TimeoutError as LaunchTimeout


def launch(pw):
    # W CI instalujemy headless shell z dokładnie tej samej wersji Playwright.
    executable = None
    if os.getenv("TOOLKIT_BROWSER") != "playwright":
        executable = shutil.which("google-chrome") or shutil.which("chromium")
    for attempt in range(2):
        try:
            return pw.chromium.launch(executable_path=executable, timeout=30000)
        except LaunchTimeout:
            if attempt:
                raise
            print("Timeout startu Chromium. Ponawiam raz.", file=sys.stderr)
