#!/usr/bin/env python3
"""
Skill Autocomplete Manager - Organiza y facilita el uso de skills en Windsurf
"""

import json
import os
from typing import Dict, List, Optional
from pathlib import Path

class SkillAutocompleteManager:
    def __init__(self):
        self.config_path = Path(".windsurf/autocomplete-config.json")
        self.skills_path = Path(".windsurf/skills")
        self.load_config()
    
    def load_config(self):
        """Carga configuración de autocompletado"""
        if self.config_path.exists():
            with open(self.config_path, 'r') as f:
                self.config = json.load(f)
        else:
            self.config = self.create_default_config()
    
    def create_default_config(self) -> Dict:
        """Crea configuración por defecto"""
        return {
            "skill_categories": {
                "quality": {
                    "prefix": "@skill/quality/",
                    "description": "Skills de análisis de calidad",
                    "skills": []
                },
                "enhance": {
                    "prefix": "@skill/enhance/",
                    "description": "Skills para mejorar prompts y código",
                    "skills": []
                },
                "generate": {
                    "prefix": "@skill/generate/",
                    "description": "Skills para generar código automáticamente",
                    "skills": []
                },
                "migrate": {
                    "prefix": "@skill/migrate/",
                    "description": "Skills para migraciones y refactorings",
                    "skills": []
                }
            },
            "shortcuts": {
                "@qc": "@skill/quality/smart-checker",
                "@pe": "@skill/enhance/prompt-enhancer",
                "@ue": "@skill/enhance/universal-enhancer",
                "@tg": "@skill/generate/test-generator",
                "@ma": "@skill/migrate/migration-assistant"
            },
            "context_aware": True,
            "search_enabled": True
        }
    
    def discover_skills(self) -> Dict[str, Dict]:
        """Descubre automáticamente todos los skills disponibles"""
        skills = {}
        
        if not self.skills_path.exists():
            return skills
        
        # Recorrer todos los directorios de skills
        for skill_dir in self.skills_path.rglob("skill.md"):
            skill_path = skill_dir.parent
            skill_name = self.extract_skill_name(skill_path)
            
            # Leer metadata del skill
            metadata = self.read_skill_metadata(skill_path / "skill.md")
            
            if metadata:
                skills[skill_name] = {
                    "path": str(skill_path),
                    "metadata": metadata,
                    "category": self.categorize_skill(skill_name, metadata)
                }
        
        return skills
    
    def extract_skill_name(self, skill_path: Path) -> str:
        """Extrae nombre del skill desde la ruta"""
        parts = skill_path.parts
        
        # Buscar el directorio que contiene skill.md
        for i, part in enumerate(parts):
            if part == "skills":
                # El nombre está después de 'skills'
                if i + 1 < len(parts):
                    return parts[i + 1]
        
        return skill_path.name
    
    def read_skill_metadata(self, skill_file: Path) -> Optional[Dict]:
        """Lee metadata del archivo skill.md"""
        if not skill_file.exists():
            return None
        
        try:
            with open(skill_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Extraer YAML frontmatter
            if content.startswith('---'):
                end_yaml = content.find('---', 3)
                if end_yaml != -1:
                    yaml_content = content[3:end_yaml]
                    return self.parse_yaml_frontmatter(yaml_content)
            
            return None
        except Exception:
            return None
    
    def parse_yaml_frontmatter(self, yaml_content: str) -> Dict:
        """Parse simple de YAML frontmatter"""
        metadata = {}
        lines = yaml_content.strip().split('\n')
        
        for line in lines:
            if ':' in line:
                key, value = line.split(':', 1)
                metadata[key.strip()] = value.strip().strip('"')
        
        return metadata
    
    def categorize_skill(self, skill_name: str, metadata: Dict) -> str:
        """Categoriza automáticamente un skill"""
        name = skill_name.lower()
        description = metadata.get('description', '').lower()
        
        # Palabras clave por categoría
        quality_keywords = ['quality', 'check', 'review', 'analyze', 'audit', 'lint']
        enhance_keywords = ['enhance', 'improve', 'better', 'refactor', 'optimize']
        generate_keywords = ['generate', 'create', 'build', 'make', 'produce', 'template']
        migrate_keywords = ['migrate', 'convert', 'transform', 'migrate', 'port']
        
        # Buscar coincidencias
        text_to_check = f"{name} {description}"
        
        if any(keyword in text_to_check for keyword in quality_keywords):
            return "quality"
        elif any(keyword in text_to_check for keyword in enhance_keywords):
            return "enhance"
        elif any(keyword in text_to_check for keyword in generate_keywords):
            return "generate"
        elif any(keyword in text_to_check for keyword in migrate_keywords):
            return "migrate"
        
        # Categoría por defecto basada en nombre
        if 'checker' in name or 'review' in name:
            return "quality"
        elif 'enhancer' in name or 'improve' in name:
            return "enhance"
        elif 'generator' in name or 'create' in name:
            return "generate"
        elif 'migrate' in name or 'convert' in name:
            return "migrate"
        
        return "enhance"  # Default
    
    def update_config_with_discovered_skills(self):
        """Actualiza configuración con skills descubiertos"""
        discovered_skills = self.discover_skills()
        
        # Actualizar cada categoría
        for category_name, category_config in self.config["skill_categories"].items():
            category_skills = []
            
            for skill_name, skill_info in discovered_skills.items():
                if skill_info["category"] == category_name:
                    category_skills.append({
                        "name": skill_name,
                        "description": skill_info["metadata"].get("description", ""),
                        "keywords": self.extract_keywords(skill_info["metadata"])
                    })
            
            category_config["skills"] = category_skills
        
        # Guardar configuración actualizada
        self.save_config()
    
    def extract_keywords(self, metadata: Dict) -> List[str]:
        """Extrae palabras clave del metadata"""
        keywords = []
        description = metadata.get('description', '').lower()
        name = metadata.get('name', '').lower()
        
        # Palabras clave comunes
        common_keywords = [
            'quality', 'check', 'review', 'analyze', 'enhance', 'improve',
            'generate', 'create', 'migrate', 'convert', 'refactor',
            'test', 'docs', 'code', 'architecture', 'pattern'
        ]
        
        text_to_check = f"{name} {description}"
        
        for keyword in common_keywords:
            if keyword in text_to_check:
                keywords.append(keyword)
        
        return keywords
    
    def save_config(self):
        """Guarda configuración actualizada"""
        self.config_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(self.config_path, 'w') as f:
            json.dump(self.config, f, indent=2)
    
    def get_autocomplete_suggestions(self, partial_input: str) -> List[Dict]:
        """Obtiene sugerencias de autocompletado"""
        suggestions = []
        
        # Si es solo @
        if partial_input == "@":
            suggestions.extend([
                {"text": "@skill/", "description": "Tus skills personalizados"},
                {"text": "@code/", "description": "Código nativo Windsurf"},
                {"text": "@file/", "description": "Archivos nativo Windsurf"}
            ])
        
        # Si es @skill/
        elif partial_input == "@skill/":
            for category_name, category_config in self.config["skill_categories"].items():
                suggestions.append({
                    "text": f"@skill/{category_name}/",
                    "description": category_config["description"]
                })
        
        # Si es @skill/category/
        elif partial_input.startswith("@skill/") and partial_input.count("/") == 2:
            category = partial_input.split("/")[1]
            if category in self.config["skill_categories"]:
                for skill in self.config["skill_categories"][category]["skills"]:
                    suggestions.append({
                        "text": f"@skill/{category}/{skill['name']}",
                        "description": skill["description"]
                    })
        
        # Búsqueda por shortcuts
        elif partial_input in self.config["shortcuts"]:
            expanded = self.config["shortcuts"][partial_input]
            suggestions.append({
                "text": expanded,
                "description": f"Shortcut para {expanded}"
            })
        
        return suggestions
    
    def search_skills(self, query: str) -> List[Dict]:
        """Busca skills por palabras clave"""
        results = []
        query_lower = query.lower()
        
        for category_name, category_config in self.config["skill_categories"].items():
            for skill in category_config["skills"]:
                # Buscar en nombre y descripción
                skill_text = f"{skill['name']} {skill['description']}".lower()
                
                if query_lower in skill_text:
                    results.append({
                        "text": f"@skill/{category_name}/{skill['name']}",
                        "description": skill["description"],
                        "category": category_name,
                        "match_score": self.calculate_match_score(query_lower, skill_text)
                    })
        
        # Ordenar por score
        results.sort(key=lambda x: x["match_score"], reverse=True)
        return results
    
    def calculate_match_score(self, query: str, text: str) -> float:
        """Calcula score de coincidencia"""
        if query in text:
            # Coincidencia exacta
            return 1.0
        
        # Coincidencia parcial
        words = query.split()
        matches = sum(1 for word in words if word in text)
        return matches / len(words) if words else 0
    
    def get_context_suggestions(self, code: str, project_type: str = "") -> List[str]:
        """Obtiene sugerencias basadas en el contexto del código"""
        suggestions = []
        code_lower = code.lower()
        
        # Detectar patrones problemáticos
        if "eventsource" not in code_lower and "stream" in code_lower:
            suggestions.append("@skill/quality/smart-checker")
            suggestions.append("@skill/migrate/migration-assistant")
        
        if ".then(.then(" in code_lower or "callback(" in code_lower:
            suggestions.append("@skill/quality/smart-checker")
            suggestions.append("@skill/migrate/migration-assistant")
        
        if "any" in code_lower or ": any" in code_lower:
            suggestions.append("@skill/quality/smart-checker")
        
        # Detectar necesidades
        if "test" not in code_lower and len(code) > 100:
            suggestions.append("@skill/generate/test-generator")
        
        if "documentation" not in code_lower and len(code) > 200:
            suggestions.append("@skill/generate/docs-generator")
        
        # Basado en tipo de proyecto
        if project_type == "react":
            suggestions.append("@skill/enhance/universal-enhancer")
        elif project_type == "fastapi":
            suggestions.append("@skill/enhance/prompt-enhancer")
        
        return list(set(suggestions))  # Eliminar duplicados
    
    def setup_autocomplete(self):
        """Configura el autocompletado inicial"""
        print("Configurando autocompletado de skills...")
        
        # Descubrir skills y actualizar configuración
        self.update_config_with_discovered_skills()
        
        # Mostrar resumen
        total_skills = sum(
            len(category["skills"]) 
            for category in self.config["skill_categories"].values()
        )
        
        print(f"{total_skills} skills descubiertos y organizados")
        print(f"{len(self.config['skill_categories'])} categorias creadas")
        print(f"{len(self.config['shortcuts'])} atajos configurados")
        
        print("\nAtajos disponibles:")
        for shortcut, expansion in self.config["shortcuts"].items():
            print(f"  {shortcut} -> {expansion}")
        
        print("\nUsa @skill/ para ver tus skills organizados")

# Ejemplo de uso
if __name__ == "__main__":
    manager = SkillAutocompleteManager()
    manager.setup_autocomplete()
    
    # Probar sugerencias
    print("\nPrueba de autocompletado:")
    suggestions = manager.get_autocomplete_suggestions("@skill/")
    for suggestion in suggestions[:5]:
        print(f"  {suggestion['text']} - {suggestion['description']}")
