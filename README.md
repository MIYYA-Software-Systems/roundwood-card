# Roundwood Card (prototype)

A phone web app that replaces the pink plastic Roundwood Purchase card.

- **Forester side:** photograph a card (barcode read on the phone, printed details read by Claude), check the details, and keep a list of issued cards. Each card gets a card code (starts with `RWC1.`) to text to the driver.
- **Driver side:** paste the card code once; the card is saved on the phone and shows a full-screen Code 128 barcode for the scale house scanner.

## Files
- `roundwood-card.html` is the whole app in one file (HTML, CSS and JavaScript).

## Notes
- Reading the printed details uses Claude and only works when the page runs as a Claude artifact. Opened straight from disk or another host, the barcode reading and everything else still work, and the forester types the details in.
- Cards are stored in the browser on each phone (localStorage). There is no shared server yet.
- Risk to test early: many red laser scanners can't read barcodes off phone screens.

## Website
Live test version: https://miyya-software-systems.github.io/roundwood-card/

This repo is the standalone website version (installable, works offline). The company name is left off the card until approved. Everything runs on the phone: the barcode is read live from the camera (built-in reader on Android, ZXing in vendor/zxing elsewhere) and the printed details are read with Tesseract.js (vendor/tesseract). index.html is built from the app source with tools/build_website.py; bump CACHE in sw.js and the version in the footer with each release.

© 2026 MIYYA Software Systems
