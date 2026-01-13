#!/usr/bin/env python3
"""
Universal Prompt Enhancer - Funciona en CUALQUIER proyecto
"""

import os
import re
from typing import Dict, List, Tuple, Optional
from pathlib import Path

class UniversalPromptEnhancer:
    def __init__(self):
        self.framework_detectors = {
            # Frontend Frameworks
            "react": ["package.json", "react", "next", "jsx", "tsx", "useEffect", "useState"],
            "vue": ["package.json", "vue", "vue.js", "<template>", "v-if"],
            "angular": ["package.json", "angular", "ng", "Component", "@angular"],
            "svelte": ["package.json", "svelte", "<script>", "onMount"],
            
            # Backend Frameworks
            "fastapi": ["fastapi", "pydantic", "uvicorn", "main.py", "from fastapi"],
            "django": ["django", "settings.py", "manage.py", "models.py", "views.py"],
            "flask": ["flask", "app.py", "Flask", "render_template"],
            "express": ["express", "npm", "node", "javascript", "app.listen"],
            "spring": ["spring-boot", "java", "maven", "gradle", "@SpringBootApplication"],
            "rails": ["rails", "ruby", "gemfile", "ApplicationController"],
            
            # Languages
            "python": ["requirements.txt", "pyproject.toml", ".py", "import ", "def "],
            "typescript": ["package.json", "tsconfig.json", ".ts", "interface ", "type "],
            "javascript": ["package.json", ".js", "const ", "let ", "function "],
            "rust": ["Cargo.toml", ".rs", "fn ", "struct ", "impl ", "use "],
            "go": ["go.mod", ".go", "func ", "type ", "package "],
            "java": ["pom.xml", "build.gradle", ".java", "public class ", "import java"],
            "csharp": ["*.csproj", ".cs", "public class ", "using System"],
            
            # Databases
            "postgresql": ["postgresql", "psql", "pg", "SELECT", "FROM"],
            "mysql": ["mysql", "mysqld", "SELECT", "FROM"],
            "mongodb": ["mongodb", "mongo", "db.collection"],
            "redis": ["redis", "SET", "GET"],
            
            # Cloud/DevOps
            "docker": ["Dockerfile", "docker-compose.yml", "FROM", "RUN"],
            "kubernetes": ["k8s", "kubernetes", "deployment.yaml", "spec:"],
            "aws": ["aws", "lambda", "s3", "boto3", "import aws"],
            "azure": ["azure", "appservice", "azure-cli"],
            "gcp": ["gcp", "cloud-run", "google.cloud"]
        }
        
        self.enhancement_patterns = {
            "react": {
                "component": "Crear {component}.tsx con TypeScript, props types, hooks (useState, useEffect), responsive design, y testing con React Testing Library. Seguir el diseño system del proyecto.",
                "page": "Crear {page} con Next.js routing, SEO optimization, getServerSideProps o getStaticProps según corresponda, loading states, y error boundaries.",
                "hook": "Crear {hook} con TypeScript, custom hook pattern, proper dependencies array, y testing con @testing-library/react-hooks.",
                "service": "Crear {service} con fetch/axios, error handling, loading states, caching strategy, y TypeScript interfaces.",
                "api": "Crear API client con TypeScript, interceptors for auth, error handling, retry logic, y proper typing."
            },
            
            "fastapi": {
                "endpoint": "Implementar /api/v1/{endpoint} con Pydantic models, validation, error handling con HTTPException, y testing con pytest. Incluir documentación OpenAPI automática.",
                "model": "Definir {model} con Pydantic BaseModel, field validation, relationships, examples, y custom validators.",
                "service": "Crear {service} con dependency injection, logging, error handling, y unit testing. Usar repository pattern si aplica.",
                "crud": "Implementar CRUD operations para {entity} con FastAPI, Pydantic models, database integration, y testing completo."
            },
            
            "django": {
                "model": "Crear {model} con Django models, field types, relationships, constraints, custom managers, y migrations.",
                "view": "Crear {view} con Django REST framework ViewSets, serializers, permissions, filtering, y testing.",
                "app": "Crear {app} Django app con models.py, views.py, serializers.py, urls.py, admin.py, y testing.",
                "template": "Crear {template} con Django templates, context variables, template tags, y responsive design."
            },
            
            "rust": {
                "struct": "Definir {struct} con Rust struct, derive macros (Debug, Clone, Serialize), trait implementations, y unit testing.",
                "service": "Implementar {service} con traits, Result<T,E> error handling, async con tokio, y testing con cargo test.",
                "parser": "Crear {parser} con nom o similar, error handling, performance optimization, y benchmarks con criterion.",
                "api": "Crear API con rocket o axum, request/response structs, middleware, error handling, y OpenAPI documentation."
            },
            
            "go": {
                "handler": "Crear {handler} con Go HTTP handlers, struct models, JSON encoding/decoding, error handling, y testing con testify.",
                "service": "Implementar {service} con Go interfaces, dependency injection, logging, y unit testing.",
                "model": "Definir {model} con Go structs, JSON tags, validation, database tags, and methods.",
                "api": "Crear API con gin framework, middleware, routing, request/response structs, and testing."
            },
            
            "vue": {
                "component": "Crear {component}.vue con Composition API, TypeScript si aplica, props, emits, y testing con Vue Test Utils.",
                "composable": "Crear {composable} con Vue 3 Composition API, TypeScript, reactivity, y testing.",
                "store": "Implementar {store} con Pinia, TypeScript, state management, actions, y testing."
            },
            
            "angular": {
                "component": "Crear {component} con Angular components, TypeScript, decorators, dependency injection, y testing con Jasmine.",
                "service": "Crear {service} con Angular services, HttpClient, RxJS operators, interceptors, y unit testing.",
                "module": "Crear {module} con Angular modules, lazy loading, routing, guards, y testing."
            },
            
            "express": {
                "route": "Crear {route} con Express router, middleware, request/response handling, validation, y testing.",
                "middleware": "Implementar {middleware} con Express middleware, error handling, logging, authentication, y testing.",
                "controller": "Crear {controller} con Express controller pattern, dependency injection, validation, y unit testing."
            },
            
            "spring": {
                "controller": "Crear {controller} con Spring Boot @RestController, @RequestMapping, dependency injection, validation, y testing.",
                "service": "Implementar {service} con Spring @Service, business logic, transactions, y unit testing.",
                "entity": "Definir {entity} con JPA @Entity, relationships, validation, repositories, y testing."
            },
            
            "rails": {
                "controller": "Crear {controller} con Rails controller, strong parameters, before actions, y testing.",
                "model": "Crear {model} con Rails model, validations, associations, callbacks, y testing.",
                "service": "Implementar {service} con Rails service objects, business logic, error handling, y testing."
            }
        }
        
        self.general_patterns = {
            "test": "Crear testing completo con unit tests, integration tests, y mocking según el framework del proyecto.",
            "config": "Implementar configuración con environment variables, validation, defaults, y documentation.",
            "error": "Agregar error handling apropiado para el framework, logging, y user-friendly error messages.",
            "docs": "Incluir documentación técnica con ejemplos, API docs si aplica, y README si es necesario."
        }

    def detect_project_info(self, project_path: str) -> Dict[str, str]:
        """Detecta información del proyecto"""
        project_info = {
            "primary_framework": "",
            "language": "",
            "secondary_frameworks": [],
            "databases": [],
            "cloud_tools": []
        }
        
        if not os.path.exists(project_path):
            return project_info
        
        # Escanear archivos del proyecto
        project_files = self._scan_project_files(project_path)
        
        # Detectar frameworks
        detected_frameworks = []
        framework_scores = {}
        
        for framework, patterns in self.framework_detectors.items():
            score = sum(1 for pattern in patterns if pattern in project_files)
            if score > 0:
                detected_frameworks.append(framework)
                framework_scores[framework] = score
        
        # Framework primario (mayor score)
        if framework_scores:
            project_info["primary_framework"] = max(framework_scores, key=framework_scores.get)
            project_info["secondary_frameworks"] = [fw for fw in detected_frameworks if fw != project_info["primary_framework"]]
        
        # Detectar lenguaje
        language_indicators = {
            "python": [".py", "requirements.txt", "pyproject.toml", "import "],
            "typescript": [".ts", ".tsx", "tsconfig.json", "interface "],
            "javascript": [".js", ".jsx", "package.json", "const "],
            "rust": [".rs", "Cargo.toml", "fn ", "struct "],
            "go": [".go", "go.mod", "func ", "package "],
            "java": [".java", "pom.xml", "build.gradle", "public class "],
            "csharp": [".cs", "*.csproj", "using System"]
        }
        
        language_scores = {}
        for lang, indicators in language_indicators.items():
            score = sum(1 for indicator in indicators if indicator in project_files)
            if score > 0:
                language_scores[lang] = score
        
        if language_scores:
            project_info["language"] = max(language_scores, key=language_scores.get)
        
        # Detectar bases de datos
        db_indicators = {
            "postgresql": ["postgresql", "psql", "pg"],
            "mysql": ["mysql", "mysqld"],
            "mongodb": ["mongodb", "mongo"],
            "redis": ["redis"]
        }
        
        for db, indicators in db_indicators.items():
            if any(indicator in project_files for indicator in indicators):
                project_info["databases"].append(db)
        
        # Detectar herramientas cloud
        cloud_indicators = {
            "docker": ["Dockerfile", "docker-compose.yml", "FROM"],
            "kubernetes": ["k8s", "kubernetes", "deployment.yaml"],
            "aws": ["aws", "lambda", "s3", "boto3"],
            "azure": ["azure", "appservice"],
            "gcp": ["gcp", "cloud-run", "google.cloud"]
        }
        
        for cloud, indicators in cloud_indicators.items():
            if any(indicator in project_files for indicator in indicators):
                project_info["cloud_tools"].append(cloud)
        
        return project_info

    def _scan_project_files(self, project_path: str) -> str:
        """Escanea archivos del proyecto y retorna contenido combinado"""
        try:
            all_files_content = ""
            
            # Archivos clave a examinar
            key_files = [
                "package.json", "requirements.txt", "pyproject.toml", "Cargo.toml",
                "go.mod", "pom.xml", "build.gradle", "*.csproj",
                "Dockerfile", "docker-compose.yml", "tsconfig.json",
                "main.py", "app.py", "index.js", "index.ts"
            ]
            
            for root, dirs, files in os.walk(project_path):
                # Ignorar directorios comunes
                dirs[:] = [d for d in dirs if not d.startswith('.') and d not in ['node_modules', '__pycache__', 'target', 'build']]
                
                for file in files:
                    file_path = os.path.join(root, file)
                    
                    # Leer archivos clave o archivos pequeños
                    if file in key_files or file.endswith(('.py', '.js', '.ts', '.rs', '.go', '.java', '.cs')):
                        try:
                            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                                content = f.read()
                                all_files_content += content + "\n"
                        except Exception:
                            continue
            
            return all_files_content.lower()
            
        except Exception:
            return ""

    def enhance_prompt(self, prompt: str, project_path: str = ".") -> str:
        """Mejora un prompt según el proyecto actual"""
        
        # Detectar información del proyecto
        project_info = self.detect_project_info(project_path)
        
        # Extraer componentes del prompt
        components = self._extract_components(prompt)
        
        # Generar prompt mejorado
        enhanced = self._build_enhanced_prompt(components, project_info)
        
        return enhanced

    def _extract_components(self, prompt: str) -> Dict[str, str]:
        """Extrae componentes clave del prompt"""
        components = {
            "action": "",
            "target": "",
            "context": "",
            "features": []
        }
        
        # Extraer acción
        action_patterns = ["crear", "implementa", "agrega", "modifica", "actualiza", "build", "develop"]
        for pattern in action_patterns:
            if pattern in prompt.lower():
                components["action"] = pattern
                break
        
        # Extraer objetivo
        target_patterns = ["component", "endpoint", "service", "model", "page", "hook", "controller", "module"]
        for pattern in target_patterns:
            if pattern in prompt.lower():
                components["target"] = pattern
                break
        
        # Extraer contexto específico
        context_patterns = ["login", "auth", "users", "products", "orders", "chat", "table", "form", "dashboard"]
        for pattern in context_patterns:
            if pattern in prompt.lower():
                components["context"] = pattern
                break
        
        # Extraer características
        feature_patterns = ["crud", "api", "rest", "testing", "docs", "responsive", "async", "real-time"]
        components["features"] = [pattern for pattern in feature_patterns if pattern in prompt.lower()]
        
        return components

    def _build_enhanced_prompt(self, components: Dict[str, str], project_info: Dict[str, str]) -> str:
        """Construye el prompt mejorado"""
        
        framework = project_info.get("primary_framework", "")
        language = project_info.get("language", "")
        
        # Obtener patrón de mejora
        enhancement_pattern = self.enhancement_patterns.get(framework, {})
        
        # Construir prompt base
        if components["action"] and components["target"]:
            pattern_key = f"{components['target']}"
            if pattern_key in enhancement_pattern:
                base_template = enhancement_pattern[pattern_key]
            else:
                base_template = f"Crear {components['target']} con mejores prácticas de {framework}."
        else:
            base_template = f"Implementar {components['context'] or 'funcionalidad'} con {framework}."
        
        # Reemplazar placeholders
        if "{component}" in base_template:
            base_template = base_template.replace("{component}", components["target"] or "component")
        if "{entity}" in base_template:
            base_template = base_template.replace("{entity}", components["context"] or "entity")
        if "{endpoint}" in base_template:
            base_template = base_template.replace("{endpoint}", components["context"] or "endpoint")
        if "{model}" in base_template:
            base_template = base_template.replace("{model}", components["context"] or "model")
        if "{service}" in base_template:
            base_template = base_template.replace("{service}", components["context"] or "service")
        if "{page}" in base_template:
            base_template = base_template.replace("{page}", components["context"] or "page")
        if "{hook}" in base_template:
            base_template = base_template.replace("{hook}", components["context"] or "hook")
        if "{controller}" in base_template:
            base_template = base_template.replace("{controller}", components["context"] or "controller")
        if "{module}" in base_template:
            base_template = base_template.replace("{module}", components["context"] or "module")
        if "{app}" in base_template:
            base_template = base_template.replace("{app}", components["context"] or "app")
        if "{parser}" in base_template:
            base_template = base_template.replace("{parser}", components["context"] or "parser")
        if "{view}" in base_template:
            base_template = base_template.replace("{view}", components["context"] or "view")
        if "{store}" in base_template:
            base_template = base_template.replace("{store}", components["context"] or "store")
        if "{route}" in base_template:
            base_template = base_template.replace("{route}", components["context"] or "route")
        if "{middleware}" in base_template:
            base_template = base_template.replace("{middleware}", components["context"] or "middleware")
        
        # Agregar características adicionales
        additions = []
        
        if "testing" in components["features"]:
            additions.append("testing completo")
        
        if "docs" in components["features"]:
            additions.append("documentación")
        
        if "responsive" in components["features"]:
            additions.append("diseño responsive")
        
        if "async" in components["features"]:
            additions.append("soporte async")
        
        # Agregar información de bases de datos si aplica
        if project_info["databases"] and components["target"] in ["model", "service", "endpoint"]:
            db_info = f"integración con {', '.join(project_info['databases'])}"
            additions.append(db_info)
        
        # Construir prompt final
        enhanced_parts = [base_template]
        
        if additions:
            enhanced_parts.append(f"Incluir {', '.join(additions)}.")
        
        # Agregar recomendaciones generales
        general_additions = []
        
        if language == "typescript" or language == "javascript":
            general_additions.append("TypeScript types")
        
        if language == "python":
            general_additions.append("type hints")
        
        if project_info["cloud_tools"]:
            general_additions.append(f"configuración para {', '.join(project_info['cloud_tools'])}")
        
        if general_additions:
            enhanced_parts.append(f"Usar {', '.join(general_additions)}.")
        
        # Limpiar y formatear
        enhanced = " ".join(enhanced_parts)
        enhanced = enhanced.replace("  ", " ").strip()
        
        return enhanced

# Ejemplo de uso
if __name__ == "__main__":
    enhancer = UniversalPromptEnhancer()
    
    # Detectar proyecto actual
    project_info = enhancer.detect_project_info(".")
    print("Project Info:", project_info)
    
    # Probar enhancement
    test_prompts = [
        "crear login de usuarios",
        "tabla de productos", 
        "endpoint para tareas",
        "servicio de autenticación",
        "componente de perfil"
    ]
    
    for prompt in test_prompts:
        enhanced = enhancer.enhance_prompt(prompt, ".")
        print(f"\nOriginal: {prompt}")
        print(f"Mejorado: {enhanced}")
        print("-" * 80)
