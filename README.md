# SELIO
Static store: HTML, CSS and JS inside each page. No build tools needed to run or deploy.

## Run
`python -m http.server 8000` in this folder, then open http://localhost:8000
(Opening index.html directly works too, but some browsers do not share the cart between local files.)

## Images
All images in `images/` are generated placeholder artwork, not photography.
Easy way: add `images/m1-1.jpg`, `images/m1-2.jpg` (product) or `images/hero-men.jpg` (banner), then run `python build.py`.

## Products and prices
Edit a line in `ROWS` in `build.py`, then run `python build.py` (needs Python 3). Fields:
id|collection|name|brand|type|family|price|sizes|notes (3)|badge|color|available (1/0)
Running it regenerates all HTML pages, so make page changes in build.py too.
Price is for the first size; 2nd = x1.5, 3rd = x2.1.

## Deploy to Vercel
Upload the folder to a GitHub repo, then Vercel > Add New > Project > import it.
Framework preset: Other. No build command. Deploy.

## Before going live
- Orders and newsletter emails are saved only in the customer's browser. Connect `submitOrder()` to a backend (e.g. Supabase).
- Replace the social links, contact email and policy texts.
- Re-check prices on the server once a backend exists.
