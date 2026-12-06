# MechForge — Custom PC Hardware & Build-Your-Own Storefront

MechForge is a modern PC component and custom peripheral e-commerce platform built with **Django** and styled with the **MechForge Hardware System** (a *Crisp Daylight Hardware* UI designed in Google Stitch). It pairs a technical, high-contrast hardware storefront with Django session-based cart management, JSON-backed component specifications, and Stripe Checkout integration.

- **Live Static Preview (GitHub Pages):** https://shadan-2026.github.io/mechforge-ecommerce/ *(served from the [`gh-pages`](https://github.com/Shadan-2026/mechforge-ecommerce/tree/gh-pages) branch)*
- **Full-Stack Django App:** Available on `feat/stitch-ui` (and `main` once PR #1 is merged)

---

## Features

### Storefront & Hardware Experience
- **Editorial Storefront (`/`):** Showcase hero with a featured ATX rig card, live QVL stock indicator, quick category filter chips, and market-ready component tiles with instant **Add to build** actions.
- **Interactive Hardware Catalog (`/catalog/`):**
  - Toggle between **Tile Grid** and **Spec Matrix** table views.
  - Filter in real time by hardware category (`Motherboards`, `Keyboards`, `Mice`, `RAM`, `Wi-Fi Modules`), search query (`?q=`), and maximum price slider.
  - Side-by-side **Compare** drawer supporting up to 3 components at once.
- **Product Detail & QVL (`/product/<id>/`, `/compatibility/`):**
  - Multi-image gallery thumbnail switcher, SKU & stock status badges, and edition/bundle selector.
  - Quantity stepper with live session cart updates and tabbed **Specifications** and **Compatibility QVL** views.
- **Build Cart & Checkout (`/cart/`, `/checkout/`):**
  - Session-persisted Build Cart with asynchronous `+` / `-` / remove controls.
  - Shipping tier selection (**Standard Insured — Free** vs **Next-Day Air — \$18.00**) and promo code support (`FORGE10` for 10% off).
  - **Stripe Checkout** integration with a safe local demo fallback when no live `STRIPE_SECRET_KEY` is configured.

---

## Routes & Endpoints

| Route | View | Description |
| --- | --- | --- |
| `/` | `store_view` | Storefront homepage with featured build & filterable component tiles |
| `/catalog/` | `catalog_view` | Interactive Product Catalog (Tile Grid, Spec Matrix, filters, compare tray) |
| `/compatibility/` | `compatibility_view` | Redirects to the flagship motherboard detail & QVL view |
| `/product/<id>/` | `product_detail` | Component detail page, gallery, editions, specs, and QVL pairings |
| `/add-to-cart/<id>/` | `add_to_cart` | Adds quantity to Django session cart (JSON response for `fetch`, redirect otherwise) |
| `/cart/update/<id>/` | `update_cart` | Increments, decrements, sets, or removes cart items |
| `/cart/` | `cart_view` | Build Cart & Checkout summary page |
| `/checkout/` | `checkout` | Creates a Stripe Checkout Session (or local demo redirect if unconfigured) |
| `/success/` | `success_view` | Order confirmation page (clears session cart) |
| `/cancel/` | `cancel_view` | Cancelled payment recovery page |
| `/admin/` | Django Admin | Manage `Product` inventory, SKUs, categories, and JSON specs |

---

## Seeded Product Catalog

Running `python seed.py` populates SQLite with 6 MechForge hardware items:

| Component | SKU | Category | Price |
| --- | --- | --- | --- |
| X870E Carbon Pro ATX | `MF-X870E-PRO-01` | `motherboard` | \$389.00 |
| MF-75 CNC Aluminum | `MF-KB-75HE-01` | `keyboard` | \$189.00 |
| AeroMag Pro 8K Wireless | `MF-MS-AM8K-01` | `mouse` | \$139.00 |
| Vanguard 64GB Dual Kit | `MF-RAM-64G64-01` | `ram` | \$219.00 |
| TriBand BE200 PCIe Card | `MF-WIFI-BE200-01` | `wifi` | \$69.00 |
| B850M Forge Compact | `MF-B850M-CMP-01` | `motherboard` | \$279.00 |

---

## Design System & Tech Stack

- **Design Language:** *MechForge Hardware System* — laboratory-white surfaces (`#FFFFFF` / `#FAF8FF`), `1px` architectural grid outlines (`#C4C5D7`), Cobalt Blue primary actions (`#0037B0`), and Signal Orange hardware accents (`#EA580C`).
- **Typography:** `Plus Jakarta Sans` (display/headings/labels), `Rubik` (body copy), `Spline Sans Mono` (SKUs, specs, tabular prices), and `Material Symbols Outlined` icons.
- **Backend:** Python 3.10+, Django 5.x / 6.x, SQLite (`db.sqlite3`)
- **Frontend:** Django Templates + Tailwind CSS (`store/static/store/js/tailwind-config.js`) + Vanilla JS
- **Payments & Assets:** Stripe API (`stripe`), `python-dotenv`, `Pillow`

---

## Project Structure

```text
mechforge-ecommerce/
├── core/
│   ├── settings.py          # Django config, static/media paths, env-based Stripe key
│   ├── urls.py              # Root URL routing
│   ├── asgi.py
│   └── wsgi.py
├── store/
│   ├── migrations/
│   │   ├── 0001_initial.py
│   │   ├── 0002_product_image.py
│   │   └── 0003_product_stitch_fields.py
│   ├── static/store/
│   │   ├── css/mechforge.css
│   │   ├── images/          # Product & hero photography
│   │   └── js/tailwind-config.js
│   ├── templates/store/
│   │   ├── base.html        # Shared app shell, nav, search, cart badge, toast
│   │   ├── store.html       # Storefront homepage
│   │   ├── catalog.html     # Interactive catalog & spec matrix
│   │   ├── product.html     # Product detail, gallery & QVL tabs
│   │   ├── cart.html        # Build cart & checkout flow
│   │   ├── success.html
│   │   └── cancel.html
│   ├── admin.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── manage.py
├── requirements.txt
└── seed.py
```

---

## Local Development Setup

### 1. Clone and create a virtual environment
```bash
git clone https://github.com/Shadan-2026/mechforge-ecommerce.git
cd mechforge-ecommerce

python -m venv env
# Windows:
env\Scripts\activate
# macOS / Linux:
source env/bin/activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure environment variables (optional)
Create a `.env` file in the project root if you want to test real Stripe Checkout sessions:
```env
STRIPE_SECRET_KEY=sk_test_your_stripe_secret_key
```
*(If omitted, checkout safely uses local demo mode and redirects to `/success/?demo=1`.)*

### 4. Migrate, seed, and run
```bash
python manage.py migrate
python seed.py
python manage.py test store
python manage.py runserver
```
Open http://127.0.0.1:8000/ in your browser.

---

## Deployment

### Static Storefront on GitHub Pages (`gh-pages` branch)
The standalone static version (using `localStorage` for Build Cart state) lives on the `gh-pages` branch. To publish it:
1. Go to **Settings → Pages** in your GitHub repository.
2. Under **Build and deployment → Source**, select **Deploy from a branch**.
3. Choose branch **`gh-pages`** and folder **`/ (root)`**, then click **Save**.

### Full-Stack Django Deployment (Render / Railway)
Because GitHub Pages only hosts static files, deploy the Django backend to a Python WSGI host such as **Render** or **Railway**:
1. Add `gunicorn` and `whitenoise` (for serving static assets with `DEBUG=False`) and configure `ALLOWED_HOSTS` and `STATIC_ROOT` in `core/settings.py`.
2. **Build Command:** `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate && python seed.py`
3. **Start Command:** `gunicorn core.wsgi:application`
