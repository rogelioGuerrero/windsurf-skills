---
name: multi-language-dev
description: Desarrollo multi-idioma automático - English, Spanish, French para todos los proyectos
---

# 🌍 Multi-Language Development Skill

## 🎯 Objetivo

Crear automáticamente proyectos y código con soporte para **English, Spanish, French** - facilitando desarrollo internacional desde el inicio.

## 🌟 Características

### 1. Detección Automática de Idiomas
```python
def detect_project_languages(project_path: str) -> List[str]:
    """Detecta idiomas requeridos por el proyecto"""
    
    language_indicators = {
        "english": ["en", "english", "EN", "eng"],
        "spanish": ["es", "spanish", "ES", "spa", "español"],
        "french": ["fr", "french", "FR", "fra", "français"]
    }
    
    # Detectar desde configuración
    config_files = ["package.json", "settings.py", ".env", "i18n.json"]
    
    # Detectar desde comentarios/código
    code_content = scan_project_code(project_path)
    
    detected_languages = []
    
    for lang, indicators in language_indicators.items():
        if any(indicator.lower() in code_content.lower() for indicator in indicators):
            detected_languages.append(lang)
    
    # Default: siempre incluir inglés
    if "english" not in detected_languages:
        detected_languages.append("english")
    
    return detected_languages
```

### 2. Generación de Estructura Multi-Idioma

#### Frontend (React/Next.js)
```typescript
// types/i18n-types.ts
export interface TranslationKeys {
  // Common
  welcome: string;
  login: string;
  logout: string;
  save: string;
  cancel: string;
  delete: string;
  edit: string;
  
  // Navigation
  home: string;
  dashboard: string;
  settings: string;
  profile: string;
  
  // Errors
  error_required: string;
  error_network: string;
  error_server: string;
  
  // Success
  success_saved: string;
  success_updated: string;
  success_deleted: string;
}

// lib/i18n-config.ts
export const i18nConfig = {
  defaultLocale: 'en',
  locales: ['en', 'es', 'fr'],
  namespaces: ['common', 'navigation', 'errors', 'success']
};

// lib/i18n.ts
import { i18nConfig } from './i18n-config';

export function getTranslation(locale: string, namespace: string, key: string): string {
  // Implementación de traducción
  return translations[locale]?.[namespace]?.[key] || key;
}
```

#### Backend (FastAPI/Python)
```python
# i18n/translations.py
from typing import Dict
from enum import Enum

class Language(Enum):
    ENGLISH = "en"
    SPANISH = "es" 
    FRENCH = "fr"

class TranslationManager:
    def __init__(self):
        self.translations = {
            Language.ENGLISH: {
                "common": {
                    "welcome": "Welcome",
                    "login": "Login",
                    "logout": "Logout",
                    "save": "Save",
                    "cancel": "Cancel",
                    "delete": "Delete",
                    "edit": "Edit"
                },
                "navigation": {
                    "home": "Home",
                    "dashboard": "Dashboard", 
                    "settings": "Settings",
                    "profile": "Profile"
                },
                "errors": {
                    "required": "This field is required",
                    "network": "Network error occurred",
                    "server": "Server error occurred"
                },
                "success": {
                    "saved": "Saved successfully",
                    "updated": "Updated successfully", 
                    "deleted": "Deleted successfully"
                }
            },
            Language.SPANISH: {
                "common": {
                    "welcome": "Bienvenido",
                    "login": "Iniciar sesión",
                    "logout": "Cerrar sesión",
                    "save": "Guardar",
                    "cancel": "Cancelar",
                    "delete": "Eliminar",
                    "edit": "Editar"
                },
                "navigation": {
                    "home": "Inicio",
                    "dashboard": "Panel",
                    "settings": "Configuración",
                    "profile": "Perfil"
                },
                "errors": {
                    "required": "Este campo es requerido",
                    "network": "Ocurrió un error de red",
                    "server": "Ocurrió un error del servidor"
                },
                "success": {
                    "saved": "Guardado exitosamente",
                    "updated": "Actualizado exitosamente",
                    "deleted": "Eliminado exitosamente"
                }
            },
            Language.FRENCH: {
                "common": {
                    "welcome": "Bienvenue",
                    "login": "Connexion",
                    "logout": "Déconnexion",
                    "save": "Enregistrer",
                    "cancel": "Annuler",
                    "delete": "Supprimer",
                    "edit": "Modifier"
                },
                "navigation": {
                    "home": "Accueil",
                    "dashboard": "Tableau de bord",
                    "settings": "Paramètres",
                    "profile": "Profil"
                },
                "errors": {
                    "required": "Ce champ est requis",
                    "network": "Erreur réseau survenue",
                    "server": "Erreur serveur survenue"
                },
                "success": {
                    "saved": "Enregistré avec succès",
                    "updated": "Mis à jour avec succès",
                    "deleted": "Supprimé avec succès"
                }
            }
        }
    
    def get_translation(self, language: Language, namespace: str, key: str) -> str:
        return self.translations.get(language, {}).get(namespace, {}).get(key, key)
    
    def get_all_translations(self, language: Language) -> Dict:
        return self.translations.get(language, {})

# middleware/i18n.py
from fastapi import Request, HTTPException
from starlette.middleware.base import BaseHTTPMiddleware

class I18nMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # Detectar idioma del header Accept-Language
        accept_language = request.headers.get("accept-language", "en")
        
        # Parse Accept-Language header
        preferred_lang = self.parse_accept_language(accept_language)
        
        # Agregar al request state
        request.state.language = preferred_lang
        
        response = await call_next(request)
        return response
    
    def parse_accept_language(self, header: str) -> str:
        # Simple parsing - en producción usar librería especializada
        languages = header.split(",")
        for lang in languages:
            lang_code = lang.split(";")[0].strip().lower()
            if lang_code.startswith("en"):
                return "en"
            elif lang_code.startswith("es"):
                return "es"
            elif lang_code.startswith("fr"):
                return "fr"
        
        return "en"  # Default
```

### 3. Componentes UI Multi-Idioma

#### React Component
```typescript
// components/LanguageSelector.tsx
"use client";

import { useState } from "react";
import { useRouter, usePathname } from "next/navigation";

const languages = [
  { code: "en", name: "English", flag: "🇺🇸" },
  { code: "es", name: "Español", flag: "🇪🇸" },
  { code: "fr", name: "Français", flag: "🇫🇷" }
];

export function LanguageSelector() {
  const [currentLang, setCurrentLang] = useState("en");
  const router = useRouter();
  const pathname = usePathname();

  const changeLanguage = (langCode: string) => {
    // Cambiar idioma en la URL
    const newPath = pathname.replace(/^\/[^\/]+/, `/${langCode}`);
    router.push(newPath);
    setCurrentLang(langCode);
    
    // Guardar preferencia
    localStorage.setItem("preferred-language", langCode);
  };

  return (
    <div className="flex items-center space-x-2">
      <span className="text-sm text-muted-foreground">Language:</span>
      <select 
        value={currentLang} 
        onChange={(e) => changeLanguage(e.target.value)}
        className="text-sm border rounded px-2 py-1"
      >
        {languages.map((lang) => (
          <option key={lang.code} value={lang.code}>
            {lang.flag} {lang.name}
          </option>
        ))}
      </select>
    </div>
  );
}

// hooks/useTranslation.ts
import { useTranslations } from 'next-intl';

export function useTranslation(namespace: string = 'common') {
  const t = useTranslations(namespace);
  
  return {
    t,
    // Helper functions
    required: (field: string) => t('error_required', { field }),
    success: (action: string) => t(`success_${action}`),
    error: (type: string) => t(`error_${type}`)
  };
}
```

#### Vue Component
```vue
<!-- components/LanguageSelector.vue -->
<template>
  <div class="language-selector">
    <select v-model="currentLanguage" @change="changeLanguage">
      <option v-for="lang in languages" :key="lang.code" :value="lang.code">
        {{ lang.flag }} {{ lang.name }}
      </option>
    </select>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const currentLanguage = ref('en')

const languages = [
  { code: 'en', name: 'English', flag: '🇺🇸' },
  { code: 'es', name: 'Español', flag: '🇪🇸' },
  { code: 'fr', name: 'Français', flag: '🇫🇷' }
]

const changeLanguage = (langCode) => {
  currentLanguage.value = langCode
  localStorage.setItem('preferred-language', langCode)
  
  // Actualizar ruta
  const currentPath = router.currentRoute.value.path
  const newPath = currentPath.replace(/^\/[^\/]+/, `/${langCode}`)
  router.push(newPath)
}

onMounted(() => {
  const saved = localStorage.getItem('preferred-language')
  if (saved) currentLanguage.value = saved
})
</script>
```

### 4. API Endpoints Multi-Idioma

#### FastAPI Endpoints
```python
# endpoints/i18n.py
from fastapi import APIRouter, Depends, HTTPException
from typing import Dict, Optional

router = APIRouter(prefix="/i18n", tags=["i18n"])

@router.get("/translations/{language}")
async def get_translations(
    language: str,
    namespace: Optional[str] = None
) -> Dict:
    """Obtener traducciones para un idioma específico"""
    
    try:
        lang_enum = Language(language.lower())
        manager = TranslationManager()
        
        if namespace:
            return {namespace: manager.get_translation(lang_enum, namespace, "all")}
        else:
            return manager.get_all_translations(lang_enum)
            
    except ValueError:
        raise HTTPException(status_code=400, detail="Unsupported language")

@router.get("/supported-languages")
async def get_supported_languages() -> Dict:
    """Obtener lista de idiomas soportados"""
    
    return {
        "languages": [
            {"code": "en", "name": "English", "native_name": "English"},
            {"code": "es", "name": "Spanish", "native_name": "Español"},
            {"code": "fr", "name": "French", "native_name": "Français"}
        ],
        "default": "en"
    }

# endpoints/localized.py
from fastapi import APIRouter, Depends, Request
from i18n import TranslationManager, Language

router = APIRouter()

@router.get("/localized-message")
async def get_localized_message(
    key: str,
    namespace: str = "common",
    request: Request = None
) -> Dict:
    """Obtener mensaje localizado según idioma del request"""
    
    language = getattr(request.state, 'language', 'en')
    lang_enum = Language(language)
    
    manager = TranslationManager()
    translation = manager.get_translation(lang_enum, namespace, key)
    
    return {
        "key": key,
        "namespace": namespace,
        "language": language,
        "translation": translation
    }
```

### 5. Database Schema Multi-Idioma

#### SQLAlchemy Models
```python
# models/i18n.py
from sqlalchemy import Column, String, Text, ForeignKey
from sqlalchemy.orm import relationship
from .base import Base

class Translation(Base):
    __tablename__ = "translations"
    
    id = Column(String, primary_key=True)
    language = Column(String(2), nullable=False)  # en, es, fr
    namespace = Column(String(50), nullable=False)
    key = Column(String(100), nullable=False)
    value = Column(Text, nullable=False)
    
    # Relationships
    project_id = Column(String, ForeignKey("projects.id"))
    project = relationship("Project", back_populates="translations")
    
    __table_args__ = (
        Index('idx_translation_key', 'language', 'namespace', 'key'),
        Index('idx_translation_project', 'project_id'),
    )

class Project(Base):
    __tablename__ = "projects"
    
    id = Column(String, primary_key=True)
    name = Column(String(100), nullable=False)
    default_language = Column(String(2), default="en")
    supported_languages = Column(Text)  # JSON: ["en", "es", "fr"]
    
    # Relationships
    translations = relationship("Translation", back_populates="project")
```

### 6. Testing Multi-Idioma

#### Test Files
```python
# tests/test_i18n.py
import pytest
from i18n import TranslationManager, Language

class TestTranslationManager:
    def setup_method(self):
        self.manager = TranslationManager()
    
    def test_english_translation(self):
        result = self.manager.get_translation(Language.ENGLISH, "common", "welcome")
        assert result == "Welcome"
    
    def test_spanish_translation(self):
        result = self.manager.get_translation(Language.SPANISH, "common", "welcome")
        assert result == "Bienvenido"
    
    def test_french_translation(self):
        result = self.manager.get_translation(Language.FRENCH, "common", "welcome")
        assert result == "Bienvenue"
    
    def test_missing_translation_fallback(self):
        result = self.manager.get_translation(Language.ENGLISH, "common", "nonexistent")
        assert result == "nonexistent"  # Fallback to key

# tests/test_i18n_api.py
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_get_translations():
    response = client.get("/i18n/translations/en")
    assert response.status_code == 200
    data = response.json()
    assert "common" in data
    assert data["common"]["welcome"] == "Welcome"

def test_get_spanish_translations():
    response = client.get("/i18n/translations/es")
    assert response.status_code == 200
    data = response.json()
    assert data["common"]["welcome"] == "Bienvenido"

def test_unsupported_language():
    response = client.get("/i18n/translations/de")
    assert response.status_code == 400
```

## 🚀 Uso del Skill

### Para Nuevo Proyecto
```
@multi-language-dev "crear proyecto React con soporte multi-idioma"
```

**Genera automáticamente:**
- Estructura de carpetas i18n/
- Componentes LanguageSelector
- Hooks de traducción
- Configuración de routing
- Archivos de traducción iniciales

### Para Proyecto Existente
```
@multi-language-dev "agregar soporte multi-idioma a este proyecto FastAPI"
```

**Agrega automáticamente:**
- Middleware de detección de idioma
- Endpoints de traducción
- Models de base de datos
- Tests de i18n

### Para Componente Específico
```
@multi-language-dev "crear formulario de login multi-idioma"
```

**Genera:**
- Formulario con traducciones
- Validación localizada
- Mensajes de error en 3 idiomas

## 🎯 Beneficios

### Para Desarrollo
- ✅ **Soporte internacional desde día 1**
- ✅ **Consistencia** en traducciones
- ✅ **Escalabilidad** a más idiomas
- ✅ **Testing** automático de i18n

### Para Usuarios
- ✅ **Experiencia localizada**
- ✅ **Cambios de idioma instantáneos**
- ✅ **Contenido culturalmente apropiado**

### Para Negocio
- ✅ **Mercado global** desde el inicio
- ✅ **Fácil expansión** a nuevos países
- ✅ **SEO multi-idioma** mejorado

---

**Con este skill, todos tus proyectos tendrán soporte profesional para English, Spanish, French automáticamente.**
