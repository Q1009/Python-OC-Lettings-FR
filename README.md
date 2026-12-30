## Summary

Website for Orange County Lettings

## Documentation

The technical documentation (project description, installation, data model, programming interfaces, user guide, deployment) is written in reStructuredText and built with [Sphinx](https://www.sphinx-doc.org/). The sources are in the [`docs/`](docs/) directory.

The published documentation is available on Read the Docs:
[https://oc-lettings-q1009.readthedocs.io/en/latest/](https://oc-lettings-q1009.readthedocs.io/en/latest/)

### Build the HTML version locally

In the CLI (the documentation dependencies are separate from the project ones):

- `pip install -r docs/requirements.txt` (first time only)
- `cd docs`
- `make html` (Windows: `.\make.bat html`)

The generated page is then available at `docs/_build/html/index.html`: open it in a browser.

## Local Development

### Prerequisites

- GitHub account with read access to this repository
- Git CLI
- SQLite3 CLI
- Python interpreter, version 3.13 (version used by the CI pipeline and the Docker image)

In the rest of the local development documentation, it is assumed that the `python` command in your OS shell runs the Python interpreter above (unless a virtual environment is activated).

### macOS / Linux

#### Clone the repository

- `cd /path/to/put/project/in`
- `git clone https://github.com/OpenClassrooms-Student-Center/Python-OC-Lettings-FR.git`

#### Create the virtual environment

- `cd /path/to/Python-OC-Lettings-FR`
- `python -m venv venv`
- `apt-get install python3-venv` (If the previous step has errors with a package not found on Ubuntu)
- Activate the environment: `source venv/bin/activate`
- Confirm that the `python` command runs the Python interpreter in the virtual environment: `which python`
- Confirm that the interpreter version is 3.13: `python --version`
- Confirm that the `pip` command runs the pip executable in the virtual environment: `which pip`
- To deactivate the environment: `deactivate`

#### Run the site

- `cd /path/to/Python-OC-Lettings-FR`
- `source venv/bin/activate`
- `pip install --requirement requirements.txt`
- `python manage.py runserver`
- Go to `http://localhost:8000` in a browser.
- Confirm that the site works and that navigation is possible (you should see several profiles and lettings).

#### Linting

- `cd /path/to/Python-OC-Lettings-FR`
- `source venv/bin/activate`
- `flake8`

#### Unit tests

- `cd /path/to/Python-OC-Lettings-FR`
- `source venv/bin/activate`
- `pytest`

#### Database

- `cd /path/to/Python-OC-Lettings-FR`
- Open a shell session: `sqlite3`
- Connect to the database: `.open oc-lettings-site.sqlite3`
- Display tables in the database: `.tables`
- Display columns in the profiles table: `pragma table_info(Python-OC-Lettings-FR_profile);`
- Run a query on the profiles table: `select user_id, favorite_city from Python-OC-Lettings-FR_profile where favorite_city like 'B%';`
- `.quit` to exit

#### Admin panel

- Go to `http://localhost:8000/admin`
- Log in with username `admin`, password `Abc1234!`

### Windows

Using PowerShell, same as above except:

- To activate the virtual environment: `.\venv\Scripts\Activate.ps1`
- Replace `which <my-command>` with `(Get-Command <my-command>).Path`

### Run the Docker image locally

Test the published Docker image without installing Python or the project dependencies. Requires Docker Desktop (macOS/Windows) or Docker Engine (Linux) to be installed and running. The image is multi-arch (`linux/amd64` and `linux/arm64`), so it works on both Intel and Apple Silicon Macs. The commands below are identical on macOS, Linux and Windows (PowerShell).

#### Pull the image

- `docker pull q1009/oc-lettings:latest`

#### Run a container

```bash
docker run -d --name oc-lettings -p 8000:8000 \
  -e SECRET_KEY="local-test-key" \
  -e DEBUG="True" \
  -e ALLOWED_HOSTS="localhost,127.0.0.1" \
  <DOCKERHUB_USERNAME>/oc-lettings:latest
```

- `-d` runs the container in the background (detached mode) and gives your terminal back immediately.
- `-p 8000:8000` publishes the container's port 8000 on your machine.
- `SECRET_KEY` and `ALLOWED_HOSTS` are mandatory: the application crashes without them (the `.env` file is not copied into the image). Any value works locally — the key is only used to sign session cookies and CSRF tokens, it is not verified against anything. Do not reuse your production key.
- `SENTRY_DSN` is optional; omit it locally.
- `CSRF_TRUSTED_ORIGINS` is optional locally (only needed when the site is served over HTTPS behind a reverse proxy, as on Render); omit it.

#### Test the site

- Go to `http://localhost:8000` in a browser.
- Confirm that the site works and that navigation is possible (you should see several profiles and lettings).
- Admin panel: go to `http://localhost:8000/admin` and log in with username `admin`, password `Abc1234!`.

#### Manage the container

- View the logs: `docker logs -f oc-lettings`
- Stop the container: `docker stop oc-lettings`
- Start it again: `docker start oc-lettings`
- Remove the container: `docker rm oc-lettings`

## Monitoring with Sentry

### How it is implemented

- The `sentry-sdk` package (in `requirements.txt`) is initialized in `oc_lettings_site/settings.py` with `sentry_sdk.init()`, using the `DjangoIntegration`.
- The DSN is read from the `SENTRY_DSN` environment variable (loaded from the `.env` file via `python-dotenv`). If the variable is unset or empty, the SDK initializes without a DSN and no data is sent.
- The `DjangoIntegration` is configured with `middleware_spans=True`, `signals_spans=True` (with `pre_init`/`post_init` denylisted), `cache_spans=False` and `http_methods_to_capture=("GET",)`.
- Tracing is enabled with `traces_sample_rate=1.0` and profiling with `profile_session_sample_rate=1.0` (`profile_lifecycle="trace"`). Both capture 100% of requests/sessions: reduce these rates in production.
- The views in `lettings/views.py` and `profiles/views.py` contain custom instrumentation: Sentry metrics on the index pages, and `capture_message` / `capture_exception` calls on the detail pages.
- The `/sentry-debug/` route (`oc_lettings_site/views.py`) deliberately raises a `ZeroDivisionError` to test the integration.

### Setup

1. Create a project on [sentry.io](https://sentry.io) (platform: Django) and copy its DSN.
2. **Local development**: add `SENTRY_DSN=<your-dsn>` to the `.env` file at the repository root.
3. **CI/CD**: add `SENTRY_DSN` as a GitHub Actions secret (used by both workflows) and as an environment variable of the Render service.
4. **Verify**: start the site, open `http://localhost:8000/sentry-debug/`, and confirm the exception appears in the Sentry dashboard (Issues).

### What it monitors

| Category | What is collected |
|----------|-------------------|
| Errors | Unhandled exceptions are captured automatically. Detail pages additionally call `capture_exception` with context (username or letting id, requested URL) before raising `Http404`. |
| Performance (tracing) | Transaction traces for incoming GET requests, including middleware and database signal spans (`traces_sample_rate`). |
| Profiling | Function-level profiles of traced sessions (`profile_session_sample_rate`). |
| Custom metrics | On each index page view: `lettings.index.views` / `profiles.index.views` (counter), `lettings.total_count` / `profiles.total_count` (gauge), `*.index.query_time` and `*.index.response_time` (distributions, in milliseconds). |
| Custom events | `Letting detail page visited` / `Profile detail page visited` messages (`capture_message`, level `info`) with extra context: letting id and title, or username and favorite city, plus the requested URL. |
| User information | User info collection is enabled (`data_collection={"user_info": True}`). |

All of this is visible in the Sentry dashboard: **Issues** for errors, **Explore → Metrics** for the custom metrics, and **Performance/Profiles** for traces and profiles.

## Deployment

### Overview

Deployment is fully automated via GitHub Actions and follows this flow:

```
Push on main
  → CI (compile, test, lint)
  → Package: build and push Docker image to Docker Hub (tags: <sha> and latest)
  → CD: call Render API to deploy the <sha>-tagged image to the Render service
```

1. **CI** (`.github/workflows/ci.yml`): triggers on every push. Runs in order: Django check (`manage.py check`), tests with coverage >= 80%, flake8 lint. If the branch is `main` and everything passes, the `package` job builds the Docker image (multi-arch `linux/amd64` and `linux/arm64`) and pushes it to Docker Hub with two tags: the commit SHA and `latest`.

2. **CD** (`.github/workflows/cd.yml`): triggers automatically at the end of the CI workflow on the `main` branch, only if CI succeeded. It calls the Render REST API to redeploy the service with the Docker image tagged with the commit SHA.

### Required configuration

#### GitHub secrets

Configure the following secrets in **Settings → Secrets and variables → Actions** of the GitHub repository:

| Secret | Description |
|--------|-------------|
| `SECRET_KEY` | Django secret key (required, used by `settings.py`) |
| `DEBUG` | `True` or `False` (default: `True` if absent) |
| `ALLOWED_HOSTS` | Comma-separated list of allowed hosts, e.g.: `mysite.onrender.com,localhost` |
| `CSRF_TRUSTED_ORIGINS` | Comma-separated list of trusted HTTPS origins for POST requests, e.g.: `https://mysite.onrender.com` (required in production, optional locally) |
| `SENTRY_DSN` | Sentry DSN for error tracking (optional) |
| `DOCKERHUB_USERNAME` | Docker Hub username |
| `DOCKERHUB_TOKEN` | Docker Hub access token (Settings → Security → New access token) |
| `RENDER_SERVICE_ID` | Render service ID (visible in the Render dashboard URL: `https://dashboard.render.com/web/srv-xxxx`) |
| `RENDER_API_KEY` | Render API key (Render Dashboard → Account Settings → API Keys) |

#### Render service

The Render service must be configured as a **Web Service** with the following settings:

- **Runtime**: `Docker` (deployment from a Docker image, not from a Git repo)
- **Environment variables** to set in the Render dashboard:
  - `SECRET_KEY`: same value as the GitHub secret
  - `DEBUG`: `False` in production
  - `ALLOWED_HOSTS`: the Render domain, e.g.: `my-app.onrender.com`
  - `CSRF_TRUSTED_ORIGINS`: the Render domain with the `https://` scheme, e.g.: `https://my-app.onrender.com`. Required since Django 4.0: without it, POST requests (e.g. the admin login) fail with `Origin checking failed - https://my-app.onrender.com does not match any trusted origins`, because Render's proxy forwards requests to Django over HTTP while the browser sends an `https://` origin.
  - `SENTRY_DSN`: (optional)
  - `PORT`: Render injects it automatically (default: 8000 in the Dockerfile)

### Deployment steps

Deployment is **automatic**: simply push code to the `main` branch.

1. **Verify CI passes**: go to the **Actions** tab of the GitHub repository and confirm the CI workflow is green (compile, test, lint, package).

2. **Verify Docker push**: the `package` job must have pushed the image to Docker Hub. Check `https://hub.docker.com/r/<DOCKERHUB_USERNAME>/oc-lettings/tags` that the `<sha>` and `latest` tags are present.

3. **Verify CD triggering**: in the **Actions** tab, the CD workflow must have triggered automatically after CI finished. If it failed, check the logs of the `Deploy image to Render` step.

4. **Verify deployment on Render**: go to the Render dashboard, the service should show a new deployment event in progress or completed. Once finished, the application is accessible at the service URL (e.g.: `https://my-app.onrender.com`).

#### Manual deployment (fallback)

If automatic CD fails, you can manually redeploy:

```bash
curl -fsS -X POST \
  "https://api.render.com/v1/services/<RENDER_SERVICE_ID>/deploys" \
  -H "Authorization: Bearer <RENDER_API_KEY>" \
  -H "Content-Type: application/json" \
  -d '{"image": "<DOCKERHUB_USERNAME>/oc-lettings:<COMMIT_SHA>"}'
```

Replace `<RENDER_SERVICE_ID>`, `<RENDER_API_KEY>`, `<DOCKERHUB_USERNAME>` and `<COMMIT_SHA>` with the corresponding values. Alternatively, you can use `latest` to replace `<COMMIT_SHA>`.

#### Troubleshooting

| Symptom | Probable cause | Solution |
|----------|---------------|----------|
| The `package` job does not start | The branch is not `main` | Push to `main` |
| CD does not trigger | CI failed | Fix the CI error first |
| `401` error on Render call | `RENDER_API_KEY` invalid or expired | Regenerate the API key on Render |
| `404` error on Render call | `RENDER_SERVICE_ID` incorrect | Check the ID in the Render dashboard URL |
| Image does not start on Render | Missing environment variables | Check `SECRET_KEY`, `ALLOWED_HOSTS`, `DEBUG` in the Render dashboard |
| `403` on admin login: `Origin checking failed ... does not match any trusted origins` | `CSRF_TRUSTED_ORIGINS` missing or without the `https://` scheme | Set `CSRF_TRUSTED_ORIGINS=https://<your-app>.onrender.com` in the Render dashboard and redeploy |
