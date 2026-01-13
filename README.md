# Windsurf Universal Skills

Collection of universal skills for Windsurf AI that work across any project and framework.

## 🚀 Skills Available

### Quality & Analysis
- **@skill/quality/smart-checker** - Detects problematic patterns and suggests better alternatives

### Enhancement & Improvement  
- **@skill/enhance/prompt-enhancer** - Improves simple prompts into detailed instructions
- **@skill/enhance/universal-enhancer** - Universal prompt enhancer for any framework

### Code Generation
- **@skill/generate/test-generator** - Generates unit and integration tests
- **@skill/generate/docs-generator** - Creates documentation automatically

### Project Setup
- **@skill/project-initializer** - Creates new projects with best practices
- **@skill/api-designer** - Designs RESTful APIs with OpenAPI documentation

### Multi-Language Development
- **@skill/multi-language-dev** - Adds English/Spanish/French support to any project

## 📦 Installation

### Windows (PowerShell)
```powershell
powershell -Command "iwr -Uri https://raw.githubusercontent.com/rogelioGuerrero/windsurf-skills/main/install.ps1 | iex"
```

### Linux/Mac
```bash
curl -sSL https://raw.githubusercontent.com/rogelioGuerrero/windsurf-skills/main/install.sh | bash
```

### Manual
```bash
git clone https://github.com/rogelioGuerrero/windsurf-skills.git temp
cp -r temp/global ~/.windsurf/skills/global
rm -rf temp
```

## 🎯 Usage

### Organized Categories
```
@skill/quality/     - Code quality and analysis
@skill/enhance/     - Prompt enhancement and improvement
@skill/generate/    - Code generation utilities
@skill/migrate/     - Migration and refactoring tools
```

### Quick Shortcuts
```
@qc - Smart Quality Checker
@pe - Prompt Enhancer (project-specific)
@ue - Universal Enhancer (any project)
@tg - Test Generator
@ma - Migration Assistant
```

### Examples
```bash
# Quality checking
@qc "review this React component"

# Prompt enhancement
@ue "create login form with validation"

# Project initialization
@project-initializer "create React TypeScript project"

# API design
@api-designer "create user management API"

# Multi-language support
@multi-language-dev "add i18n to this project"
```

## 🔧 Features

- **Universal**: Works with any framework (React, Vue, FastAPI, Django, etc.)
- **Smart Detection**: Automatically detects project stack and adapts
- **Best Practices**: Follows industry standards and patterns
- **Portable**: Easy installation on any machine
- **Organized**: Categorized skills with autocomplete support

## 🌟 Benefits

- **Faster Development**: Get high-quality code suggestions instantly
- **Consistency**: Maintain standards across projects
- **Learning**: Learn best practices through AI assistance
- **Productivity**: Reduce repetitive tasks and boilerplate

## 🔄 Updates

Skills are regularly updated with new patterns, frameworks, and best practices.

## 🤝 Contributing

Feel free to contribute new skills or improvements!

## 📄 License

MIT License - Feel free to use these skills in any project.
