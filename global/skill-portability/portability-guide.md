---
name: skill-portability-guide
description: Guía para llevar tus skills de Windsurf a cualquier PC y proyecto
---

# 🌍 Guía de Portabilidad de Skills - Lleva tus Skills a Cualquier Lugar

## 🎯 Objetivo

Tener tus skills de Windsurf disponibles en CUALQUIER PC con CUALQUIER proyecto, sin empezar de cero.

## 📁 Estructura de Skills Portables

```
.windsurf/skills/
├── global/                    # ← Skills universales (lleva a TODAS tus PCs)
│   ├── prompt-enhancer/
│   ├── universal-prompt-enhancer/
│   ├── code-quality-checker/
│   ├── skill-autocomplete/
│   └── [skills universales futuros]
├── project-specific/          # ← Skills por proyecto (copia según necesites)
│   ├── rag-factory-architecture/
│   ├── react-ecommerce-patterns/
│   └── [otros proyectos]
└── templates/                  # ← Plantillas para nuevos proyectos
    ├── python-fastapi/
    ├── react-nextjs/
    └── [stack templates]
```

## 🚀 Método 1: Sync con GitHub (Recomendado)

### Paso 1: Crear Repositorio de Skills
```bash
# En tu PC principal
mkdir windsurf-skills
cd windsurf-skills

# Copiar skills globales
cp -r ~/.windsurf/skills/global ./global/

# Crear README
echo "# Windsurf Skills Collection" > README.md
echo "Skills universales para Windsurf" >> README.md

# Inicializar repo
git init
git add .
git commit -m "Initial skills collection"
git remote add origin https://github.com/tu-usuario/windsurf-skills.git
git push -u origin main
```

### Paso 2: Script de Instalación Automática
```bash
# install-skills.sh
#!/bin/bash

echo "Instalando Windsurf Skills..."

# Crear directorio
mkdir -p ~/.windsurf/skills

# Clonar repositorio
git clone https://github.com/tu-usuario/windsurf-skills.git ~/.windsurf/skills/temp

# Mover solo los globales
cp -r ~/.windsurf/skills/temp/global ~/.windsurf/skills/global

# Limpiar
rm -rf ~/.windsurf/skills/temp

echo "Skills instalados correctamente!"
echo "Usa @skill/ para ver tus skills organizados"
```

### Paso 3: En CUALQUIER PC Nueva
```bash
# Ejecutar instalación
curl -sSL https://raw.githubusercontent.com/tu-usuario/windsurf-skills/main/install-skills.sh | bash

# O manualmente:
git clone https://github.com/tu-usuario/windsurf-skills.git temp
cp -r temp/global ~/.windsurf/skills/global
rm -rf temp
```

## 🔄 Método 2: USB Drive / Cloud Sync

### Estructura Portable
```
# En tu USB/Drive
windsurf-skills/
├── global/                    # Skills universales
├── install.bat               # Script Windows
├── install.sh                # Script Linux/Mac
└── README.md                 # Instrucciones
```

### Script Windows (install.bat)
```batch
@echo off
echo Instalando Windsurf Skills...

REM Crear directorio
if not exist "%USERPROFILE%\.windsurf\skills" mkdir "%USERPROFILE%\.windsurf\skills"

REM Copiar skills
xcopy /E /I "global" "%USERPROFILE%\.windsurf\skills\global"

echo Skills instalados correctamente!
echo Usa @skill/ para ver tus skills organizados
pause
```

### Script Linux/Mac (install.sh)
```bash
#!/bin/bash
echo "Instalando Windsurf Skills..."

# Crear directorio
mkdir -p "$HOME/.windsurf/skills"

# Copiar skills
cp -r global "$HOME/.windsurf/skills/global"

echo "Skills instalados correctamente!"
echo "Usa @skill/ para ver tus skills organizados"
```

## 🎯 Método 3: Paquete NPM Universal

### Crear Paquete
```json
// package.json
{
  "name": "windsurf-universal-skills",
  "version": "1.0.0",
  "description": "Skills universales para Windsurf",
  "scripts": {
    "install": "node install.js"
  },
  "files": [
    "skills/"
  ]
}
```

### Script de Instalación
```javascript
// install.js
const fs = require('fs');
const path = require('path');
const os = require('os');

const homeDir = os.homedir();
const windsurfDir = path.join(homeDir, '.windsurf', 'skills');

// Crear directorio
if (!fs.existsSync(windsurfDir)) {
    fs.mkdirSync(windsurfDir, { recursive: true });
}

// Copiar skills
const sourceDir = path.join(__dirname, 'skills', 'global');
const targetDir = path.join(windsurfDir, 'global');

if (fs.existsSync(sourceDir)) {
    copyRecursiveSync(sourceDir, targetDir);
    console.log('✅ Skills instalados correctamente!');
    console.log('Usa @skill/ para ver tus skills organizados');
}

function copyRecursiveSync(src, dest) {
    const exists = fs.existsSync(src);
    const stats = exists && fs.statSync(src);
    const isDirectory = exists && stats.isDirectory();
    
    if (isDirectory) {
        if (!fs.existsSync(dest)) {
            fs.mkdirSync(dest, { recursive: true });
        }
        fs.readdirSync(src).forEach(childItemName => {
            copyRecursiveSync(
                path.join(src, childItemName),
                path.join(dest, childItemName)
            );
        });
    } else {
        fs.copyFileSync(src, dest);
    }
}
```

### Instalación en Cualquier PC
```bash
npm install -g windsurf-universal-skills
# o
npx windsurf-universal-skills install
```

## 🌟 Método 4: Windsurf Extension (Futuro)

### Estructura de Extension
```
windsurf-extension/
├── package.json
├── extension.js
├── skills/
│   └── global/
└── README.md
```

### Manifest de Extension
```json
{
  "name": "universal-windsurf-skills",
  "version": "1.0.0",
  "description": "Skills universales para Windsurf",
  "windsurf": {
    "skills": "./skills/global",
    "autocomplete": "./skills/global/skill-autocomplete"
  }
}
```

## 🔄 Sincronización Automática

### Script de Sync
```bash
# sync-skills.sh
#!/bin/bash

echo "Sincronizando Windsurf Skills..."

# Directorios
LOCAL_SKILLS="$HOME/.windsurf/skills/global"
REMOTE_REPO="https://github.com/tu-usuario/windsurf-skills.git"
TEMP_DIR="/tmp/windsurf-skills-sync"

# Clonar último versión
git clone "$REMOTE_REPO" "$TEMP_DIR"

# Backup local
if [ -d "$LOCAL_SKILLS" ]; then
    cp -r "$LOCAL_SKILLS" "$LOCAL_SKILLS.backup.$(date +%Y%m%d)"
fi

# Actualizar local
cp -r "$TEMP_DIR/global" "$LOCAL_SKILLS"

# Limpiar
rm -rf "$TEMP_DIR"

echo "Skills sincronizados correctamente!"
```

### Configurar Cron/Task Scheduler
```bash
# Linux/Mac (crontab -e)
0 9 * * * /path/to/sync-skills.sh

# Windows (Task Scheduler)
# Programar sync-skills.bat para ejecutar diariamente
```

## 🎯 Uso en Nuevos Proyectos

### Detección Automática de Stack
```python
# auto-detect-stack.py
def detect_project_stack(project_path):
    """Detecta automáticamente el stack del proyecto"""
    
    indicators = {
        "react": ["package.json", "react", "jsx"],
        "vue": ["package.json", "vue", "vue.js"],
        "fastapi": ["fastapi", "pydantic", "main.py"],
        "django": ["django", "settings.py"],
        "express": ["express", "npm", "app.js"],
        "spring": ["spring-boot", "java", "pom.xml"]
    }
    
    project_files = scan_project_files(project_path)
    detected_stacks = []
    
    for stack, patterns in indicators.items():
        if any(pattern in project_files for pattern in patterns):
            detected_stacks.append(stack)
    
    return detected_stacks

def suggest_skills_for_stack(stacks):
    """Sugiere skills según el stack detectado"""
    
    suggestions = {
        "react": ["@ue", "@tg", "@qc"],
        "fastapi": ["@pe", "@tg", "@qc"],
        "vue": ["@ue", "@tg", "@qc"],
        "django": ["@pe", "@tg", "@qc"],
        "express": ["@ue", "@tg", "@qc"],
        "spring": ["@ue", "@tg", "@qc"]
    }
    
    recommended = []
    for stack in stacks:
        recommended.extend(suggestions.get(stack, []))
    
    return list(set(recommended))
```

### Integración con Windsurf
```python
# En el autocompletado
def get_context_suggestions(code: str, project_path: str) -> List[str]:
    # Detectar stack
    stacks = detect_project_stack(project_path)
    
    # Sugerir skills específicos
    return suggest_skills_for_stack(stacks)
```

## 📋 Checklist de Portabilidad

### ✅ Antes de Moverte
- [ ] Backup de skills actuales
- [ ] Testear todos los skills
- [ ] Documentar dependencias
- [ ] Crear scripts de instalación

### ✅ Al Llegar a Nueva PC
- [ ] Instalar Windsurf
- [ ] Ejecutar script de instalación
- [ ] Verificar autocompletado
- [ ] Probar skills principales

### ✅ Mantenimiento
- [ ] Sync regular con GitHub
- [ ] Actualizar skills cuando sea necesario
- [ ] Documentar nuevos skills
- [ ] Testear compatibilidad

## 🚀 Flujo Completo

### En PC Principal
```bash
# 1. Crear repo de skills
git clone https://github.com/tu-usuario/windsurf-skills.git
cp -r ~/.windsurf/skills/global windsurf-skills/global
git add . && git commit && git push

# 2. Crear script de instalación
echo "curl -sSL https://raw.githubusercontent.com/tu-usuario/windsurf-skills/main/install.sh | bash" > install.sh
```

### En PC Nueva
```bash
# 1. Instalar Windsurf
# 2. Instalar skills
curl -sSL https://github.com/tu-usuario/windsurf-skills/raw/main/install.sh | bash

# 3. Probar
@skill/quality/smart-checker "revisa este código"
```

### En Nuevo Proyecto
```bash
# Los skills se adaptan automáticamente
@universal-prompt-enhancer "crear API REST"
# Detecta el stack y sugiere mejores prácticas
```

---

**Con esto, tus skills estarán disponibles en CUALQUIER PC con CUALQUIER proyecto, siempre listos para usar.**
