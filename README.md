# MechForge

MechForge is a custom PC component and hardware e-commerce storefront built with Django and styled with the **MechForge Hardware System** (Crisp Daylight Hardware UI designed in Stitch). It combines Django's session cart, structured product catalog, and Stripe Checkout integration with a responsive Tailwind CSS frontend.

## Core Architecture & Features

* **Stitch Hardware UI (`store/templates/store/`):**
  * **Storefront Homepage (`/`):** Editorial showcase hero, quick category filter chips, live compatibility lock indicator, and market-ready component tiles.
  * **Interactive Product Catalog (`/catalog/`):** Dual-mode **Tile Grid** and **Spec Matrix** views, category filters, price slider, live search, and a sticky side-by-side **Compare** tray (up to 3 components).
  * **Product Detail (`/product/<id>/`):** Multi-image gallery switcher, SKU & stock badges, edition/configuration selector, quantity stepper, and tabbed **Specifications** & **Compatibility QVL** panels.
  * **Build Cart & Secure Checkout (`/cart/`):** Persistent Django session cart with live quantity updates, shipping tier selection (`Standard Insured` / `Next-Day Air`), `FORGE10` promo support, and Stripe Checkout integration.
* **Session-Based Cart Management:** Uses Django's session framework with fetch-powered updates so cart counts and totals stay synchronized across pages.
* **Automated Data Seeding:** `seed.py` populates SQLite with the 6 MechForge hardware products, specifications, QVL notes, and static imagery.
* **Stripe Checkout Integration:** Redirects to Stripe Checkout when `STRIPE_SECRET_KEY` is configured in `.env`, with a safe local demo fallback when using the placeholder key.

## Technology Stack

* **Backend:** Python 3.10+, Django 5.x / 6.x
* **Database:** SQLite (Development)
* **Frontend:** HTML5, Tailwind CSS, Vanilla JavaScript, Material Symbols Outlined
* **Typography:** Plus Jakarta Sans, Rubik, Spline Sans Mono
* **Third-Party APIs:** Stripe API
* **Asset Management:** Pillow & static hardware imagery (`store/static/store/images/`)

## Local Development Setup

```bash
# 1. Create and activate a virtual environment
python -m venv env
env\Scripts\activate  # Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Apply database migrations
python manage.py migrate

# 4. Seed initial hardware products
python seed.py

# 5. Run tests
python manage.py test

# 6. Start the development server
python manage.py runserver
```
