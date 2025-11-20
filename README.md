# Python Getting Started

A barebones Django app, which can easily be deployed to Heroku.

This application supports the tutorials for both the [Cedar and Fir generations](https://devcenter.heroku.com/articles/generations) of the Heroku platform. You can check them out here:

- [Getting Started on Heroku with Python](https://devcenter.heroku.com/articles/getting-started-with-python)
- [Getting Started on Heroku Fir with Python](https://devcenter.heroku.com/articles/getting-started-with-python-fir)

## Deploying to Heroku

Using resources for this example app counts towards your usage. [Delete your app](https://devcenter.heroku.com/articles/heroku-cli-commands#heroku-apps-destroy) and [database](https://devcenter.heroku.com/articles/heroku-postgresql#removing-the-add-on) as soon as you are done experimenting to control costs.

### Deploy on Heroku [Cedar](https://devcenter.heroku.com/articles/generations#cedar)

By default, apps use Eco dynos if you are subscribed to Eco. Otherwise, it defaults to Basic dynos. The Eco dynos plan is shared across all Eco dynos in your account and is recommended if you plan on deploying many small apps to Heroku. Learn more about our low-cost plans [here](https://blog.heroku.com/new-low-cost-plans).

Eligible students can apply for platform credits through our new [Heroku for GitHub Students program](https://blog.heroku.com/github-student-developer-program).

```term
$ git clone https://github.com/heroku/python-getting-started
$ cd python-getting-started
$ heroku create
$ git push heroku main
$ heroku open
```

### Deploy on Heroku [Fir](https://devcenter.heroku.com/articles/generations#fir)

By default, apps on [Fir](https://devcenter.heroku.com/articles/generations#fir) use 1X-Classic dynos. To create an app on [Fir](https://devcenter.heroku.com/articles/generations#fir) you'll need to
[create a private space](https://devcenter.heroku.com/articles/working-with-private-spaces#create-a-private-space)
first.

```term
$ git clone https://github.com/heroku/python-getting-started
$ cd python-getting-started
$ heroku create --space <space-name>
$ git push heroku main
$ heroku ps:wait
$ heroku open
```

For more information about using Python on Heroku, see these Dev Center articles:

- [Python on Heroku](https://devcenter.heroku.com/categories/python)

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
