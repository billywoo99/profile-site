
Shin-woo.com --------------
### Deploy on Heroku [Fir](https://devcenter.heroku.com/articles/generations#fir)

By default, apps on [Fir](https://devcenter.heroku.com/articles/generations#fir) use 1X-Classic dynos. To create an app on [Fir](https://devcenter.heroku.com/articles/generations#fir) you'll need to
[create a private space](https://devcenter.heroku.com/articles/working-with-private-spaces#create-a-private-space)
first.

For more information about using Python on Heroku, see these Dev Center articles:

- [Python on Heroku](https://devcenter.heroku.com/categories/python)

Django holds static files in templates folder
For any files in templates directory is modified then run 'python manage.py collectstatic' before uploading to production

Project Knowledge Base: Django "my-profile" App
1. Project Overview
•	Framework: Django 5.2 (Python)
•	Deployment: Heroku (with WhiteNoise for static files, Gunicorn for WSGI)
•	Environments: Local (SQLite), Production (PostgreSQL via Heroku RDS)
•	App Structure: Renamed from gettingstarted to my-profile (all references updated)
•	Static & Templates: Uses Bootstrap 5, Bootstrap Icons, and a custom site.css for styling
2. Key Configuration Details
Database
•	Local: SQLite (default for development)
•	Production: PostgreSQL (Heroku RDS, DATABASE_URL environment variable)
•	Migration: Procfile includes a release phase to auto-run migrations on deploy
•	Fallback: If DATABASE_URL is missing, falls back to SQLite to avoid migration errors
Static Files
•	WhiteNoise serves static files in production
•	collectstatic must be run before deployment to generate hashed filenames and manifest
•	STATICFILES_DIRS includes my-profile/static for custom assets
•	STATIC_URL is /static/
•	ManifestStaticFilesStorage ensures hashed asset references
Templates
•	Base Template: base.html with Bootstrap, icons, and custom CSS
•	Extending: All templates extend base.html (must be the first tag in each template)
•	Static Tag: {% load static %} used after {% extends %}
3. Features & Functionality
Navbar & Header
•	Responsive: Bootstrap navbar, left-aligned, no collapse on mobile
•	Active Tab Highlight: Blue background, white text, rounded corners, shadow
•	Consistent Button Styling: Header and navbar buttons use the same blue color scheme (#2563eb), with no underline on hover
About Page
•	Profile Section: Brief professional summary, resource links (LinkedIn, GitHub, Email, Phone, Resume PDF)
•	Resource Links: Inline, icon + text, no bullets, visually hidden labels for accessibility
•	Resume Download: Uses {% static 'William_Woo.pdf' %} with download attribute
Comments System
•	Form: Users can submit name, email, and comment (timestamped)
•	Model: Comment model with fields: name, email, comment, created_at
•	Storage: Comments saved to my_profile_comment table (PostgreSQL/SQLite)
•	Display: Comment display section can be toggled in the template
4. Development & Deployment Workflow
Local Development
•	Start Server:
pkill -f "manage.py runserver" || true
python manage.py runserver 0.0.0.0:8000
•	Collect Static Files: python manage.py collectstatic --no-input --clear
•	Migrations:
python manage.py makemigrations
python manage.py migrate
Heroku Deployment
•	Provision Postgres: heroku addons:create heroku-postgresql:essential-0 --app <app-name>
•	Deploy: git push heroku main
•	Run Migrations: heroku run python manage.py migrate --app <app-name>
•	Domain & SSL:
o	Add custom domain in Heroku dashboard
o	Point DNS CNAME to Heroku DNS target
o	Enable Automated Certificate Management (ACM) for SSL
5. Troubleshooting & Best Practices
•	500 Errors: Check template tag order ({% extends %} must be first), ensure all static files are collected, and server is restarted.
•	Static Asset Issues: Always run collectstatic and restart the server after CSS/asset changes. Hard refresh browser to clear cache.
•	Database Connection: For VS Code PostgreSQL extension, use the actual RDS hostname as "Host", not the Heroku identifier. Example:
o	Host: c57oa7dm3pc281.cluster-czrs8kj4isg7.us-east-1.rds.amazonaws.com
o	Database: d4le5eqo1obf51
o	User: u47c8nk38lht41
o	Password: (your password)
o	Port: 5432
o	SSL: enabled
•	Security: Never set DEBUG=True in production. Use environment variables to control debug mode.
6. Design System
•	Color Palette: Consolidated to a single blue (#2563eb) and neutral grays for a professional, cohesive look.
•	Buttons & Links: Consistent styling, no underline on hover, clear active state.
•	Cards & Forms: Modern, card-based layout with subtle shadows, rounded corners, and smooth transitions.
•	Accessibility: Uses visually hidden labels for icons, proper form labeling, and keyboard navigation.
7. Useful SQL
•	View All Comments: SELECT * FROM myprofilecomment ORDER BY created_at DESC;
8. VS Code PostgreSQL Extension Setup
•	Connection Name: Any friendly label (e.g., shin-woo (Heroku))
•	Host: c57oa7dm3pc281.cluster-czrs8kj4isg7.us-east-1.rds.amazonaws.com
•	Database: d4le5eqo1obf51
•	User: u47c8nk38lht41
•	Password: (your password)
•	SSL: true (required for AWS RDS)
•	Server Group: Servers
9. Common Issues & Fixes
•	"nodename nor servname provided, or not known": Host field must be the actual RDS hostname, not the Heroku identifier.
•	"Missing staticfiles manifest entry": Run collectstatic and restart the server.
•	Template errors: {% extends "base.html" %} must be the first tag in every template.



### Professional Projects:
AI/ML & LLM Systems
LLM‑Powered AI Assistant (0→1 Launch) — Delivered NLU, voice UI, and task‑extraction pipelines; improved user satisfaction 12% and adoption 15% across 50K+ users.

Generative AI Workflow Integration — Built prompt pipelines and evaluation loops; reduced task friction 22% and increased engagement 18%.

AI/ML Automation & Forecasting Platform — Improved forecasting accuracy 30%, reduced analyst cycle times 40%, and unlocked $2M+ annual savings.

Real‑Time Communications (RTC) & Distributed Systems
Multimodal RTC Platform — Delivered sub‑200ms latency and 99.9% uptime for 1M+ active users across distributed voice/video/messaging infrastructure.

Cloud Modernization (Delta Air Lines, Hertz) — Increased release velocity 20% and reduced infra costs 15% across AWS, GCP, and Azure.

Enterprise Governance, Security & Compliance
AI Governance & Executive Reporting — Built KPI/OKR frameworks, risk registers, and C‑suite reporting cadences; improved forecasting accuracy 30%.

Regulated Compliance (Boeing) — Closed 12 critical compliance gaps ahead of deadlines; zero audit findings; accelerated closure rates 35%.

Enterprise Platforms & Workflow Automation
CRM & Workflow Automation — Reduced manual processing 35%, improved data quality 28%, and drove BI adoption for 500+ users.

Enterprise Web & Backend Systems — Owned architecture, integrations, and multi‑year delivery across enterprise and government clients.

Impact Highlights
+12% user satisfaction

+15% adoption

–22% task friction

+18% engagement

+30% forecasting accuracy

–40% deployment cycle times

$2M+ annual savings

99.9% uptime at 1M+ users

+35% compliance closure acceleration
