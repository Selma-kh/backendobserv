# ⚡ Backend Observability - NestJS

---

## 📦 Tech Stack

- **Backend Framework**: NestJS
- **Language**: TypeScript
- **Database**: PostgreSQL
- **ORM**: TypeORM / Prisma (to be configured)
- **Time-Series DB**: InfluxDB / VictoriaDB (to be configured)
- **Auth**: JWT (to be configured)
- **Logging**: NestJS Logger with custom configuration
- **Docker**: Containerized PostgreSQL and other services

## 🛠️ Prerequisites

- Node.js 20+
- npm or yarn
- Docker
- Docker compose

---

## 🚀 How to run the application locally

### 1. Clone the repo:

```bash
git clone <repository-url>
cd backendobserv
```

### 2. Install dependencies:

```bash
npm install
```

### 3. Set up environment variables:

Create a `.env` file in the root directory:

```env
PORT=3000
ENVIRONMENT=development
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
POSTGRES_USER=amperon
POSTGRES_PASSWORD=amperon
POSTGRES_DB=mydatabase
JWT_SECRET_KEY=your-secret-key
ACCESS_TOKEN_EXPIRE_MINUTES=90
JWT_ALGORITHM=HS256
OTEL_SERVICE_NAME=backend-api
OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4318
```

### 4. Build and run docker containers

Launch the compose file:

```bash
docker compose -f 'docker-compose.yml' up -d --build
```

### 5. Run the application:

Development mode:
```bash
npm run start:dev
```

Production mode:
```bash
npm run build
npm run start:prod
```

---

## 📁 Project Structure

```
src/
├── common/              # Shared utilities, filters, interceptors, guards
│   ├── filters/        # Exception filters
│   ├── interceptors/    # Request/Response interceptors
│   ├── guards/         # Authentication/Authorization guards
│   ├── decorators/     # Custom decorators
│   └── utils/          # Utility functions
├── config/             # Configuration files
│   ├── config.module.ts
│   └── configuration.ts
├── infrastructure/     # External services and database connections
│   ├── database/       # Database configuration and modules
│   └── external/       # External service integrations
├── modules/            # Feature modules (users, auth, etc.)
├── app.module.ts       # Root module
├── app.controller.ts   # Root controller
├── app.service.ts      # Root service
└── main.ts             # Application entry point
```

---

## 🧭 Request Flow Overview

```
[Client Request]
        ↓
[NestJS Controller]
        ↓
[Service: core logic]
        ↓
[Repository: DB queries]
        ↓
[Database]
```

---

## 📝 Available Scripts

- `npm run build` - Build the application
- `npm run start` - Start the application
- `npm run start:dev` - Start in development mode with watch
- `npm run start:prod` - Start in production mode
- `npm run lint` - Run ESLint
- `npm run format` - Format code with Prettier
- `npm run test` - Run unit tests
- `npm run test:e2e` - Run end-to-end tests

---

## 🐳 Docker Daemon Setup Guide

When working on a server, launching Docker containers might cause name conflicts with your team's running services. To avoid this, consider creating your own custom Docker daemon before doing anything else.

### Check Current Docker Context

First, check if you're already in your custom Docker daemon:

```bash
docker context ls
```

You should see `context-<your username>` if your custom context is already set up.

If you don't have your custom docker daemon, then follow these commands (assuming you're in **backendobserv/**):

### 1. Launch the bash script to create your custom docker daemon
```bash
bash scripts/create-docker-daemon-for-user.sh
```

### 2. Check your active docker daemon now
```bash
docker context ls
```
The active context should show an asterisk (*) next to `context-username`.

### 3. Delete your custom daemon (be careful)
```bash
bash scripts/delete-docker-daemon-of-user.sh
```

---

## 🚨 Important to work with docker compose on shared VPS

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

---

## 🔧 Environment Variables

| Variable | Category | Purpose | Example Value |
|----------|----------|---------|---------------|
| `PORT` | App Configuration | Port the backend service listens on | `3000` |
| `ENVIRONMENT` | App Configuration | Application environment mode | `development` |
| `POSTGRES_HOST` | Database | PostgreSQL server hostname | `localhost` |
| `POSTGRES_PORT` | Database | PostgreSQL server port | `5432` |
| `POSTGRES_USER` | Database | PostgreSQL username | `amperon` |
| `POSTGRES_PASSWORD` | Database | PostgreSQL password | `amperon` |
| `POSTGRES_DB` | Database | PostgreSQL database name | `mydatabase` |
| `JWT_SECRET_KEY` | Security | Secret key for signing JWTs | Generate with `openssl rand -hex 32` |
| `JWT_ALGORITHM` | Security | Algorithm for JWT signing | `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Security | Access token expiry in minutes | `90` |
| `OTEL_SERVICE_NAME` | Observability | Service name for OpenTelemetry | `backend-api` |
| `OTEL_EXPORTER_OTLP_ENDPOINT` | Observability | OTLP exporter endpoint | `http://localhost:4318` |

---

## 📊 Observability

The project is configured to work with:
- **Grafana Loki** - Log aggregation
- **Grafana Tempo** - Distributed tracing
- **Prometheus** - Metrics collection
- **OpenTelemetry Collector** - Telemetry data collection

All observability services are configured in `docker-compose.yml` and their configurations are in `services_config/`.

---

## 🧪 Testing

### Run Tests

```bash
# Unit tests
npm run test

# E2E tests
npm run test:e2e

# Test coverage
npm run test:cov
```

---

## 📚 Next Steps

1. Configure database connection (TypeORM or Prisma)
2. Set up authentication module
3. Implement user module
4. Configure OpenTelemetry instrumentation
5. Add logging configuration
6. Set up migrations
