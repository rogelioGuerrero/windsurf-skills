---
name: prompt-enhancer
description: Mejora automáticamente prompts simples en CUALQUIER proyecto de Windsurf - Universal para todos los proyectos
---

# 🌍 Global Prompt Enhancer

## 🎯 Propósito Universal

Transformar prompts simples del usuario en instrucciones detalladas y profesionales para CUALQUIER proyecto, no solo RAG Factory.

## 🔄 Funcionamiento Global

### Detecta Proyecto Actual
```python
def detect_project_type(project_path: str) -> str:
    """Detecta tipo de proyecto automáticamente"""
    
    if "package.json" in os.listdir(project_path):
        return "frontend"  # React/Next.js
    
    if "requirements.txt" in os.listdir(project_path) or "pyproject.toml" in os.listdir(project_path):
        return "backend"   # Python/FastAPI
    
    if "Cargo.toml" in os.listdir(project_path):
        return "rust"      # Rust
    
    if "go.mod" in os.listdir(project_path):
        return "go"        # Go
    
    return "general"
```

### Adapta al Tipo de Proyecto
```python
def enhance_for_project_type(prompt: str, project_type: str) -> str:
    """Mejora prompt según el tipo de proyecto"""
    
    enhancers = {
        "frontend": enhance_frontend_prompt,
        "backend": enhance_backend_prompt,
        "rust": enhance_rust_prompt,
        "go": enhance_go_prompt,
        "general": enhance_general_prompt
    }
    
    return enhancers.get(project_type, enhance_general_prompt)(prompt)
```

## 🎨 Mejoras por Tipo de Proyecto

### Frontend (React/Next.js)
**Entrada:** "crear componente para perfil"
**Salida:** "Crea ProfileComponent.tsx con TypeScript, siguiendo el diseño system del proyecto. Incluir props types, hooks personalizados, testing con Jest, y responsive design. Usar shadcn/ui si está disponible."

### Backend (Python/FastAPI)
**Entrada:** "endpoint para usuarios"
**Salida:** "Implementa /api/v1/users endpoint con Pydantic models, autenticación JWT, validación de inputs, error handling, y tests unitarios. Seguir patrones RESTful y documentación OpenAPI."

### Rust
**Entrada:** "servicio de autenticación"
**Salida:** "Crea AuthService con traits, manejo de errores Result<T>, testing con cargo test, y documentación con rustdoc. Usar tokio para async y serde para serialización."

### Go
**Entrada:** "API REST"
**Salida:** "Implementa server.go con gin framework, middleware para CORS, struct models, handlers, y testing con testify. Seguir patrones Go y manejo de errores."

## 🚀 Uso Global

### En CUALQUIER Proyecto
```
@prompt-enhancer "tu idea simple aquí"
```

### Automático (Opcional)
```
tu idea simple aquí  # Si termina con !, se auto-mejora
```

## 📋 Patrones Universales

### Siempre Incluir
- ✅ **Contexto del proyecto** (framework, lenguaje)
- ✅ **Mejores prácticas** del ecosistema
- ✅ **Testing** unitario/integración
- ✅ **Error handling** apropiado
- ✅ **Documentación** si aplica

### Detectar Frameworks
```python
framework_detectors = {
    "react": ["package.json", "react", "next"],
    "fastapi": ["fastapi", "pydantic", "uvicorn"],
    "django": ["django", "settings.py"],
    "express": ["express", "npm", "node"],
    "spring": ["spring-boot", "java", "maven"],
    "rails": ["rails", "ruby", "gemfile"]
}
```

## 🔧 Configuración Global

### .windsurf/config.json
```json
{
  "global_skills": {
    "prompt-enhancer": {
      "enabled": true,
      "auto_enhance": true,
      "projects": ["all"],
      "enhance_patterns": ["simple", "incomplete", "vague"]
    }
  }
}
```

### Activación por Proyecto
```python
# .windsurf/project-config.json (opcional por proyecto)
{
  "prompt_enhancer": {
    "framework": "fastapi",
    "patterns": ["rest", "crud", "auth"],
    "exclude_patterns": ["debug", "test"]
  }
}
```

## 🎯 Beneficios Globales

### Para Usuarios
- ✅ **Menos fricción** en cualquier proyecto
- ✅ **Aprendizaje continuo** de mejores prácticas
- ✅ **Calidad consistente** across proyectos
- ✅ **Adaptación automática** al framework

### Para Windsurf
- ✅ **Experiencia unificada** global
- ✅ **Menos errores** de usuario
- ✅ **Mayor productividad** general
- ✅ **Educación continua** de desarrolladores

## 🌟 Ejemplos Reales

### Proyecto React
```
@prompt-enhancer "crear tabla de datos"
→ "Crea DataTable.tsx con TypeScript, sorting, filtering, pagination. Usar react-table o tanstack-table, responsive design, y testing con React Testing Library."
```

### Proyecto FastAPI
```
@prompt-enhancer "CRUD para productos"
→ "Implementa endpoints /api/v1/products con GET/POST/PUT/DELETE, Pydantic models, SQLAlchemy integration, testing con pytest, y OpenAPI documentation."
```

### Proyecto Rust
```
@prompt-enhancer "parser de JSON"
→ "Crea JsonParser con serde, manejo de errores Result<T,E>, testing con cargo test, y benchmarks con criterion. Usar traits para extensibilidad."
```

---

**Este skill global funciona en TODOS tus proyectos de Windsurf, adaptándose automáticamente al tipo de proyecto y framework.**
