# ⚡ Amperon Technologies backend-api

---

## 📦 Tech Stack

- **Backend Framework**: FastAPI
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy (async)
- **Migrations**: Alembic
- **Time-Series DB**: InfluxDB / VictoriaDB
- **Auth**: JWT (with `pyjwt`, `passlib`)
- **Logging**: Python’s logging module with custom log files
- **Docker**: Containerized PostgreSQL and other services

## 🛠️ Prerequisites

- Python 3.11+
- Docker
- Docker compose
---

## 🚀 How to run the application locally

### 1. Clone the repo:

```bash
git clone https://github.com/Amperon-Technologies/backend-api.git
cd backend-api
```

### 2. Set up environment variables:

```bash
mv .env.example .env
```
Edit `.env` and fill in your configuration values.
**set your own data and set your ports interval to avoid docker port conflict**
postgres user, password, database


### 3. Build and run docker containers
Launch the compose file :

```bash
docker compose -f 'docker-compose.yml' up -d --build
```

---


# Docker Daemon Setup Guide

When working on a server, launching Docker containers might cause name conflicts with your team's running services. To avoid this, consider creating your own custom Docker daemon before doing anything else.

## Check Current Docker Context

First, check if you're already in your custom Docker daemon:

```bash
docker context ls
```

You should see `context-<your username>` if your custom context is already set up.

if you don't have your custom docker daemon, then follow these commands (assuming you're in **backend-api/**):


### 1. launch the bash script to create your custom docker daemon
```bash
bash scripts/create-docker-daemon-for-user.sh
```

### 2. check your active docker daemon now
```bash
docker context ls
```
The active context should show an asterisk (*) next to `context-username`.

### 3. delete your custom daemon (be careful)
```bash
bash scripts/delete-docker-daemon-of-user.sh
```

## Additional Notes

- Replace `username` with your actual username throughout the commands
- Always verify your context before running Docker commands to avoid conflicts

---

## 🚨 Important to work with docker compose on sahred vps

### Why Port Intervals?

On our shared VPS, each developer runs a **dedicated Docker daemon** for isolation. However, since all Docker containers expose ports on the **same host network**, there's a risk of **port conflicts** when different developers try to bind to the same host ports.

To solve this, we assign each developer a **dedicated range of 100 ports** from the user-port range (1024–49151). Each developer must **only bind their container ports within their assigned range**. This ensures that multiple Docker daemons can run concurrently without host-level conflicts.

### Assigned Port Intervals

| Developer | Port Range  | Total Ports |
|-----------|-------------|-------------|
| maissen   | 1024–1124   | 100         |
| selma     | 1125–1225   | 100         |
| ghada     | 1226–1326   | 100         |
| maher     | 1327–1427   | 100         |


### Best Practices

1. **Document your port usage** - Keep track of which ports you're using for which services
2. **Use sequential ports** - Start from the beginning of your range and increment
3. **Avoid hardcoding ports** - Use environment variables when possible
4. **Check for conflicts** - Before binding to a port, verify it's not already in use within your range

### Troubleshooting port Already in Use
If you encounter "port already in use" errors:

1. Check if the port is within your assigned range
2. Use `netstat -tulpn | grep :PORT` to see what's using the port
3. Kill the process or choose a different port within your range


---
### Extra helpful commands to work with Alembic
**these commands are not necessary to run the app, they're just helpful, use them when you need to.**

```bash
project/
|
├── alembic/
│   ├── versions/
│   │   └── 20250420_create_users_table.py
│   └── env.py         # Main config (load metadata, engine, run migrations)
|
└── alembic.ini        # Connection settings

```

#### 1. Check Alembic migrations' histories

```bash
alembic history
```


#### 2. Upgrade Alembic to a specific revision:
Upgrade to a specific revision:

```bash
alembic upgrade <revision_id>
```

#### 3. Downgrade Migrations
Revert the last migration:

```bash
alembic downgrade -1
```

Downgrade to a specific revision:

```bash
alembic downgrade <revision_id>
```

#### 4. Create New Migrations (when needed)
Run this when you modify the database schema or the tables:
```bash
alembic revision --autogenerate -m "Your changes"
```
the message must be clear to describe the new modifications you did

###  5-Upgrade Alembic migration to the Latest Version
Run this to apply existing migrations to your database:

```bash
alembic upgrade head
```


### 6-Inspect Current DB Version
Run this to apply existing migrations to your database:
```bash
alembic current
```

---
# Project structure guide


## 🧭 Request Flow Overview
```
[Client Request]
        ↓
[FastAPI Route]
        ↓
[Controller: validates schema]
        ↓
[Service: core logic, no schema]
        ↓
[CRUD: DB queries]
        ↓
[Database]

```

## Routes

To create a new route:

**Location:** `src/routes/v1/<route-name>/<route-name>_route_get.py`

**Example:**
- `src/routes/v1/users/users_route_get.py`

## Controllers

To handle request logic between routes and services:

**Location:** `src/controllers/<controller-name>_controller.py`

**Example:**
- `src/controllers/user_controller.py`
- `src/controllers/token_controller.py`


## Services

To create a new service:

**Location:** `src/services/<service-name>_service.py`

**Example:**
- `src/services/user_service.py`


## Schemas

To create a new schema:

**Location:** `src/schemas/<schema-name>_schema.py`

**Example:**
- `src/schemas/user_schema.py`


## Models (Database Tables)

To create a new model:

**Location:** `src/models/<model-name>_model.py`

**Example:**
- `src/models/user_model.py`


## File Naming Convention

- Use snake_case for file names
- Include the component type as a suffix (e.g., `_route.py`, `_model.py`, `_schema.py`, `_service.py`)

## Directory Structure Overview

```
src/
├── controllers/
│   ├── user_controller.py
│   └── token_controller.py
│
├── routes/
│   └── v1/
│       └── users_route.py
│
├── models/
│   └── user_model.py
│
├── schemas/
│   └── user_schema.py
│
└── services/
    └── user_service.py

```

## 📘 Using the Custom Logger

This project uses a custom logging setup that sends logs to Grafana Loki and **(optional)** also prints them in JSON format to the console.

### 📁 File: `helpers/logging.py`
Contains:

- **LokiHandler**: Sends logs to a Grafana Loki instance.
- **JsonFormatter**: Formats logs in structured JSON.
- **get_logger**: Returns a preconfigured logger instance.

### 🔧 How to Use in `logger.py`

You can easily import and use the logger in any other python file like this:

```python
# helpers/logger.py
from helpers.logging import get_logger

# Create or get the logger instance
logger = get_logger("my-helper")
```

## Example Usage

```python
logger.debug("Detailed debug info")
logger.info("General info message")
logger.warning("Something unexpected happened")
logger.error("An error occurred")
logger.critical("Fatal error, shutting down")
```

### ✅ Output Example

```json
{
  "level": "INFO",
  "message": "This is an info message from helpers",
  "time": "2025-06-17T10:00:00",
  "name": "my-helper"
}
```

This message will:

- Be sent to Grafana Loki (via `LOKI_URL` defined in `.env`)
- Be printed in the terminal in JSON format

### 🔁 Notes
- 🚨 **Important:** When running the FastAPI app with `uvicorn`, make sure to prefix all custom module imports with ``.

For example, instead of:
```bash
from helpers.logging import get_logger
```
You should use:

```bash
from helpers.logging import get_logger
```
This is necessary because uvicorn executes the app from the project root, and Python resolves imports relative to that root directory.

- You can change labels like `app` or `env` in `LokiHandler(labels={...})` in `app/logging.py` to suit your environment.
- Make sure Loki is running and reachable at the defined `LOKI_URL`.
## Logger Levels and Their Use Cases

| Logging Level | Numeric Value | Use Case / Description                                                                                   |
|---------------|---------------|---------------------------------------------------------------------------------------------------------|
| **CRITICAL**  | 50            | Very serious errors causing program abort. Use for fatal conditions, system crashes, or unrecoverable errors. |
| **ERROR**     | 40            | Errors preventing normal execution but allowing program continuation. Example: exceptions, failed operations. |
| **WARNING**   | 30            | Potential issues or unexpected events that don’t stop execution but may need attention.                   |
| **INFO**      | 20            | General operational messages, milestones, or status updates during normal execution.                      |
| **DEBUG**     | 10            | Detailed diagnostic information for developers, useful during development and debugging.                  |
| **NOTSET**    | 0             | No specific level set; usually inherited or treated as the lowest level.                                 |


## Logging Strategy for Your FastAPI Layers

| Layer                  | Should You Log?         | What to Log / Why |
|------------------------|-------------------------|------------------|
| **FastAPI Route**      | Yes (Light)             | Log incoming requests (method, path), request metadata, and high-level request results (e.g., `200 OK`, `404 Not Found`). Helps trace external interactions. |
| **Controller**         | Yes (Important)         | Log schema validation success/failure, input details (careful with sensitive data), and validation errors. Useful for debugging bad inputs early. |
| **Service**           | Yes (Core logic)        | Log business logic decisions, important state changes, warnings, or errors. Avoid logging too much detail, focus on meaningful events. |
| **CRUD (DB queries)**  | Optional / Selective    | Log key database operations (e.g., queries that fail or important updates). Avoid logging every query to reduce noise. Consider using SQLAlchemy’s built-in logging if enabled. |
| **Database**           | No (external system)    | Usually do not log here. The DB engine or middleware can have its own logging. |
---

## 📝 Logging and Error Message Convention

**Format:**
`function_name: error message`

**Example:**
```plaintext
create_user: failed to insert user into database
get_data: invalid response from external API
```



## Environment Variables

The following table explains the purpose of each environment variable used in the application:

| Variable | Category | Purpose | Example Value | Notes / Possible Values |
|----------|----------|---------|---------------|-------------------------|
| `PROJECT_NAME` | App Configuration | Name of the project | `Backend-api` | |
| `PROJECT_DESCRIPTION` | App Configuration | Brief description of the project | `some description` | |
| `PROJECT_VERSION` | App Configuration | Version of the backend application | `1.0.0` | |
| `ENVIRONMENT` | App Configuration | Application environment mode | `PROD` | Possible values: `development`, `staging`, `production` |
| `DEBUG` | App Configuration | Enables/disables debug mode | `true` | |
| `HOST` | App Configuration | Host address for the application | `0.0.0.0` | |
| `PORT` | App Configuration | Port the backend service listens on | `8000` | |
| `LOG_LEVEL` | Logging | Application logging level | `info` | `debug`, `info`, `warning`, `error`, `critical` |
| `SEND_LOGS_TO_LOKI` | Logging | Toggle to enable or disable Loki logging | `false` | |
| `LOKI_URL` | Logging | URL endpoint for pushing logs to Loki | `http://localhost:3100/loki/api/v1/push` | |
| `LOKI_VERSION` | Logging | Version tag for the Loki container/image | `latest` | |
| `LOKI_PORT` | Logging | Port on which Loki service runs | `3100` | |
| `POSTGRES_USER` | Database | PostgreSQL database username | `amperon` | |
| `POSTGRES_PASSWORD` | Database | PostgreSQL database password | `amperon` | |
| `POSTGRES_HOST` | Database | PostgreSQL server hostname or IP address | `localhost` | |
| `POSTGRES_PORT` | Database | PostgreSQL server port number | `5432` | |
| `POSTGRES_DB` | Database | PostgreSQL database name | `mydatabase` | |
| `POSTGRES_DB_DIALECT` | Database | SQLAlchemy dialect for PostgreSQL | `postgresql+psycopg2` | |
| `PGADMIN_DEFAULT_EMAIL` | pgAdmin | Default email to log into pgAdmin | `user@amperon.tech` | |
| `PGADMIN_DEFAULT_PASSWORD` | pgAdmin | Default password for pgAdmin | `admin` | |
| `PGADMIN_PORT` | pgAdmin | Port where pgAdmin is accessible | `5050` | |
| `INFLUXDB_URL` | Time Series DB | Base URL for InfluxDB | `http://localhost:8086` | |
| `INFLUXDB_TOKEN` | Time Series DB | Token for authenticating with InfluxDB | `my-influx-token` | |
| `INFLUXDB_ORG` | Time Series DB | Organization name for InfluxDB | `my-org` | |
| `INFLUXDB_BUCKET` | Time Series DB | Bucket name for storing InfluxDB data | `my-bucket` | |
| `OTEL_SERVICE_NAME` | Observability | Service name used for OpenTelemetry tracing | `backend-api` | Used by Tempo, etc. |
| `OTEL_PORT` | Observability | OpenTelemetry receiver port | `4319` | |
| `OTEL_EXPORTER_OTLP_ENDPOINT` | Observability | Endpoint to which traces will be sent | `http://otel-collector:4318` | |
| `OTEL_EXPORTER_OTLP_PROTOCOL` | Observability | Protocol used for OTLP export | `http/protobuf` | |
| `OTEL_TRACES_SAMPLER` | Observability | Sampling strategy for traces | `always_on` | |
| `OTEL_TRACES_SAMPLER_ARG` | Observability | Argument for sampling strategy | `1.0` | |
| `PROMETHEUS_VERSION` | Monitoring | Prometheus image version | `latest` | |
| `PROMETHEUS_PORT` | Monitoring | Port where Prometheus is accessible | `9090` | |
| `GRAFANA_VERSION` | Monitoring | Grafana image version | `latest` | |
| `GRAFANA_PORT` | Monitoring | Grafana UI port | `3000` | |
| `GRAFANA_ADMIN_USER` | Monitoring | Admin username for Grafana | `admin` | |
| `GRAFANA_ADMIN_PASSWORD` | Monitoring | Admin password for Grafana | `admin` | |
| `GRAFANA_ROOT_URL` | Monitoring | Root URL of the Grafana instance | `http://localhost:3000` | |
| `JWT_SECRET_KEY` | Security | Secret key for signing JWTs | `48f19bdd...` | Generate with `openssl rand -hex 32` |
| `JWT_ALGORITHM` | Security | Algorithm for JWT signing | `HS256` | |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Security | Access token expiry in minutes | `90` | |
| `CORS_ORIGINS` | CORS | Comma-separated list of allowed origins | `http://localhost,http://127.0.0.1` | |
| `CORS_ALLOW_CREDENTIALS` | CORS | Whether credentials are allowed in CORS requests | `true` | |
| `CORS_ALLOW_METHODS` | CORS | Allowed HTTP methods in CORS requests | `*` | |
| `CORS_ALLOW_HEADERS` | CORS | Allowed HTTP headers in CORS requests | `*` | |

---

## 🚀 Amperon API testing – Postman Collection


This repository contains the official **Postman collection** for testing the `backend-api` project built with FastAPI.


### 📂 Repository Contents

- `backend-api.postman_collection.json`: Exported Postman collection with all available API endpoints.
- (Optional) `backend-api.postman_environment.json`: Postman environment with pre-filled variables like base URL and tokens (if exported).

---

## Related

Related links you can visit:

- [Post man collection repo](https://github.com/Amperon-Technologies/postman-collections)

---

### 📝 Logging System

This project includes a custom, color-coded logging system powered by Python's logging module, enhanced with:


#### 🧠 Available Logging Functions

Use the following methods to log your messages at different levels:

```python
logger.debug("Useful for debugging details")
logger.info("General information")
logger.success("Successful operation!")
logger.warning("Something might be wrong")
logger.error("Something went wrong")
```

### Traces

#### Qu'est-ce que Grafana Tempo ?

Grafana Tempo est un backend de traçage distribué qui vous aide à comprendre comment les requêtes circulent à travers votre architecture de microservices.

- **Tracer les requêtes** : Suivre le parcours d'une requête à travers tous vos services

#### Configuration de Tempo

Dans notre configuration (`tempo-config.yaml`) :
- **Port 3200** : Grafana lit les traces stockées sur ce port
- **Port 4318** : L'application envoie les traces OpenTelemetry sur ce port

#### OpenTelemetry Collector

Le **collector OpenTelemetry** (`otel-collector-config.yaml`) agit comme un intermédiaire entre votre application et les systèmes de monitoring. Il centralise la collecte, le traitement et l'exportation des données de télémétrie.

**Fonctionnement de la connexion :**
1. **Collecte** : L'application envoie les traces, métriques et logs au collector sur le port 4318
2. **Traitement** : Le collector filtre, transforme et enrichit les données selon la configuration
3. **Exportation** : Les données sont ensuite envoyées vers les destinations finales (Tempo, Loki, etc.)


#### Visualisation des traces

1. **Accéder à Grafana** :
   ```bash
   http://localhost:3000
   ```

2. **Configurer la source de données** :
   - Allez dans **Configuration** -> **Connections** -> **Data Sources**
   - Cliquez sur **Add data source**
   - Recherchez **Tempo**
   - Configurez l'URL : `http://tempo:3200`
   - Cliquez sur **Save & Test**

3. **Visualiser les traces** :
   - Allez dans **Drilldown**
   - Sélectionnez **Tempo** comme source de données
   - Effectuez une requête sur votre API
   - Cliquez sur **Traces** pour voir les traces générées en faisant un refresh

#### Intégration avec l'application

[FastAPI App] → [OTLP HTTP:4318] → [Collector] → [OTLP HTTP:4318] → [Tempo]
                                                                    ↓
[Grafana] ← [HTTP:3200] ← [Tempo API]

#### Envoi manuel des traces

L'application peut aussi envoyer les traces manuellement pour des cas d'usage spécifiques :


**Cas d'usage pour l'envoi manuel :**
- **Opérations critiques** : Tracer des fonctions importantes manuellement
- **Métriques custom** : Ajouter des attributs spécifiques à votre domaine
- **Performance monitoring** : Mesurer des sections de code critiques


#### ℹ️ Pensez à adapter la variable d'environnement OTEL_TRACES_SAMPLER_ARG (ex : 1.0 en dev, 0.05 en prod) pour contrôler le taux d'échantillonnage des traces selon l'environnement.

### 📊 Métriques et Monitoring

#### Architecture des Métriques

L'application utilise **OpenTelemetry** pour collecter et exporter les métriques vers **Prometheus** via un **collecteur OTLP**.

**Flux des données :**
```
[Application FastAPI] → [OTLP Collector] → [Prometheus] → [Grafana]
```

#### Configuration du Collecteur OTLP

Le collecteur OpenTelemetry (`otel-collector`) est configuré dans `otel-collector-config.yaml` :

- **Port 4318** : Réception des métriques OTLP HTTP
- **Port 9464** : Exposition des métriques pour Prometheus
- **Pipeline** : OTLP → Prometheus

#### Communication avec Prometheus

1. **Collecte automatique** : L'application envoie les métriques via OTLP HTTP sur `http://otel-collector:4318/v1/metrics`
2. **Exposition** : Le collecteur expose les métriques sur `http://otel-collector:9464/metrics`
3. **Scraping** : Prometheus récupère les métriques depuis le collecteur

#### Métriques disponibles

- **`http_requests_total`** : Compteur total des requêtes HTTP
- **Métriques FastAPI automatiques** : Temps de réponse, codes de statut, etc.

#### Visualisation dans Grafana

1. **Accéder à Grafana** : `http://localhost:3000`
2. **Configurer Prometheus** :
   - Data Sources -> Go to Connections -> Add data source → Prometheus
   - URL : `http://prometheus:9090`
3. **Créer des dashboards** pour visualiser les métriques

#### Variables d'environnement pour les métriques

| Variable | Description | Défaut |
|----------|-------------|---------|
| `OTEL_SERVICE_NAME` | Nom du service pour les métriques | `backend-api` |
| `OTEL_EXPORTER_OTLP_ENDPOINT` | Endpoint du collecteur OTLP | `http://localhost:4318` |

## Testing
### 📦 1. Install Dependencies

Before running any tests, make sure all project dependencies are installed. From the root of the project:

```bash
pip install -r requirements.txt
```
---

### 🚀 2. Run the Tests

move to projet root folder:

```bash
cd backend-api
```
To run **all tests**, execute this command from the project root:
```bash
pytest tests/
```

To run a **specific test file**:

```bash
pytest tests/users/test_create_user.py
```

---

### ✅ 3. What You Should See

After running the tests, your terminal should show something like this:

```bash
============================= test session starts ==============================
collected 6 items

tests/users/test_create_user.py ....                                    [ 16%]
tests/users/test_get_user_by_email.py ....                             [ 32%]
tests/users/test_get_user_by_id.py ....                                [ 48%]
tests/users/test_list_users.py ....                                    [ 64%]
tests/users/test_update_user.py ....                                   [ 80%]
tests/users/test_delete_user.py ....                                   [100%]

============================== 6 passed in 2.12s ===============================
```

If any test fails, you'll see a detailed traceback of the failed test.

---

### 🧩 4. Adding a New Test

To add a new test:

1. Create a new file inside `tests/users/` (or another subdirectory).

2. Name the file using this format:

```bash
test_<what_it_tests>.py
```

✅ **Examples:**
* `test_create_user.py`
* `test_update_user.py`
* `test_delete_user.py`

3. Define your test function(s) using the standard format:

```python
def test_something(client):
    response = client.get("/some-endpoint")
    assert response.status_code == 200
```

**All test files must:**
* Start with `test_`
* Contain functions starting with `test_`

Pytest will automatically discover and run them.

---

# 🚀 CI Pipeline

This project includes a GitHub Actions CI/CD pipeline defined in `.github/workflows/pipeline.yml`.

### What It Does

* ✅ Automatically runs on each push and pull request
* 🐋 Builds and runs the project using Docker Compose
* 🔍 Checks code quality and formatting (optional: flake8/black if configured)
* 🧪 Runs tests to validate the backend (via Pytest)