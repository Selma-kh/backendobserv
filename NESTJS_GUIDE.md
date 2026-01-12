# 📚 Guide NestJS pour Débutants

## 🎯 Qu'est-ce que NestJS ?

**NestJS** est un framework Node.js pour construire des applications backend (API REST) en utilisant **TypeScript**. Il s'inspire d'Angular et utilise des concepts similaires.

### Pourquoi NestJS ?
- ✅ **Architecture modulaire** : Code organisé et maintenable
- ✅ **TypeScript** : Typage fort pour éviter les erreurs
- ✅ **Dependency Injection** : Gestion automatique des dépendances
- ✅ **Décorateurs** : Syntaxe élégante avec `@Controller`, `@Module`, etc.
- ✅ **Prêt pour la production** : Scalable et performant

---

## 🏗️ Architecture de Base : Les 3 Piliers

### 1. **Modules** (`@Module`)
Un **Module** est comme un conteneur qui regroupe des fonctionnalités liées.

```typescript
@Module({
  imports: [],        // Autres modules à importer
  controllers: [],   // Les contrôleurs (routes HTTP)
  providers: [],     // Les services (logique métier)
})
export class AppModule {}
```

**Analogie** : Comme une boîte qui contient tout ce dont vous avez besoin pour une fonctionnalité.

---

### 2. **Controllers** (`@Controller`)
Les **Controllers** gèrent les **requêtes HTTP** (GET, POST, PUT, DELETE).

```typescript
@Controller()  // Définit que c'est un contrôleur
export class AppController {
  constructor(private readonly appService: AppService) {}

  @Get()  // Route GET /
  getHello(): string {
    return this.appService.getHello();
  }
}
```

**Rôle** : 
- Reçoit les requêtes HTTP
- Appelle les services pour la logique
- Retourne les réponses

**Analogie** : Comme un réceptionniste qui reçoit les demandes et les transmet au bon service.

---

### 3. **Services** (`@Injectable`)
Les **Services** contiennent la **logique métier** (calculs, appels DB, etc.).

```typescript
@Injectable()  // Permet l'injection de dépendances
export class AppService {
  getHello(): string {
    return 'Hello World!';
  }
}
```

**Rôle** :
- Contient la logique métier
- Peut appeler la base de données
- Peut appeler d'autres services

**Analogie** : Comme un employé qui fait le vrai travail.

---

## 🔄 Comment ça fonctionne ensemble ?

### Flux d'une Requête HTTP

```
1. Client fait une requête → GET http://localhost:3000/
                          ↓
2. NestJS route vers → AppController.getHello()
                          ↓
3. Controller appelle → AppService.getHello()
                          ↓
4. Service retourne → "Hello World!"
                          ↓
5. Controller retourne → Réponse HTTP 200 avec "Hello World!"
```

### Exemple Concret

```typescript
// 1. SERVICE (logique métier)
@Injectable()
export class AppService {
  getHello(): string {
    return 'Hello World!';
  }
  
  calculateSum(a: number, b: number): number {
    return a + b;
  }
}

// 2. CONTROLLER (routes HTTP)
@Controller()
export class AppController {
  constructor(private readonly appService: AppService) {}

  @Get()  // GET /
  getHello(): string {
    return this.appService.getHello();
  }
  
  @Get('sum/:a/:b')  // GET /sum/5/3
  getSum(@Param('a') a: string, @Param('b') b: string): number {
    return this.appService.calculateSum(Number(a), Number(b));
  }
}

// 3. MODULE (assemble tout)
@Module({
  controllers: [AppController],  // Enregistre le contrôleur
  providers: [AppService],       // Enregistre le service
})
export class AppModule {}
```

---

## 🎨 Décorateurs NestJS (Les `@`)

Les **décorateurs** sont des annotations qui modifient le comportement des classes.

| Décorateur | Usage | Exemple |
|------------|-------|---------|
| `@Module()` | Définit un module | `@Module({ controllers: [...] })` |
| `@Controller()` | Définit un contrôleur | `@Controller('users')` → routes `/users` |
| `@Injectable()` | Permet l'injection | `@Injectable()` sur un service |
| `@Get()` | Route GET | `@Get('profile')` → GET `/profile` |
| `@Post()` | Route POST | `@Post('create')` → POST `/create` |
| `@Put()` | Route PUT | `@Put(':id')` → PUT `/users/123` |
| `@Delete()` | Route DELETE | `@Delete(':id')` → DELETE `/users/123` |
| `@Param()` | Paramètre URL | `@Param('id')` → `/users/:id` |
| `@Body()` | Corps de requête | `@Body() createUserDto` |
| `@Query()` | Query params | `@Query('page')` → `?page=1` |

---

## 💉 Dependency Injection (Injection de Dépendances)

NestJS gère automatiquement les dépendances. Vous n'avez qu'à les déclarer dans le constructeur.

### Exemple

```typescript
// Service A
@Injectable()
export class UserService {
  findAll() {
    return ['user1', 'user2'];
  }
}

// Service B qui utilise Service A
@Injectable()
export class AppService {
  constructor(private readonly userService: UserService) {}
  // ↑ NestJS injecte automatiquement UserService
  
  getUsers() {
    return this.userService.findAll();
  }
}

// Module : déclare les dépendances
@Module({
  providers: [AppService, UserService],  // Les deux doivent être déclarés
})
export class AppModule {}
```

**Important** : 
- Les services doivent être dans `providers` du module
- Utilisez `private readonly` dans le constructeur
- NestJS crée automatiquement les instances

---

## 📁 Structure du Projet Actuel

```
src/
├── main.ts                    # Point d'entrée (démarre l'app)
├── app.module.ts             # Module racine
├── app.controller.ts         # Contrôleur racine
├── app.service.ts            # Service racine
│
├── common/                   # Code partagé
│   ├── filters/             # Gestion des erreurs HTTP
│   ├── interceptors/        # Intercepte les requêtes/réponses
│   ├── guards/              # Authentification/autorisation
│   └── decorators/          # Décorateurs personnalisés
│
├── config/                   # Configuration
│   ├── config.module.ts
│   └── configuration.ts     # Variables d'environnement
│
├── infrastructure/         # Connexions externes
│   ├── database/           # Base de données
│   └── external/           # Services externes
│
└── modules/                 # Modules métier (à créer)
    └── (users, auth, etc.)
```

---

## 🚀 Exemple Complet : Module Users

Voici comment créer un module complet pour gérer les utilisateurs :

### 1. Créer le Service

```typescript
// src/modules/users/users.service.ts
import { Injectable } from '@nestjs/common';

@Injectable()
export class UsersService {
  private users = [
    { id: 1, name: 'Alice', email: 'alice@example.com' },
    { id: 2, name: 'Bob', email: 'bob@example.com' },
  ];

  findAll() {
    return this.users;
  }

  findOne(id: number) {
    return this.users.find(user => user.id === id);
  }

  create(name: string, email: string) {
    const newUser = {
      id: this.users.length + 1,
      name,
      email,
    };
    this.users.push(newUser);
    return newUser;
  }
}
```

### 2. Créer le Controller

```typescript
// src/modules/users/users.controller.ts
import { Controller, Get, Post, Body, Param } from '@nestjs/common';
import { UsersService } from './users.service';

@Controller('users')  // Toutes les routes commencent par /users
export class UsersController {
  constructor(private readonly usersService: UsersService) {}

  @Get()  // GET /users
  findAll() {
    return this.usersService.findAll();
  }

  @Get(':id')  // GET /users/1
  findOne(@Param('id') id: string) {
    return this.usersService.findOne(Number(id));
  }

  @Post()  // POST /users
  create(@Body() createUserDto: { name: string; email: string }) {
    return this.usersService.create(createUserDto.name, createUserDto.email);
  }
}
```

### 3. Créer le Module

```typescript
// src/modules/users/users.module.ts
import { Module } from '@nestjs/common';
import { UsersController } from './users.controller';
import { UsersService } from './users.service';

@Module({
  controllers: [UsersController],
  providers: [UsersService],
  exports: [UsersService],  // Permet d'utiliser UsersService dans d'autres modules
})
export class UsersModule {}
```

### 4. Importer dans AppModule

```typescript
// src/app.module.ts
import { Module } from '@nestjs/common';
import { AppController } from './app.controller';
import { AppService } from './app.service';
import { UsersModule } from './modules/users/users.module';  // ← Ajouter

@Module({
  imports: [UsersModule],  // ← Ajouter ici
  controllers: [AppController],
  providers: [AppService],
})
export class AppModule {}
```

### Résultat

Maintenant vous avez ces routes :
- `GET /users` → Liste tous les utilisateurs
- `GET /users/1` → Trouve l'utilisateur avec id=1
- `POST /users` → Crée un nouvel utilisateur

---

## 🔑 Concepts Avancés (À Connaître Plus Tard)

### 1. **DTOs (Data Transfer Objects)**
Objets pour valider les données entrantes.

```typescript
// users/dto/create-user.dto.ts
export class CreateUserDto {
  name: string;
  email: string;
}

// Dans le controller
@Post()
create(@Body() createUserDto: CreateUserDto) {
  // createUserDto est automatiquement validé
}
```

### 2. **Guards**
Protection des routes (authentification).

```typescript
@UseGuards(AuthGuard)
@Get('profile')
getProfile() {
  // Cette route nécessite une authentification
}
```

### 3. **Interceptors**
Modifient les requêtes/réponses avant/après.

```typescript
@UseInterceptors(LoggingInterceptor)
@Get()
getData() {
  // Les requêtes sont loggées automatiquement
}
```

### 4. **Pipes**
Transforment et valident les données.

```typescript
@Get(':id')
findOne(@Param('id', ParseIntPipe) id: number) {
  // 'id' est automatiquement converti en nombre
}
```

---

## 📝 Résumé : Les Bases Essentielles

1. **Module** = Conteneur qui regroupe controllers et services
2. **Controller** = Gère les routes HTTP (GET, POST, etc.)
3. **Service** = Contient la logique métier
4. **Dependency Injection** = NestJS injecte automatiquement les dépendances
5. **Décorateurs** = Annotations qui modifient le comportement (`@Controller`, `@Get`, etc.)

---

## 🎓 Prochaines Étapes

1. ✅ Comprendre la structure de base
2. 📚 Créer votre premier module (Users)
3. 🔌 Connecter une base de données (TypeORM/Prisma)
4. 🔐 Ajouter l'authentification (JWT)
5. 🧪 Écrire des tests

---

## 💡 Conseils

- **Un module = Une fonctionnalité** (Users, Auth, Products, etc.)
- **Séparer les responsabilités** : Controller pour HTTP, Service pour logique
- **Utiliser TypeScript** : Profitez du typage fort
- **Lire la doc officielle** : https://docs.nestjs.com

---

**Bon courage avec NestJS ! 🚀**

