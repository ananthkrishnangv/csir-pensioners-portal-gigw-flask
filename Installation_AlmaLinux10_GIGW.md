
# CSIR Pensioners Portal (GIGW 3.0) – Deployment on AlmaLinux 10

This build adds CSIR branding, multilingual support (English/Hindi/Tamil), and accessibility patterns aligned to **GIGW 3.0** (mapped to WCAG 2.1 AA). Use these steps to deploy with Nginx + systemd.

## National portals logos (assets)
Place the official logos in `static/img/` with these filenames:
- `india_portal.png` — National Portal of India logo
- `mygov.png` — MyGov logo
- `digilocker.png` — DigiLocker logo
- `umang.png` — UMANG logo
- `nic.png` — NIC logo

## 1) Prepare server
```bash
sudo dnf update -y
sudo dnf install -y epel-release git python3 python3-pip python3-venv nginx
```
Enable HTTP/HTTPS via FirewallD and start Nginx.
```bash
sudo systemctl enable --now nginx
sudo firewall-cmd --permanent --add-service=http
sudo firewall-cmd --permanent --add-service=https
sudo firewall-cmd --reload
```

## 2) Deploy portal
```bash
sudo mkdir -p /var/www
sudo unzip csir-pensioners-portal-gigw.zip -d /var/www/
cd /var/www/csir-pensioners-portal-gigw
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python init_db.py
```

## 3) systemd service
```bash
sudo tee /etc/systemd/system/csir.service > /dev/null << 'EOF'
[Unit]
Description=CSIR Pensioners Portal (Gunicorn)
After=network.target

[Service]
User=nginx
Group=nginx
WorkingDirectory=/var/www/csir-pensioners-portal-gigw
Environment="SECRET_KEY=<strong-secret>"
ExecStart=/var/www/csir-pensioners-portal-gigw/.venv/bin/gunicorn -w 3 -b 127.0.0.1:8000 app:app
Restart=always

[Install]
WantedBy=multi-user.target
EOF
sudo systemctl daemon-reload
sudo systemctl enable --now csir.service
```

## 4) Nginx reverse proxy
```bash
sudo tee /etc/nginx/conf.d/csir.conf > /dev/null << 'CONF'
server {
  listen 80;
  server_name your.domain;
  location / {
    proxy_pass http://127.0.0.1:8000;
    proxy_set_header Host $host;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Proto $scheme;
  }
  client_max_body_size 50M;
}
CONF
sudo nginx -t && sudo systemctl reload nginx
```

## 5) HTTPS (Certbot via EPEL)
```bash
sudo dnf install -y certbot python3-certbot-nginx
sudo certbot --nginx -d your.domain
sudo certbot renew --dry-run
```

## 6) Multilingual & Accessibility
- Language switcher at header: English / हिंदी / தமிழ்.
- Fonts loaded for Latin + **Devanagari** + **Tamil** (Noto Sans families).
- Skip link, ARIA landmarks, keyboard focus, alt text, live regions.
- Footer shows **last updated** string, policy links, accessibility page and sitemap.

## 7) Branding
Replace placeholders:
- `static/img/csir_logo.png` → official CSIR logo
- `static/img/favicon.png` → favicon derived from official mark
- `static/img/og-card.png` → social card
- National portals logos as listed above

## 8) Notes for GIGW/STQC
- Follow **GIGW 3.0** checklist for Quality, Accessibility (WCAG 2.1 AA), Cybersecurity, Lifecycle.
- Publish policies: Copyright, Privacy, Hyperlinking, CMAP, Content Review, Contingency.
- Ensure domain on `gov.in` or `nic.in` and **link to the National Portal of India** (now in footer).
