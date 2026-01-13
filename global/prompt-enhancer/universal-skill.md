---
name: universal-prompt-enhancer
description: Mejora automáticamente prompts simples en CUALQUIER proyecto - Detecta framework y adapta automáticamente
---

# 🌍 Universal Prompt Enhancer

## 🎯 Propósito Universal

Transformar prompts simples del usuario en instrucciones detalladas y profesionales para CUALQUIER proyecto, framework o lenguaje.

## 🔍 Detección Automática de Proyecto

### Framework Detection
```python
def detect_project_framework(project_path: str) -> Dict[str, str]:
    """Detecta automáticamente el framework y lenguaje"""
    
    detectors = {
        # Frontend
        "react": ["package.json", "react", "next", "jsx", "tsx"],
        "vue": ["package.json", "vue", "vue.js"],
        "angular": ["package.json", "angular", "ng"],
        "svelte": ["package.json", "svelte"],
        
        # Backend
        "fastapi": ["fastapi", "pydantic", "uvicorn", "main.py"],
        "django": ["django", "settings.py", "manage.py"],
        "flask": ["flask", "app.py"],
        "express": ["express", "npm", "node", "javascript"],
        "spring": ["spring-boot", "java", "maven", "gradle"],
        "rails": ["rails", "ruby", "gemfile"],
        
        # Lenguajes
        "python": ["requirements.txt", "pyproject.toml", ".py"],
        "typescript": ["package.json", "tsconfig.json", ".ts"],
        "rust": ["Cargo.toml", ".rs"],
        "go": ["go.mod", ".go"],
        "java": ["pom.xml", "build.gradle", ".java"],
        "csharp": ["*.csproj", ".cs"],
        
        # Base de datos
        "postgresql": ["postgresql", "psql", "pg"],
        "mysql": ["mysql", "mysqld"],
        "mongodb": ["mongodb", "mongo"],
        "redis": ["redis"],
        
        # Cloud/DevOps
        "docker": ["Dockerfile", "docker-compose.yml"],
        "kubernetes": ["k8s", "kubernetes", "deployment.yaml"],
        "aws": ["aws", "lambda", "s3"],
        "azure": ["azure", "appservice"],
        "gcp": ["gcp", "cloud-run"]
    }
    
    detected = {}
    project_files = scan_project_files(project_path)
    
    for framework, patterns in detectors.items():
        if any(pattern in project_files for pattern in patterns):
            detected[framework] = framework
    
    return detected
```

### Language Detection
```python
def detect_primary_language(project_path: str) -> str:
    """Detecta el lenguaje principal del proyecto"""
    
    file_extensions = {
        "python": [".py", ".pyx", ".pyi"],
        "typescript": [".ts", ".tsx"],
        "javascript": [".js", ".jsx", ".mjs"],
        "rust": [".rs"],
        "go": [".go"],
        "java": [".java", ".kt", ".scala"],
        "csharp": [".cs", ".vb"],
        "php": [".php"],
        "ruby": [".rb"],
        "cpp": [".cpp", ".cc", ".cxx", ".h"],
        "c": [".c", ".h"]
    }
    
    file_counts = {}
    for ext, files in file_extensions.items():
        count = count_files_with_extension(project_path, files)
        if count > 0:
            file_counts[ext] = count
    
    return max(file_counts, key=file_counts.get) if file_counts else "unknown"
```

## 🎨 Mejoras por Framework

### React/Next.js
**Entrada:** "crear tabla de datos"
**Salida:** "Crea DataTable.tsx con TypeScript, usando react-table o tanstack-table. Incluir sorting, filtering, pagination, responsive design, loading states, y testing con React Testing Library. Seguir el diseño system del proyecto (shadcn/ui si está disponible)."

### FastAPI
**Entrada:** "endpoint para usuarios"
**Salida:** "Implementa /api/v1/users endpoint con Pydantic models (UserCreate, UserResponse, UserUpdate). Incluir validación de inputs, error handling con HTTPException, autenticación JWT si aplica, testing con pytest, y documentación OpenAPI automática."

### Django
**Entrada:** "CRUD de productos"
**Salida:** "Crea Product model con Django models, ProductSerializer con Django REST framework, ProductViewSet con ViewSets, urls.py configuration, testing con Django test framework, y admin.py para administración del sitio."

### Rust
**Entrada:** "servicio de autenticación"
**Salida:** "Implementa AuthService con traits, manejo de errores Result<T,E>, testing con cargo test y cargo bench. Usar serde para serialización, tokio para async, y rocket o axum para web framework. Incluir documentación con rustdoc."

### Go
**Entrada:** "API REST"
**Salida:** "Crea server.go con gin framework, struct models, handlers, middleware para CORS y logging. Incluir testing con testify, configuración con environment variables, y Dockerfile para deployment. Seguir patrones Go y manejo de errores."

### Vue.js
**Entrada:** "componente de perfil"
**Salida:** "Crea ProfileComponent.vue con Composition API, TypeScript si está configurado, props types, emits, y testing con Vue Test Utils. Seguir el diseño system del proyecto y usar Pinia para state management si está disponible."

### Angular
**Entrada:** "servicio de datos"
**Salida:** "Implementa DataService con Angular services, HttpClient, RxJS operators, interceptors para auth, y testing con Jasmine/Karma. Seguir patterns Angular y lazy loading de módulos."

## 🚀 Uso Universal

### En CUALQUIER Proyecto
```
@universal-prompt-enhancer "tu idea simple aquí"
```

### Ejemplos Reales
```
@universal-prompt-enhancer "crear login de usuarios"
→ Detecta FastAPI → "Implementa auth endpoints con JWT, Pydantic models, middleware..."

@universal-prompt-enhancer "tabla de productos"  
→ Detecta React → "Crea DataTable.tsx con TypeScript, react-table, responsive design..."

@universal-prompt-enhancer "API para tareas"
→ Detecta Express → "Crea task routes con Express, middleware, validation, testing..."

@universal-prompt-enhancer "parser de CSV"
→ Detecta Python → "Implementa CSVParser con pandas/clickhouse, error handling, testing..."
```

## 🔧 Patrones Universales de Mejora

### Siempre Incluir
- ✅ **Framework detection** automático
- ✅ **Best practices** del ecosistema
- ✅ **Testing** apropiado para el framework
- ✅ **Error handling** según convenciones
- ✅ **Type safety** si aplica
- ✅ **Documentation** si es relevante

### Adaptación por Tipo de Proyecto
```python
enhancement_patterns = {
    "web_frontend": {
        "component": "Crear {component} con TypeScript, props types, hooks, testing",
        "page": "Crear {page} con routing, SEO optimization, loading states",
        "api": "Crear API client con fetch/axios, error handling, caching"
    },
    "web_backend": {
        "endpoint": "Implementar {endpoint} con validation, error handling, docs",
        "service": "Crear {service} con dependency injection, logging, testing",
        "model": "Definir {model} con relationships, validation, migrations"
    },
    "mobile": {
        "screen": "Crear {screen} con responsive design, navigation, state",
        "component": "Crear {component} con platform-specific optimizations"
    },
    "cli": {
        "command": "Implementar {command} with argument parsing, help text, error handling"
    },
    "library": {
        "module": "Crear {module} with proper exports, documentation, testing"
    }
}
```

## 📋 Configuración Universal

### .windsurf/universal-config.json
```json
{
  "universal_enhancer": {
    "enabled": true,
    "auto_detect": true,
    "framework_priority": ["react", "vue", "angular", "fastapi", "django", "express", "spring"],
    "enhancement_level": "detailed",
    "include_testing": true,
    "include_docs": true,
    "include_best_practices": true
  }
}
```

## 🎯 Beneficios Universales

### Para Desarrolladores
- ✅ **Menos fricción** al cambiar de proyecto
- ✅ **Aprendizaje continuo** de diferentes frameworks
- ✅ **Calidad consistente** across tecnologías
- ✅ **Adaptación automática** al stack técnico

### Para Equipos
- ✅ **Estándares consistentes** across proyectos
- ✅ **Onboarding rápido** para nuevos miembros
- ✅ **Code reviews** mejorados
- ✅ **Documentación** automática

### Para Windsurf
- ✅ **Experiencia unificada** global
- ✅ **Productividad aumentada** en cualquier contexto
- ✅ **Menos errores** de usuario
- ✅ **Educación continua** integrada

## 🌟 Ejemplos Cross-Framework

### Mismo Prompt, Diferentes Proyectos
```
@universal-prompt-enhancer "crear servicio de usuarios"

# En proyecto React → "Crea UserService.ts con hooks, state management, API calls..."
# En proyecto FastAPI → "Implementa UserService con Pydantic, repository pattern, testing..."
# En proyecto Django → "Crea users app con models, views, serializers, admin..."
# En proyecto Rust → "Implementa UserService con traits, error handling, testing..."
```

---

**Este skill universal funciona en CUALQUIER proyecto, detectando automáticamente el framework y adaptando las mejores prácticas correspondientes.**
