<div align="center">

# ⚙️ MechForge — Custom PC Hardware & Build-Your-Own Storefront

**Precision hardware, QVL-checked before it hits your cart.**  
A *Crisp Daylight Hardware* e-commerce storefront built with **Django**, styled with **Google Stitch + Tailwind CSS**, and wired with a session-backed Build Cart and **Stripe Checkout**.

[![Live Static Demo](https://img.shields.io/badge/Live_Preview-GitHub_Pages-0037B0?style=for-the-badge&logo=githubpages&logoColor=white)](https://shadan-2026.github.io/mechforge-ecommerce/)
[![Django](https://img.shields.io/badge/Backend-Django_5%2F6-15803D?style=for-the-badge&logo=django&logoColor=white)](#local-development-setup)
[![Tailwind CSS](https://img.shields.io/badge/UI-Tailwind_CSS-1D4ED8?style=for-the-badge&logo=tailwindcss&logoColor=white)](#design-system)
[![Stripe](https://img.shields.io/badge/Payments-Stripe_API-EA580C?style=for-the-badge&logo=stripe&logoColor=white)](#checkout--promo-playground)

[🚀 Launch Live Preview](https://shadan-2026.github.io/mechforge-ecommerce/) · [🧭 Explore User Flow](#%EF%B8%8F-how-a-build-flows-through-mechforge) · [🧩 Hardware Catalog](#-seeded-hardware-catalog) · [⚡ 60-Second Setup](#-local-development-setup) · [☁️ Deploy](#-deployment)

</div>

---

## 🛠️ Welcome to the Bench

Most PC hardware stores bury specs behind dark-mode neon clutter. **MechForge** treats every product card like a clean, interactive spec sheet:

- **Filter first, click less:** Jump between *Motherboards*, *Hall-Effect Keyboards*, *8K Magnesium Mice*, *DDR5 RAM*, and *Wi-Fi 7 Modules* instantly.
- **Two ways to browse:** Switch between visual **Tile Grid** cards and a dense **Spec Matrix** comparison table in `/catalog/`.
- **Side-by-side Compare Tray:** Pin up to **3 components** into a sticky comparison bar before adding them to your build.
- **Zero-reload Build Cart:** Add parts or adjust quantities asynchronously with live header totals and toast feedback.
- **Built-in Demo Safety:** Works with a real `STRIPE_SECRET_KEY`, or falls back smoothly to local demo checkout if you just want to test the flow.

---

## 🗺️ How a Build Flows Through MechForge

```mermaid
flowchart LR
    A["🏠 Storefront (/)<br/>Hero + Quick Filter Chips"] -->|"Explore Tiles"| B["🧩 Catalog Matrix (/catalog/)<br/>Grid / Table + Price Slider"]
    A -->|"Specs"| C["🔍 Product Detail (/product/id/)<br/>Gallery + Editions + QVL Tabs"]
    B <-->|"Pin up to 3"| T["⚖️ Sticky Compare Tray"]
    B -->|"Add to build"| D["🛒 Build Cart (/cart/)<br/>Qty +/- · Shipping · FORGE10"]
    C -->|"Add to build"| D
    D -->|"Stripe Key Set"| E["💳 Stripe Checkout"]
    D -->|"No Key (Demo Mode)"| F["✅ Order #MF-94821 (/success/)"]
```

---

## 🧩 Seeded Hardware Catalog

Run `python seed.py` to populate your SQLite bench with 6 ready-to-ship parts:

| Component | SKU | Category | Price | Quick Spec |
| :--- | :--- | :--- | ---: | :--- |
| **X870E Carbon Pro ATX** | `MF-X870E-PRO-01` | `motherboard` | `$389.00` | AM5 · 20+2+2 VRM · Wi-Fi 7 |
| **MF-75 CNC Aluminum** | `MF-KB-75HE-01` | `keyboard` | `$189.00` | 75% · Hall Effect · 8KHz |
| **AeroMag Pro 8K Wireless** | `MF-MS-AM8K-01` | `mouse` | `$139.00` | 44g Magnesium · PAW3950 |
| **Vanguard 64GB Dual Kit** | `MF-RAM-64G64-01` | `ram` | `$219.00` | DDR5-6400 CL30 · EXPO |
| **TriBand BE200 PCIe Card** | `MF-WIFI-BE200-01` | `wifi` | `$69.00` | Wi-Fi 7 · 5.8Gbps · BT 5.4 |
| **B850M Forge Compact** | `MF-B850M-CMP-01` | `motherboard` | `$279.00` | AM5 · mATX · DDR5-7600 |

<details>
<summary><b>🔎 Click to inspect QVL & Edition details seeded into JSON specs</b></summary>

- **X870E Carbon Pro ATX:** Configurable as *Board Only* (`$389`) or *+ 64GB DDR5 Kit* (`$589`, Save `$19`), with QVL-verified pairings for Vanguard DDR5-6400, TriBand BE200, and USB4 8KHz peripherals.
- **MF-75 CNC Aluminum:** Adjustable `0.1–4.0mm` rapid-trigger actuation, Poron gasket mount, available as *Barebones + Switches* (`$189`) or *Pre-built + PBT Kit* (`$229`).
- **AeroMag Pro 8K Wireless:** `44g` CNC magnesium exoskeleton, `30,000 DPI` PAW3950 optical sensor, `70h` battery, optional *Glass Skate Pack* (`$159`).
- **Vanguard 64GB Dual Kit:** Hand-binned Hynix A-die (`30-38-38-96`), `35mm` low-profile clearance, available in `64GB` (`$219`) or `128GB` (`$419`).

</details>

---

## 🎟️ Checkout & Promo Playground

Want to test the cart math? Try these inside `/cart/` (or on the [GitHub Pages preview](https://shadan-2026.github.io/mechforge-ecommerce/cart.html)):

1. Apply promo code **`FORGE10`** → unlocks **10% off** your components subtotal.
2. Toggle between **Standard Insured (Free)** and **Next-Day Air (`$18.00`)** to watch totals recalculate live.
3. Click **Complete order**:
   - With `STRIPE_SECRET_KEY` in `.env` → creates a live **Stripe Checkout Session**.
   - Without a live key → completes cleanly in **local demo mode** (`/success/?demo=1`) and clears your session cart.

---

## ⚡ Local Development Setup

Pick your OS below to spin up the Django bench in under a minute:

<details open>
<summary><b>🪟 Windows (PowerShell / CMD)</b></summary>

```powershell
git clone https://github.com/Shadan-2026/mechforge-ecommerce.git
cd mechforge-ecommerce

python -m venv env
env\Scripts\activate

pip install -r requirements.txt
python manage.py migrate
python seed.py
python manage.py test store
python manage.py runserver
```

</details>

<details>
<summary><b>🐧 macOS / Linux (Bash / Zsh)</b></summary>

```bash
git clone https://github.com/Shadan-2026/mechforge-ecommerce.git
cd mechforge-ecommerce

python3 -m venv env
source env/bin/activate

pip install -r requirements.txt
python manage.py migrate
python seed.py
python manage.py test store
python manage.py runserver
```

</details>

<details>
<summary><b>🔐 Optional: Enable Real Stripe Test Payments (.env)</b></summary>

Create a `.env` file in the root directory:
```env
STRIPE_SECRET_KEY=sk_test_your_stripe_secret_key
```
Then restart `python manage.py runserver`.

</details>

Open **http://127.0.0.1:8000/** once the server is running.

---

## 🧭 Routes & Architecture

<details>
<summary><b>📡 All Django URL Routes (`/`, `/catalog/`, `/product/`, `/cart/`, ...)</b></summary>

| Route | View | Purpose |
| :--- | :--- | :--- |
| `/` | `store_view` | Storefront homepage & quick category strip |
| `/catalog/` | `catalog_view` | Interactive Catalog (Tile Grid / Spec Matrix / Compare) |
| `/compatibility/` | `compatibility_view` | Redirects to the flagship motherboard QVL detail page |
| `/product/<id>/` | `product_detail` | Gallery, edition selector, specs & QVL tabs |
| `/add-to-cart/<id>/` | `add_to_cart` | Adds item to session cart (JSON for `fetch`, redirect otherwise) |
| `/cart/update/<id>/` | `update_cart` | Increment, decrement, set, or remove cart item |
| `/cart/` | `cart_view` | Build Cart & Checkout flow |
| `/checkout/` | `checkout` | Stripe Checkout Session or demo fallback |
| `/success/` | `success_view` | Order confirmation (clears cart) |
| `/cancel/` | `cancel_view` | Payment cancelled recovery screen |
| `/admin/` | Django Admin | Product & inventory management |

</details>

<details>
<summary><b>📁 Project Structure Tree</b></summary>

```text
mechforge-ecommerce/
├── core/
│   ├── settings.py          # Django settings, static/media config, env Stripe key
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

</details>

---

## 🎨 Design System

| Token | Value | Usage |
| :--- | :--- | :--- |
| **Primary** | `#0037B0` | Cobalt Blue CTAs, active tabs, filter chips |
| **Accent** | `#EA580C` | Signal Orange series & hardware callouts |
| **Surface** | `#FAF8FF` / `#FFFFFF` | Crisp daylight canvas & component tiles |
| **Display & Labels** | `Plus Jakarta Sans` | Headings, navigation, buttons |
| **Body** | `Rubik` | Descriptions & checkout copy |
| **Technical Specs** | `Spline Sans Mono` | SKUs, socket codes, timings, tabular prices |

---

## ☁️ Deployment

<details>
<summary><b>🌐 Option A: Static Storefront on GitHub Pages (`gh-pages` branch)</b></summary>

A standalone static build (with `localStorage` Build Cart persistence) is already prepared on the **`gh-pages`** branch:
1. Open **Settings → Pages** in your repository.
2. Under **Build and deployment → Source**, pick **Deploy from a branch**.
3. Select **`gh-pages`** and **`/ (root)`**, then click **Save**.
4. Visit **https://shadan-2026.github.io/mechforge-ecommerce/**.

</details>

<details>
<summary><b>🚀 Option B: Full-Stack Django App on Render / Railway</b></summary>

Because GitHub Pages only serves static files, host the Django backend on a Python WSGI platform:
1. Add `gunicorn` and `whitenoise` to `requirements.txt`, and configure `ALLOWED_HOSTS` and `STATIC_ROOT` in `core/settings.py`.
2. **Build Command:**
   ```bash
   pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate && python seed.py
   ```
3. **Start Command:**
   ```bash
   gunicorn core.wsgi:application
   ```

</details>
