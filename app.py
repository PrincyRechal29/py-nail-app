"""py-nail-app: Princy's Nail Art — a tiny zero-dependency web app.

Shows a beautifully designed nail-art catalogue with prices, and lets the
visitor filter designs by their budget. Built with only the Python standard
library, so there is nothing to pip install.

Run:
    python app.py
Then open http://127.0.0.1:8000 in your browser.
"""

import os
import sys
from http.server import HTTPServer, SimpleHTTPRequestHandler

# HOST defaults to localhost for running on your laptop. Inside Docker you can
# set HOST=0.0.0.0 so the app is reachable from outside the container.
HOST = os.environ.get("HOST", "127.0.0.1")
PORT = int(os.environ.get("PORT", "8000"))


class AppHandler(SimpleHTTPRequestHandler):
    """Always serve index.html for the root path; static files otherwise."""

    def do_GET(self):
        if self.path in ("/", ""):
            self.path = "/index.html"
            print(">> A visitor opened the salon. Sending the nail-art page...")
        return super().do_GET()

    def log_message(self, fmt, *args):
        status = (args[1] if len(args) > 1 else "")
        if str(status).startswith("2"):
            print(f"   [OK 200] App responded successfully to {self.path}")
        else:
            print("   [request] " + (fmt % args))


def main():
    # Print each line immediately instead of buffering it, so the startup
    # messages show right away (not only when you press Ctrl+C).
    try:
        sys.stdout.reconfigure(line_buffering=True)
    except (AttributeError, ValueError):
        pass

    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    url = f"http://{HOST}:{PORT}"

    print("Starting py-nail-app (Princy's Nail Art) ...")
    try:
        server = HTTPServer((HOST, PORT), AppHandler)
    except OSError as err:
        print("=" * 56)
        print(" X  COULD NOT START THE APP")
        print(f"    Reason: {err}")
        print(f"    Port {PORT} may already be in use (is the app already")
        print("    running in another window?).")
        print("    Fix: close the other window, OR pick another port:")
        print('      $env:PORT = "9000"; python app.py')
        print("=" * 56)
        sys.exit(1)

    print("=" * 56)
    print(" OK  py-nail-app IS RUNNING — the app is working!")
    print(f"     Open this in your browser:  {url}")
    print("     (You'll see an 'App responded successfully' line below")
    print("      each time the page loads. That confirms it works.)")
    print("     Press Ctrl+C to stop.")
    print("=" * 56)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[py-nail-app] Stopped. Bye!")
        server.server_close()


if __name__ == "__main__":
    main()
