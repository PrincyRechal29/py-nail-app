# 💅 Princy's Nail Art (py-nail-app)

A modern, beautifully designed web app for a women's nail-art salon. Visitors
browse signature nail designs, see the **price** of each, set their **budget**
with a live slider, and pick the sets they can afford — then "book" their
favourites.

Built with **only the Python standard library** (no `pip install` needed) and a
single hand-crafted HTML page. The nail designs are drawn as crisp SVG, so they
look sharp at any size and need no image files.

## Preview

![Preview of Princy's Nail Art](preview.png)

## Features

- **Header bar:** "Welcome to the Princy's Nail Art" with an elegant gradient.
- **Beautiful nail designs:** 10 unique sets (French, Red Glam, Matte Mauve,
  Blush Ombré, Polka Pearl, Glitter Sparkle, Pastel Rainbow, Floral Garden,
  Golden Marble, Crystal Bling Luxe) drawn as SVG almond nails.
- **Prices shown** on every design (in ₹).
- **Budget selector:** drag the slider (or tap a chip like "Under ₹500") and the
  gallery instantly shows only designs within your budget, sorted by price.
- **Pick & total:** select designs and a bottom tray shows how many you picked
  and the running total, with a "Book my appointment" button.
- **Modern UI:** soft blush/plum palette, Playfair Display + Poppins fonts,
  rounded cards, hover lift, responsive grid (works on phone and laptop).

## Files

| File          | Purpose                                                       |
| ------------- | ------------------------------------------------------------- |
| `app.py`      | Tiny HTTP server (Python standard library only).              |
| `index.html`  | The whole app — UI, SVG nail designs, budget filter, JS.      |
| `preview.png` | Screenshot of how the app looks in a browser.                 |

## Requirements

- Python 3 (tested with **Python 3.12.10** on **Windows 11**).
- Any modern web browser (Edge, Chrome, Firefox, …).

---

## How to run it on your laptop

1. Open **PowerShell** (or a terminal).
2. Go to the project folder:
   ```powershell
   cd D:\repos\py-nail-app
   ```
3. Start the app:
   ```powershell
   python app.py
   ```
   You will see:
   ```
   Starting py-nail-app (Princy's Nail Art) ...
   ========================================================
    OK  py-nail-app IS RUNNING — the app is working!
        Open this in your browser:  http://127.0.0.1:8000
        Press Ctrl+C to stop.
   ========================================================
   ```
4. Open your browser and go to **http://127.0.0.1:8000**.
5. To stop the app, return to the terminal and press **Ctrl+C**.

> Use a different port if 8000 is busy:
> `$env:PORT = "9000"; python app.py` → then open http://127.0.0.1:9000

### How to read the terminal output

| What you see                          | What it means                          |
| ------------------------------------- | -------------------------------------- |
| `OK  py-nail-app IS RUNNING`          | The app started fine.                  |
| `[OK 200] App responded successfully` | The page loaded — it is fully working. |
| `X  COULD NOT START THE APP`          | It failed; the message tells you why and how to fix it (usually the port is busy). |

---

## ✅ Tested on my local laptop — and it works

These exact steps were run and verified on this machine
(**Windows 11, Python 3.12.10**) on **2026-06-24**:

1. **Confirmed Python is installed**
   ```powershell
   python --version
   ```
   Result: `Python 3.12.10` ✔

2. **Started the app**
   ```powershell
   cd D:\repos\py-nail-app
   python app.py
   ```
   Result: the server printed `OK  py-nail-app IS RUNNING — the app is working!` ✔

3. **Opened the app in a browser** at `http://127.0.0.1:8000`
   - HTTP response status: **200 OK** ✔
   - The header shows **"Welcome to the Princy's Nail Art"** ✔
   - The budget slider is present and the designs show **prices** ✔
   - The nail-art designs render correctly ✔

4. **Captured a real screenshot** of the rendered page (saved as `preview.png`)
   and confirmed the salon UI, the nail designs, the prices and the budget
   slider all display beautifully. ✔

5. **Checked the budget feature:** moving the slider / tapping a budget chip
   filters the gallery to only the designs within that budget, and selecting
   designs updates the total in the bottom tray. ✔

Everything worked — the app runs locally and shows the nail-art catalogue with
prices and a working budget selector. 💖
