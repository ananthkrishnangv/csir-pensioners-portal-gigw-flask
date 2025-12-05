
# CSIR Pensioners Portal — GIGW 3.0 Build

This repository contains a lightweight Flask application scaffolded for the CSIR Pensioners Portal with **GIGW 3.0**-aligned patterns (accessibility, quality, and lifecycle), multilingual support, and a footer that links to national portals.

> **Build date:** auto-injected in pages via `last_updated` (see `app.py`).

---

## ✅ Features Implemented

### 1) CSIR Identity & Branding
- Top **brand bar** with bilingual CSIR identity lines.
- Site header with CSIR logo and lab line: *CSIR‑SERC • Chennai*.

### 2) National Portals Footer Strip
- Footer includes a **National Portals** strip with links and logo placeholders for:
  - National Portal of India (india.gov.in)
  - MyGov
  - DigiLocker
  - UMANG
  - NIC
- Accessible: descriptive `alt` text + `aria-label` for each link; keyboard focus styles.
- Replace placeholders in `static/img/`: `india_portal.png`, `mygov.png`, `digilocker.png`, `umang.png`, `nic.png`.

### 3) Multilingual (English / हिंदी / தமிழ்)
- Language files under `i18n/` (`en.json`, `hi.json`, `ta.json`).
- Language switcher in header; selection persists via cookie; or via `?lang=` query param.

### 4) Accessibility Patterns
- Semantic HTML with landmarks (`header`, `nav`, `main`, `footer`).
- **Skip to main** link; ARIA labels; logical tab order; visible focus; alt text.
- High color contrast using CSIR palette.

### 5) Announcements Module
- REST API: list/create/update/delete announcements.
- Public listing on homepage; live region updates.
- Admin-only write operations protected by JWT.

### 6) Downloads & Document Management
- Categories: `public`, `employee`, `pensioner`, `life_certificate`.
- Upload (JWT required); list and download endpoints.
- Files stored under `storage/` with per-category folders.

### 7) Pensioners Module
- API to list/create/update pensioners.
- Dashboard shows table + quick summary counts by status.

### 8) Finance (Monthly Disbursement)
- Upload Excel (`.xlsx`) with columns **Date** and **Amount**.
- Server aggregates to **month-wise totals** and stores them.
- Dashboard renders **line chart** using Chart.js.

### 9) Auth & Security
- `/api/login` issues **JWT** (HS256) for authenticated actions.
- Configurable `MAX_CONTENT_LENGTH` (50 MB) and environment-driven secrets.
- Reverse proxy and HTTPS ready in deploy docs.

### 10) Deployment Docs (AlmaLinux 10)
- `deploy-docs-almalinux10-gigw/` provides step-by-step setup for Nginx + systemd + Certbot.

---

## 🏗️ Project Layout
```
csir-pensioners-portal-gigw/
├─ app.py                 # Flask app factory & routes
├─ config.py              # Configuration class
├─ models.py              # SQLAlchemy models (User, Announcement, FileAsset, Pensioner, Disbursement)
├─ auth.py                # Password hashing, JWT issuing & decorator
├─ init_db.py             # Initialize DB & seed admin + sample announcement
├─ i18n/                  # en.json, hi.json, ta.json
├─ i18n_util.py           # i18n loader & context processor
├─ blueprints/
│  ├─ announcements.py    # /api/announcements
│  ├─ files.py            # /api/files (upload/list/download)
│  ├─ pensioners.py       # /api/pensioners
│  └─ finance.py          # /api/finance (Excel upload & monthly totals)
├─ templates/             # Jinja templates with footer National Portals
│  ├─ base.html           # header/footer + national portals strip
│  ├─ index.html          # announcements list
│  ├─ downloads.html      # files by category
│  ├─ dashboard.html      # pensioners table + monthly disbursement chart
│  ├─ accessibility.html  # statement
│  ├─ sitemap.html        # sitemap
│  ├─ policy_logo.html    # logo policy
│  ├─ help.html           # help
│  ├─ contact.html        # contact
│  └─ feedback.html       # feedback
├─ static/
│  ├─ css/theme.css       # styling and focus/contrast
│  ├─ js/dashboard.js     # chart & table rendering
│  └─ img/                # csir_logo.png, favicon.png, portal logos (placeholders)
├─ storage/               # file storage roots
│  ├─ public/
│  ├─ employees/
│  ├─ pensioners/
│  └─ life_certificates/
└─ requirements.txt
```

---

## 🚀 Running Locally (Dev)
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python init_db.py
python app.py
```
- Browse: `http://127.0.0.1:5000/`
- Seeded admin user: `admin` / `admin123`

---

## 🔐 Authentication Flow (JWT)
1. **Login**
```bash
curl -s -X POST http://127.0.0.1:5000/api/login   -H 'Content-Type: application/json'   -d '{"username":"admin","password":"admin123"}'
```
Response contains `token` (Bearer JWT).

2. **Use token** for protected endpoints (examples below).

---

## 📢 Announcements API
- **List** (public):
```bash
curl -s http://127.0.0.1:5000/api/announcements/
```
- **Create** (admin):
```bash
curl -s -X POST http://127.0.0.1:5000/api/announcements/   -H 'Authorization: Bearer <TOKEN>' -H 'Content-Type: application/json'   -d '{"title":"Pension Release","body":"Disbursement scheduled for 7th."}'
```
- **Update/Delete** similarly at `/api/announcements/<id>`.

---

## 📂 Files / Downloads API
- **Upload** (admin/employee/pensioner):
```bash
curl -s -X POST http://127.0.0.1:5000/api/files/upload   -H 'Authorization: Bearer <TOKEN>'   -F 'category=public' -F 'file=@/path/to/document.pdf'
```
- **List** by category (public):
```bash
curl -s http://127.0.0.1:5000/api/files/list/public
```
- **Download**: `/api/files/download/<category>/<filename>`

---

## 👥 Pensioners API
- **List** (public):
```bash
curl -s http://127.0.0.1:5000/api/pensioners/
```
- **Create/Update** (admin): use JSON payloads at `/api/pensioners/` and `/api/pensioners/<id>`.

---

## 💸 Finance API (Monthly Disbursement)
- **Upload Excel** (admin): expects columns `Date` and `Amount`.
```bash
curl -s -X POST http://127.0.0.1:5000/api/finance/upload-excel   -H 'Authorization: Bearer <TOKEN>'   -F 'file=@/path/to/disbursement.xlsx'
```
- **Monthly totals** (public):
```bash
curl -s http://127.0.0.1:5000/api/finance/monthly
```
- Dashboard renders a line chart (Chart.js) from this endpoint.

---

## 🌐 National Portals Logos — Where to place
- Put official logos in `static/img/` with **exact names**:
  - `india_portal.png` (National Portal of India)
  - `mygov.png`
  - `digilocker.png`
  - `umang.png`
  - `nic.png`

> The footer uses `alt` text and `aria-label` to keep the section accessible.

---

## ⚙️ Configuration
- Copy `.env.example` to `.env` and set:
```
SECRET_KEY=change-this-in-prod
DATABASE_URL=sqlite:///portal.db
STORAGE_ROOT=storage
DEFAULT_LANG=en
```
- All values can be overridden via environment variables in production.

---

## 📦 Deployment (Summary)
- See `deploy-docs-almalinux10-gigw/README_AlmaLinux10_GIGW.md`.
- Configure `systemd` service + Nginx reverse proxy; enable HTTPS with Certbot.

---

## 🧪 Notes & Next Steps
- Add content policies: Privacy, Copyright, Hyperlinking, Content Review.
- Integrate role management (employee/pensioner UI) and CSIR-auth SSO (if available).
- Replace placeholder images with official CSIR and portal logos.
- Run an **accessibility audit** (e.g., axe, WAVE) before STQC.

---

## License
Internal CSIR build assets. External trademarks/logos belong to their respective owners.
