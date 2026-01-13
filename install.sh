#!/bin/bash

echo "Installing Windsurf Universal Skills..."

# Create .windsurf directory if it doesn't exist
WINDSURF_DIR="$HOME/.windsurf/skills"
mkdir -p "$WINDSURF_DIR"

# Download and extract skills
TEMP_DIR="temp-skills"
echo "Downloading skills from GitHub..."

if git clone https://github.com/rogelioGuerrero/windsurf-skills.git "$TEMP_DIR"; then
    # Copy global skills to correct location
    if [ -d "$TEMP_DIR/global" ]; then
        cp -r "$TEMP_DIR/global" "$WINDSURF_DIR/global"
        echo "Skills copied successfully!"
    else
        echo "Warning: global skills directory not found"
    fi
    
    # Cleanup
    rm -rf "$TEMP_DIR"
    
    echo ""
    echo "✅ Installation completed successfully!"
    echo "Use @skill/ to see your organized skills"
    echo ""
    echo "Available shortcuts:"
    echo "  @qc - Smart Quality Checker"
    echo "  @pe - Prompt Enhancer"
    echo "  @ue - Universal Enhancer"
    echo "  @tg - Test Generator"
    echo "  @ma - Migration Assistant"
    
else
    echo "❌ Error during installation"
    echo "You can try manual installation:"
    echo "git clone https://github.com/rogelioGuerrero/windsurf-skills.git temp"
    echo "cp -r temp/global ~/.windsurf/skills/global"
    echo "rm -rf temp"
fi

echo ""
echo "Happy coding with Windsurf! 🚀"
