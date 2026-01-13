---
name: skill-autocomplete-manager
description: Sistema de autocompletado organizado para skills de Windsurf
---

# 🎯 Skill Autocomplete Manager

## 🚀 Problema a Resolver

**Cuando escribes `@` en Windsurf:**
- Muchas opciones genéricas (@app, @function, @class)
- Tus skills personalizados se pierden
- No hay organización por categoría
- Difícil encontrar el skill correcto

## 🎨 Solución: Autocompletado Inteligente

### 1. Categorización de Skills

```
@          ← Raíz
├── @skill/     ← Todos tus skills personalizados
│   ├── @skill/quality/      ← Skills de calidad
│   │   ├── @smart-checker
│   │   └── @architecture-reviewer
│   ├── @skill/enhance/      ← Skills de mejora
│   │   ├── @prompt-enhancer
│   │   ├── @universal-enhancer
│   │   └── @code-refactor
│   ├── @skill/generate/     ← Skills de generación
│   │   ├── @test-generator
│   │   ├── @docs-generator
│   │   └── @boilerplate-gen
│   └── @skill/migrate/      ← Skills de migración
│       ├── @migration-assistant
│       └── @framework-migrator
├── @code/      ← Código genérico ( Windsurf nativo)
│   ├── @app
│   ├── @function
│   └── @class
└── @file/      ← Archivos ( Windsurf nativo)
    ├── @component
    └── @module
```

### 2. Configuración de Autocompletado

**Archivo: `.windsurf/autocomplete-config.json`**
```json
{
  "skill_categories": {
    "quality": {
      "prefix": "@skill/quality/",
      "description": "Skills de análisis de calidad",
      "skills": [
        {
          "name": "smart-checker",
          "description": "Detecta patrones problemáticos y sugiere alternativas",
          "keywords": ["quality", "checker", "analysis", "patterns"]
        },
        {
          "name": "architecture-reviewer", 
          "description": "Revisa arquitectura y sugiere mejoras",
          "keywords": ["architecture", "review", "design", "patterns"]
        }
      ]
    },
    "enhance": {
      "prefix": "@skill/enhance/",
      "description": "Skills para mejorar prompts y código",
      "skills": [
        {
          "name": "prompt-enhancer",
          "description": "Mejora prompts simples a instrucciones detalladas",
          "keywords": ["prompt", "enhance", "improve", "detailed"]
        },
        {
          "name": "universal-enhancer",
          "description": "Mejora prompts para CUALQUIER proyecto/framework",
          "keywords": ["universal", "enhance", "any-project", "framework"]
        }
      ]
    },
    "generate": {
      "prefix": "@skill/generate/",
      "description": "Skills para generar código automáticamente",
      "skills": [
        {
          "name": "test-generator",
          "description": "Genera tests unitarios e integración",
          "keywords": ["test", "testing", "unit", "integration"]
        },
        {
          "name": "docs-generator",
          "description": "Genera documentación técnica",
          "keywords": ["docs", "documentation", "readme", "api"]
        }
      ]
    },
    "migrate": {
      "prefix": "@skill/migrate/",
      "description": "Skills para migraciones y refactorings",
      "skills": [
        {
          "name": "migration-assistant",
          "description": "Asiste en migraciones entre tecnologías",
          "keywords": ["migrate", "migration", "convert", "transform"]
        }
      ]
    }
  },
  "shortcuts": {
    "@qc": "@skill/quality/smart-checker",
    "@pe": "@skill/enhance/prompt-enhancer", 
    "@ue": "@skill/enhance/universal-enhancer",
    "@tg": "@skill/generate/test-generator",
    "@ma": "@skill/migrate/migration-assistant"
  }
}
```

### 3. Experiencia de Usuario Mejorada

**Cuando escribes `@`:**
```
@  ← Opciones organizadas
├── @skill/           ← Tus skills (categorizado)
│   ├── @skill/quality/      ← Análisis de calidad
│   ├── @skill/enhance/      ← Mejora de prompts
│   ├── @skill/generate/     ← Generación de código
│   └── @skill/migrate/      ← Migraciones
├── @code/           ← Código nativo Windsurf
└── @file/           ← Archivos nativos Windsurf
```

**Cuando escribes `@skill/`:**
```
@skill/
├── quality/     ← "Detecta problemas y sugiere alternativas"
├── enhance/     ← "Mejora prompts y código existente"
├── generate/    ← "Genera código automáticamente"
└── migrate/     ← "Asiste en migraciones"
```

**Cuando escribes `@skill/quality/`:**
```
@skill/quality/
├── smart-checker     ← "Detecta patrones problemáticos"
└── architecture-reviewer ← "Revisa arquitectura"
```

### 4. Atajos de Teclado

**Shortcuts para uso rápido:**
```
@qc    → @skill/quality/smart-checker
@pe    → @skill/enhance/prompt-enhancer
@ue    → @skill/enhance/universal-enhancer
@tg    → @skill/generate/test-generator
@ma    → @skill/migrate/migration-assistant
```

### 5. Búsqueda Inteligente

**Búsqueda por palabras clave:**
```
@skill quality    → Muestra todos los skills de calidad
@skill test      → Muestra test-generator
@skill migrate   → Muestra migration-assistant
```

### 6. Context Awareness

**Detección automática del contexto:**
```python
def suggest_skills_by_context(code: str, project_type: str) -> List[str]:
    suggestions = []
    
    # Si hay streaming bidireccional en el código
    if "EventSource" not in code:
        suggestions.append("@skill/quality/smart-checker")
        suggestions.append("@skill/migrate/migration-assistant")
    
    # Si es proyecto React
    if project_type == "react":
        suggestions.append("@skill/enhance/universal-enhancer")
        suggestions.append("@skill/generate/test-generator")
    
    # Si hay callbacks anidados
    if ".then(.then(" in code:
        suggestions.append("@skill/quality/smart-checker")
        suggestions.append("@skill/migrate/migration-assistant")
    
    return suggestions
```

## 🔧 Implementación

### Paso 1: Crear Configuración
```bash
mkdir -p .windsurf/skills/global/skill-autocomplete
# Crear archivos de configuración
```

### Paso 2: Registrar Skills
```python
# Autocompletar con tus skills
def register_skills():
    skills = {
        "@skill/quality/smart-checker": "smart-code-quality-checker",
        "@skill/enhance/prompt-enhancer": "prompt-enhancer", 
        "@skill/enhance/universal-enhancer": "universal-prompt-enhancer",
        # ... más skills
    }
    return skills
```

### Paso 3: Integrar con Windsurf
```json
// .windsurf/config.json
{
  "autocomplete": {
    "enabled": true,
    "categories": true,
    "shortcuts": true,
    "context_aware": true
  }
}
```

## 🎯 Beneficios

### Para Usuarios
- ✅ **Skills organizados** por categoría
- ✅ **Fácil encontrar** el skill correcto
- ✅ **Atajos rápidos** para uso frecuente
- ✅ **Búsqueda inteligente** por palabras clave

### Para Desarrollo
- ✅ **Descubrimiento fácil** de nuevos skills
- ✅ **Uso más frecuente** de skills personalizados
- ✅ **Menos frustración** al buscar skills
- ✅ **Productividad aumentada**

## 🚀 Uso Práctico

**Ejemplos de uso:**
```
# Rápido con shortcuts
@qc "revisa este código"

# Con categorías
@skill/quality/smart-checker "revisa este código"

# Context-aware (sugerencia automática)
# Windsurf sugiere @qc cuando detecta patrones problemáticos en el código
```

---

**Con esto, tus skills estarán siempre organizados y fáciles de usar.**
