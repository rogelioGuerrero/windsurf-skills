---
name: project-initializer
description: Inicializador automático de proyectos con mejores prácticas y estructura estándar
---

# 🚀 Project Initializer Skill

## 🎯 Objetivo

Crear nuevos proyectos con estructura profesional, configuración completa y mejores prácticas integradas.

## 🏗️ Plantillas Disponibles

### Frontend Templates
```
@project-initializer "crear proyecto React TypeScript"
@project-initializer "crear proyecto Next.js con Tailwind"
@project-initializer "crear proyecto Vue 3 Composition API"
@project-initializer "crear proyecto Angular con Nx"
```

### Backend Templates
```
@project-initializer "crear proyecto FastAPI con SQLAlchemy"
@project-initializer "crear proyecto Django REST Framework"
@project-initializer "crear proyecto Express con TypeScript"
@project-initializer "crear proyecto Spring Boot con JPA"
```

### Full-Stack Templates
```
@project-initializer "crear proyecto full-stack React + FastAPI"
@project-initializer "crear proyecto microservicios con Docker"
@project-initializer "crear proyecto serverless Next.js + Vercel"
```

## 📁 Estructura Generada

### React + TypeScript Template
```
my-project/
├── .github/
│   └── workflows/
│       ├── ci.yml
│       └── deploy.yml
├── .vscode/
│   ├── settings.json
│   ├── extensions.json
│   └── launch.json
├── public/
├── src/
│   ├── components/
│   │   ├── ui/
│   │   ├── forms/
│   │   └── layout/
│   ├── hooks/
│   ├── lib/
│   ├── types/
│   ├── utils/
│   └── styles/
├── tests/
│   ├── unit/
│   ├── integration/
│   └── e2e/
├── docs/
├── scripts/
├── package.json
├── tsconfig.json
├── tailwind.config.js
├── vite.config.ts
├── jest.config.js
├── playwright.config.ts
├── .eslintrc.js
├── .prettierrc
├── .gitignore
└── README.md
```

### FastAPI + SQLAlchemy Template
```
my-api/
├── .github/
│   └── workflows/
├── alembic/
├── app/
│   ├── api/
│   │   ├── v1/
│   │   │   ├── endpoints/
│   │   │   └── dependencies.py
│   │   └── router.py
│   ├── core/
│   │   ├── config.py
│   │   ├── security.py
│   │   └── database.py
│   ├── models/
│   ├── schemas/
│   ├── services/
│   └── utils/
├── tests/
│   ├── unit/
│   └── integration/
├── scripts/
├── requirements.txt
├── requirements-dev.txt
├── pyproject.toml
├── alembic.ini
├── .env.example
├── .gitignore
└── README.md
```

## 🛠️ Configuración Automática

### VS Code Configuration
```json
// .vscode/settings.json
{
  "editor.formatOnSave": true,
  "editor.codeActionsOnSave": {
    "source.fixAll.eslint": true
  },
  "typescript.preferences.importModuleSpecifier": "relative",
  "files.exclude": {
    "**/node_modules": true,
    "**/dist": true,
    "**/build": true
  }
}

// .vscode/extensions.json
{
  "recommendations": [
    "esbenp.prettier-vscode",
    "dbaeumer.vscode-eslint",
    "bradlc.vscode-tailwindcss",
    "ms-vscode.vscode-typescript-next",
    "ms-playwright.playwright"
  ]
}
```

### GitHub Actions
```yaml
# .github/workflows/ci.yml
name: CI

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    
    strategy:
      matrix:
        node-version: [18.x, 20.x]
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Use Node.js ${{ matrix.node-version }}
      uses: actions/setup-node@v3
      with:
        node-version: ${{ matrix.node-version }}
        cache: 'npm'
    
    - name: Install dependencies
      run: npm ci
    
    - name: Run linting
      run: npm run lint
    
    - name: Run type checking
      run: npm run type-check
    
    - name: Run tests
      run: npm run test:coverage
    
    - name: Run E2E tests
      run: npm run test:e2e
    
    - name: Upload coverage
      uses: codecov/codecov-action@v3
```

### Docker Configuration
```dockerfile
# Dockerfile
FROM node:18-alpine AS builder

WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production

COPY . .
RUN npm run build

FROM node:18-alpine AS runner
WORKDIR /app

COPY --from=builder /app/dist ./dist
COPY --from=builder /app/node_modules ./node_modules
COPY --from=builder /app/package.json ./

EXPOSE 3000
CMD ["npm", "start"]
```

## 🧪 Testing Configuration

### Jest Setup
```javascript
// jest.config.js
module.exports = {
  preset: 'ts-jest',
  testEnvironment: 'jsdom',
  setupFilesAfterEnv: ['<rootDir>/tests/setup.ts'],
  moduleNameMapping: {
    '^@/(.*)$': '<rootDir>/src/$1',
  },
  collectCoverageFrom: [
    'src/**/*.{ts,tsx}',
    '!src/**/*.d.ts',
    '!src/**/index.ts',
  ],
  coverageThreshold: {
    global: {
      branches: 80,
      functions: 80,
      lines: 80,
      statements: 80,
    },
  },
};
```

### Playwright E2E
```typescript
// playwright.config.ts
import { defineConfig, devices } from '@playwright/test';

export default defineConfig({
  testDir: './tests/e2e',
  fullyParallel: true,
  forbidOnly: !!process.env.CI,
  retries: process.env.CI ? 2 : 0,
  workers: process.env.CI ? 1 : undefined,
  reporter: 'html',
  use: {
    baseURL: 'http://localhost:3000',
    trace: 'on-first-retry',
  },
  projects: [
    {
      name: 'chromium',
      use: { ...devices['Desktop Chrome'] },
    },
    {
      name: 'firefox',
      use: { ...devices['Desktop Firefox'] },
    },
    {
      name: 'webkit',
      use: { ...devices['Desktop Safari'] },
    },
  ],
  webServer: {
    command: 'npm run dev',
    url: 'http://localhost:3000',
    reuseExistingServer: !process.env.CI,
  },
});
```

## 📚 Documentation Automática

### README Template
```markdown
# Project Name

## Description

Brief description of the project.

## Tech Stack

- **Frontend**: React 18, TypeScript, Tailwind CSS
- **Backend**: FastAPI, SQLAlchemy, PostgreSQL
- **Testing**: Jest, Playwright, Pytest
- **Deployment**: Docker, GitHub Actions

## Getting Started

### Prerequisites

- Node.js 18+
- Python 3.9+
- Docker

### Installation

```bash
# Frontend
npm install
npm run dev

# Backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Project Structure

```
src/
├── components/     # React components
├── hooks/         # Custom hooks
├── lib/           # Utilities
├── types/         # TypeScript types
└── styles/        # CSS/Styles
```

## Testing

```bash
# Unit tests
npm run test

# E2E tests
npm run test:e2e

# Coverage
npm run test:coverage
```

## Deployment

```bash
# Build
npm run build

# Docker
docker build -t my-app .
docker run -p 3000:3000 my-app
```

## Contributing

1. Fork the repository
2. Create feature branch
3. Commit changes
4. Push to branch
5. Create Pull Request

## License

MIT License
```

## 🎯 Uso del Skill

### Para Nuevo Proyecto
```
@project-initializer "crear proyecto React TypeScript con Tailwind"
```

**Genera automáticamente:**
- Estructura completa de carpetas
- Configuración de TypeScript
- Setup de Tailwind CSS
- Configuración de ESLint/Prettier
- Tests unitarios y E2E
- GitHub Actions
- Dockerfile
- Documentación

### Para API Backend
```
@project-initializer "crear API FastAPI con SQLAlchemy y PostgreSQL"
```

**Genera automáticamente:**
- Estructura de aplicación FastAPI
- Models SQLAlchemy
- Schemas Pydantic
- Endpoints CRUD
- Configuración de base de datos
- Alembic migrations
- Tests con Pytest
- Docker compose

### Para Full-Stack
```
@project-initializer "crear proyecto full-stack Next.js + FastAPI con Docker"
```

**Genera automáticamente:**
- Frontend Next.js
- Backend FastAPI
- Docker Compose
- Comunicación API
- Shared types
- Testing integrado
- Deployment配置

## 🚀 Características Avanzadas

### Environment Management
```bash
# .env.example
NODE_ENV=development
API_URL=http://localhost:8000
DATABASE_URL=postgresql://user:pass@localhost/db
JWT_SECRET=your-secret-key
```

### Scripts Automáticos
```json
{
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start",
    "lint": "eslint src --fix",
    "type-check": "tsc --noEmit",
    "test": "jest",
    "test:coverage": "jest --coverage",
    "test:e2e": "playwright test",
    "docker:build": "docker build -t my-app .",
    "docker:run": "docker run -p 3000:3000 my-app"
  }
}
```

### Performance Monitoring
```typescript
// lib/performance.ts
export class PerformanceMonitor {
  static measureComponent(name: string) {
    return (target: any) => {
      // Component performance monitoring
      return target;
    };
  }
  
  static trackPageView(page: string) {
    // Page view tracking
    if (typeof window !== 'undefined') {
      window.gtag?.('config', 'GA_MEASUREMENT_ID', {
        page_path: page,
      });
    }
  }
}
```

---

**Con este skill, cada nuevo proyecto comenzará con estructura profesional, testing integrado y mejores prácticas desde el primer minuto.**
