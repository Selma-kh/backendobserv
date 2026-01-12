# 🛠️ Guide de Développement

## 🎯 Configuration pour l'Environnement de Développement

Ce projet est configuré pour le **développement** avec :
- ✅ **Hot-reload** : Les changements sont automatiquement rechargés
- ✅ **Volumes Docker** : Le code est monté depuis votre machine
- ✅ **Dépendances de développement** : Tous les outils de dev sont disponibles
- ✅ **Mode watch** : NestJS surveille les fichiers et redémarre automatiquement

---

## 🚀 Démarrage en Mode Développement

### Option 1 : Avec Docker Compose (Recommandé)

```bash
# Démarrer tous les services (backend + postgres + loki + tempo + etc.)
docker compose up --build

# Ou en arrière-plan
docker compose up -d --build
```

Le backend sera accessible sur : `http://localhost:3000`

**Avantages** :
- ✅ Hot-reload activé automatiquement
- ✅ Tous les services (DB, Loki, Tempo) démarrent ensemble
- ✅ Les changements de code sont immédiatement visibles

---

### Option 2 : En Local (Sans Docker)

```bash
# Installer les dépendances
npm install

# Démarrer en mode développement
npm run start:dev
```

**Note** : Vous devrez démarrer PostgreSQL et les autres services séparément.

---

## 🔥 Hot-Reload (Rechargement Automatique)

Quand vous modifiez un fichier dans `src/`, NestJS :
1. Détecte le changement
2. Recompile automatiquement
3. Redémarre l'application
4. Vos changements sont immédiatement disponibles

**Exemple** :
```typescript
// Vous modifiez src/app.service.ts
getHello(): string {
  return 'Hello from Dev Mode!';  // ← Changement
}
// → L'app redémarre automatiquement
// → Testez : curl http://localhost:3000
```

---

## 📁 Structure des Dockerfiles

### `Dockerfile.dev` (Développement)
- ✅ Installe toutes les dépendances (dev incluses)
- ✅ Utilise `npm run start:dev` (mode watch)
- ✅ Optimisé pour le développement rapide

### `Dockerfile` (Production)
- ✅ Build optimisé en 2 étapes
- ✅ Installe seulement les dépendances de production
- ✅ Utilise `node dist/main` (code compilé)

---

## 🐳 Commandes Docker Utiles

### Voir les logs en temps réel
```bash
docker compose logs -f backend
```

### Redémarrer seulement le backend
```bash
docker compose restart backend
```

### Rebuild le backend après changement de dépendances
```bash
docker compose up --build backend
```

### Accéder au shell du container
```bash
docker compose exec backend sh
```

### Arrêter tous les services
```bash
docker compose down
```

### Arrêter et supprimer les volumes (⚠️ Supprime les données)
```bash
docker compose down -v
```

---

## 🔧 Variables d'Environnement

Créez un fichier `.env` à la racine :

```env
# Backend
PORT=3000
INTERNAL_BACKEND_PORT=3000
EXTERNAL_BACKEND_PORT=3000
NODE_ENV=development

# Database
POSTGRES_HOST=postgres
POSTGRES_PORT=5432
POSTGRES_USER=amperon
POSTGRES_PASSWORD=amperon
POSTGRES_DB=mydatabase

# JWT
JWT_SECRET_KEY=your-secret-key-change-in-production
ACCESS_TOKEN_EXPIRE_MINUTES=90
JWT_ALGORITHM=HS256

# Observability
OTEL_SERVICE_NAME=backend-api
OTEL_EXPORTER_OTLP_ENDPOINT=http://otel-collector:4318
```

---

## 🐛 Débogage

### Voir les logs du backend
```bash
docker compose logs -f backend
```

### Vérifier que le backend fonctionne
```bash
curl http://localhost:3000
```

### Vérifier les services dépendants
```bash
# PostgreSQL
docker compose exec postgres pg_isready

# Loki
curl http://localhost:3100/ready

# Tempo
curl http://localhost:3200/ready
```

### Redémarrer après un problème
```bash
docker compose restart backend
```

---

## 📝 Workflow de Développement Recommandé

1. **Modifier le code** dans `src/`
2. **Sauvegarder** le fichier
3. **Attendre** le rechargement automatique (quelques secondes)
4. **Tester** avec `curl` ou Postman
5. **Vérifier les logs** si nécessaire : `docker compose logs -f backend`

---

## ⚡ Astuces

### Éviter les conflits node_modules
Le `docker-compose.yml` utilise un volume séparé pour `node_modules` :
```yaml
volumes:
  - .:/app
  - /app/node_modules  # ← Évite les conflits
```

### Mode Debug
Pour activer le mode debug avec breakpoints :
```bash
# Dans docker-compose.yml, changez la commande :
CMD ["npm", "run", "start:debug"]
```

Puis connectez votre debugger sur le port 9229.

---

## 🚨 Problèmes Courants

### Le hot-reload ne fonctionne pas
- Vérifiez que le volume est bien monté : `docker compose exec backend ls -la /app`
- Vérifiez les permissions des fichiers

### Les changements ne sont pas pris en compte
- Redémarrez le container : `docker compose restart backend`
- Vérifiez les logs : `docker compose logs backend`

### Erreur "Cannot find module"
- Rebuild l'image : `docker compose up --build backend`
- Vérifiez que `node_modules` n'est pas monté depuis votre machine

---

## 📚 Ressources

- [Documentation NestJS](https://docs.nestjs.com)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [NestJS CLI](https://docs.nestjs.com/cli/overview)

---

**Bon développement ! 🚀**

