---
name: smart-code-quality-checker
description: Analiza código y detecta PATRONES PROBLEMÁTICOS, sugiere ALTERNATIVAS mejores, no solo mejora código existente
---

# 🧠 Smart Code Quality Checker

## 🎯 Filosofía: NO "Cavar el Hueco Más Profundo"

**❌ NO hacer:** Mejorar código con patrones problemáticos
**✅ SÍ hacer:** Detectar patrones problemáticos y sugerir alternativas mejores

## 🔍 Patrones Problemáticos Detectados

### 1. Sockets bidireccionales (cuando SSE es mejor)
**Indicadores:** conexiones bidireccionales para updates unidireccionales
**Problemas:** Inestabilidad, complejidad, reconexiones
**Alternativa:** Server-Sent Events (SSE)
**Recomendación:** Usar SSE para updates unidireccionales

### 2. Callback Hell
**Indicadores:** `.then(.then(`, `callback(callback(`, nested callbacks
**Problemas:** Legibilidad, mantenimiento, debugging
**Alternativa:** async/await, Promise.all
**Recomendación:** Refactor a async/await

### 3. Any Types
**Indicadores:** `any`, `Any`, `: any`
**Problemas:** Type safety, runtime errors
**Alternativa:** Interfaces, generics, union types
**Recomendación:** Definir tipos específicos

### 4. Direct DOM Manipulation
**Indicadores:** `document.getElementById`, `innerHTML`, `appendChild`
**Problemas:** Performance, memory leaks, XSS
**Alternativa:** React/Vue/Svelte virtual DOM
**Recomendación:** Usar framework moderno

### 5. Synchronous Operations
**Indicadores:** Bloqueo de UI, operaciones síncronas pesadas
**Problemas:** UI freeze, bad UX
**Alternativa:** Web Workers, async operations
**Recomendación:** Mover a background threads

### 6. Hardcoded Values
**Indicadores:** Magic numbers, URLs hardcodeadas
**Problemas:** Mantenimiento, configuración
**Alternativa:** Environment variables, config files
**Recomendación:** Externalizar configuración

### 7. Large Functions
**Indicadores:** Funciones > 50 líneas, múltiples responsabilidades
**Problemas:** Testing, mantenibilidad
**Alternativa:** Small functions, single responsibility
**Recomendación:** Dividir en funciones pequeñas

### 8. Deep Nesting
**Indicadores:** Más de 3 niveles de anidación
**Problemas:** Complejidad cognitiva
**Alternativa:** Early returns, guard clauses
**Recomendación:** Aplanar estructura

## 🚀 Uso Inteligente

### Detectar Problemas de Raíz
```
@smart-code-quality-checker "revisa este código"
```

**Respuesta:**
```
🔍 DETECTADO: Patrón de streaming bidireccional problemático
⚠️  Problema: Inestabilidad en conexiones para updates unidireccionales
✅ Alternativa: Server-Sent Events (SSE)
🎯 Recomendación: Migrar a SSE
🚀 Acción: @migration-assistant "migrar a SSE"
```

### Sugerir Refactoring
```
@smart-code-quality-checker "revisa este callback hell"
```

**Respuesta:**
```
🔍 DETECTADO: Callback Hell
⚠️  Problema: Código difícil de leer y mantener
✅ Alternativa: async/await
🎯 Recomendación: Refactor a async/await
🚀 Acción: @refactoring-helper "convertir callbacks a async/await"
```

## 🔄 Flujo de Trabajo

### 1. Detección
```python
def detect_problematic_patterns(code: str) -> List[Pattern]:
    patterns = []
    
    for pattern_name, pattern_info in PROBLEMATIC_PATTERNS.items():
        if any(indicator in code for indicator in pattern_info["indicators"]):
            patterns.append({
                "name": pattern_name,
                "severity": pattern_info["severity"],
                "issues": pattern_info["issues"],
                "alternatives": pattern_info["alternatives"],
                "recommendation": pattern_info["recommendation"]
            })
    
    return patterns
```

### 2. Análisis Contextual
```python
def analyze_context(code: str, project_type: str) -> Dict:
    """Analiza el contexto para dar recomendaciones específicas"""
    
    if project_type == "react" and "EventSource" not in code:
        return {
            "pattern": "bidirectional_socket_in_react",
            "issue": "React no necesita sockets bidireccionales para server updates",
            "alternative": "SSE + useEffect cleanup",
            "recommendation": "Usar EventSource en React"
        }
    
    return {}
```

### 3. Recomendaciones Accionables
```python
def generate_actionable_recommendations(patterns: List[Pattern]) -> List[str]:
    """Genera recomendaciones que se pueden ejecutar"""
    
    recommendations = []
    
    for pattern in patterns:
        if pattern["name"] == "bidirectional_socket":
            recommendations.append("@migration-assistant 'migrar a SSE'")
        elif pattern["name"] == "callback_hell":
            recommendations.append("@refactoring-helper 'convertir a async/await'")
        elif pattern["name"] == "any_types":
            recommendations.append("@typescript-helper 'definir tipos específicos'")
    
    return recommendations
```

## 📋 Ejemplos Reales

### Caso 1: Sockets bidireccionales en Next.js
**Entrada:** Código de sockets bidireccionales en componente React
**Salida:** "Detecté sockets bidireccionales en React. Para tu caso (pipeline updates), SSE es mejor. ¿Quieres migrar?"

### Caso 2: Any Types en TypeScript
**Entrada:** Código con muchos `any`
**Salida:** "Detecté 15 usos de `any`. Esto elimina la ventaja de TypeScript. Te ayudo a definir interfaces."

### Caso 3: Callback Hell
**Entrada:** Código anidado con callbacks
**Salida:** "Callback hell detectado. async/await haría esto 10x más legible. ¿Quieres refactor?"

### Caso 4: Hardcoded URLs
**Entrada:** URLs hardcodeadas en código
**Salida:** "URLs hardcodeadas detectadas. Esto romperá en producción. Te ayudo a usar environment variables."

## 🎯 Beneficios del Checker Inteligente

### Para Desarrolladores
- ✅ **Detecta problemas de raíz**, no solo síntomas
- ✅ **Sugiere alternativas mejores**, no solo parches
- ✅ **Previene deuda técnica** futura
- ✅ **Educa sobre mejores prácticas**

### Para Proyectos
- ✅ **Calidad sostenible** a largo plazo
- ✅ **Menos refactorings** masivos
- ✅ **Código más mantenible**
- ✅ **Mejor arquitectura**

## 🚀 Integración con Otros Skills

El checker inteligente se integra con:
- **@migration-assistant** - Para migraciones
- **@refactoring-helper** - Para refactorings
- **@typescript-helper** - Para tipos
- **@architecture-reviewer** - Para arquitectura

---

**Este checker NO te deja cavando el mismo hueco, te enseña a usar una pala mejor.**
