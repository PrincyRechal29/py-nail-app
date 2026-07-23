# python-stdlib-webapp 💅

> A standard-library-only Python web app with a hand-crafted SVG UI — no frameworks, no `pip install`, no image files.

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/dependencies-none-brightgreen"/>
  <img src="https://img.shields.io/badge/license-MIT-green"/>
</p>

---

## Overview

A fully working web app (a nail-art salon storefront with a live budget filter) served entirely by the Python **standard library**. The UI — including all artwork — is inline SVG, so it stays crisp at any size with zero binary assets. A good demonstration of building something complete with the smallest possible dependency surface.

## Preview

![Preview](preview.png)

## Features

- 10 SVG designs with prices and a live **budget slider** that filters and sorts instantly.
- Selection tray with running total and a "book appointment" action.
- Responsive layout, custom typography, no external libraries.

## Quickstart

```bash
python app.py            # http://127.0.0.1:8000  (PORT=9000 to change)
```

The server prints a clear startup banner and a live confirmation each time the page loads, so you can tell at a glance that it's serving correctly.

## What this demonstrates

- **Dependency minimalism** — a real app with only `http.server` and friends.
- **Self-contained assets** — inline SVG instead of binary image files.
- **Operator-friendly output** — explicit, readable startup/health logging.

## License

MIT
