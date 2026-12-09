# CafeFlow — Interactive Portfolio Demo

A browser-based, synthetic-data demonstration of the workflow behind a mobile-first cafe POS and management PWA. It is intentionally independent from the real cafe, its employees, its menu prices and its Supabase database.

## Preview

![Mobile receipt](screenshots/mobile-receipt.png)

![Desktop order workspace](screenshots/desktop-order.png)

## Try it

Open the published GitHub Pages site (after enabling Pages for this repository), or run locally:

```bash
python -m http.server 5500 --directory docs
```

Open `http://localhost:5500`. You can also open `docs/index.html` directly. No credentials or npm packages are required.

1. Choose a table. Empty tables open the product tab; occupied tables open the receipt on mobile.
2. Add an Americano and a tea. Split by product, or record a partial cash/card payment.
3. Pay the remaining amount, close the table, and open Reports.
4. Try moving, merging or splitting unpaid tables and advancing kitchen tickets.
5. Use **Reset** to clear the current demo session.

## What this showcases

The private production project uses React, TypeScript, Vite, Supabase Auth/PostgreSQL/Realtime/Edge Functions, and Firebase Hosting. It supports real-time multi-device order state, 45 initial tables, 88 initial products, partial payments, role-based permissions, stock/recipes, customer/supplier accounts and in-app Z reports. The portfolio demo separately simulates representative POS and kitchen workflows with 18 fictional sample products and 45 tables.

The public demo is implemented in HTML, CSS and JavaScript. It makes no API calls, contains no real credentials or transactions, does not use the real backend, and stores its simulation only in the browser tab's session. It is not the production PWA, does not implement cross-device synchronization/authentication, inventory accounting, accounts receivable/payable or fiscal integration, and does not process card payments. For clarity, the demo limits some table operations and item-based payment to unadjusted/unpaid receipts.

## Architecture (production project)

```mermaid
graph LR
  P[React / TypeScript PWA] --> A[Supabase Auth]
  P --> R[PostgreSQL RPC / RLS]
  P --> E[Edge Functions]
  R --> D[(PostgreSQL)]
  D --> T[Realtime]
  T --> P
  H[Firebase Hosting] --> P
```

## Publish this demo (GitHub Pages)

Create a **new** public repository called `cafeflow-demo`. Push the contents of this ZIP. In GitHub repository Settings → Pages, choose Deploy from a branch, `main`, `/docs`, and Save. Copy the Pages URL that GitHub displays. Do not connect a production database, copy a production `.env.local`, or use the live cafe hosting target. An independent Firebase Hosting project is also possible with the included configuration; explicitly specify the demo project's ID, never the production hosting project.

## Verification

Chromium browser tests passed for table rendering, adding products, item and mixed payments, close/report, split/move/merge, kitchen transition, and widths 320/360/390/430/720. Tests injected the exact HTML, CSS and JS into a local browser because direct localhost navigation was blocked in the preparation environment; no external requests or browser errors occurred. Actual Safari/device, deployment and HTTP/CSP headers still require verification. Screenshots in this repository come from that synthetic demo, not real customers or sales.

Run the local automated browser checks with Python Playwright (see `tests/README.md`).
