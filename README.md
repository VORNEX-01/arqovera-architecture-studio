# ARQOVERA — Architecture & Objects

An independent architecture studio concept with a multi-page editorial website, curated furniture catalogue and Django-powered enquiry system.

## Stack
- Frontend: React, TypeScript, Vite, React Router, Lucide
- Backend: Django, Django REST Framework
- Database: SQLite for local development
- Admin: Django Admin for product catalogue and enquiries

## Run locally

1. Backend:
   ```powershell
   cd backend
   ..\.venv\Scripts\python.exe manage.py migrate
   ..\.venv\Scripts\python.exe manage.py seed_catalog
   ..\.venv\Scripts\python.exe manage.py runserver
   ```

2. Frontend in another terminal:
   ```powershell
   cd frontend
   npm run dev
   ```

3. Admin:
   ```powershell
   cd backend
   ..\.venv\Scripts\python.exe manage.py createsuperuser
   ```
   Then open /admin/.

## Pages and functionality
- Home: full-screen auto-advancing hero, long editorial landing page, projects, services, studio method, objects and journal.
- Selected Work: project archive with category filters and project detail modals.
- Studio: practice overview and design principles.
- Objects: searchable and filterable furniture catalogue, sorting, favourites and product quick-view modal.
- Journal: editorial notes and reading modal.
- Contact: validated project enquiry form connected to the API.
- Header hover dropdowns, responsive mobile navigation, responsive layouts and custom footer.
- Product records and enquiries are stored in the database and managed through Django Admin.

## API
- GET /api/health/
- GET /api/products/?search=...
- GET /api/products/{id}/
- POST /api/inquiries/
- POST /api/newsletter/

## Configuration
- Frontend: copy `.env.example` to `.env` and set `VITE_API_BASE_URL`.
- Backend: use `.env.example` as a reference for Django environment variables.
- SQLite is configured for local development. A production database and deployment environment still need to be provisioned before launch.

## Product catalogue and imagery
The catalogue references real designer products from Vitra, Muuto, Flos and HAY. Prices are indicative EUR observations from European retail listings and may vary by finish/configuration. For example, the Vitra Eames Lounge Chair & Ottoman listing was observed from €8,759, the Eames DSR from €290 and the Occasional Table LTR at €295. Flos lists the IC Lights T1 Low at €545. Product photographs are direct image assets from brand/dealer pages; verify image usage rights and availability before a commercial launch. Architectural/editorial photography is served from Unsplash.

## Brand research
A preliminary exact-name web search for ARQOVERA did not surface an established architecture studio using the exact name. Unrelated references exist, so this is not trademark or domain clearance.

## Production deployment

### Cloudflare Pages (frontend)
- Root directory: frontend
- Build command: npm run build
- Build output directory: dist
- Production environment variable: VITE_API_BASE_URL=https://YOUR-BACKEND-DOMAIN/api
- SPA routing is configured by frontend/public/_redirects.

### Python web service (backend)
- Root directory: backend
- Runtime: Python 3.12
- Install command: pip install -r requirements.txt
- Start command: python manage.py migrate --noinput && python manage.py collectstatic --noinput && gunicorn config.wsgi:application --bind 0.0.0.0:$PORT
- Set DJANGO_DEBUG=false, a unique DJANGO_SECRET_KEY, DJANGO_ALLOWED_HOSTS, DJANGO_CORS_ORIGINS, DJANGO_CSRF_TRUSTED_ORIGINS, and DATABASE_URL.
- DATABASE_URL must be the Neon PostgreSQL connection string. Use the pooled connection string for the running service when Neon provides one.
- DJANGO_ALLOWED_HOSTS is the backend hostname only (without scheme); CORS and CSRF origins include https:// and contain the frontend origin.

Do not commit real .env files, database credentials, or production secrets.
