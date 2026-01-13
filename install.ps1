# Windsurf Universal Skills - Windows Installation Script

Write-Host "Installing Windsurf Universal Skills..." -ForegroundColor Green

# Create .windsurf directory if it doesn't exist
$windsurfDir = "$env:USERPROFILE\.windsurf\skills"
if (-not (Test-Path $windsurfDir)) {
    New-Item -Path $windsurfDir -ItemType Directory -Force
    Write-Host "Created .windsurf/skills directory" -ForegroundColor Yellow
}

# Download and extract skills
$tempDir = "temp-skills"
Write-Host "Downloading skills from GitHub..." -ForegroundColor Yellow

try {
    git clone https://github.com/rogelioGuerrero/windsurf-skills.git $tempDir
    
    # Copy global skills to correct location
    $sourceGlobal = Join-Path $tempDir "global"
    $targetGlobal = Join-Path $windsurfDir "global"
    
    if (Test-Path $sourceGlobal) {
        Copy-Item -Path $sourceGlobal -Destination $targetGlobal -Recurse -Force
        Write-Host "Skills copied successfully!" -ForegroundColor Green
    } else {
        Write-Host "Warning: global skills directory not found" -ForegroundColor Yellow
    }
    
    # Cleanup
    Remove-Item -Path $tempDir -Recurse -Force
    
    Write-Host ""
    Write-Host "✅ Installation completed successfully!" -ForegroundColor Green
    Write-Host "Use @skill/ to see your organized skills" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Available shortcuts:" -ForegroundColor Yellow
    Write-Host "  @qc - Smart Quality Checker" -ForegroundColor White
    Write-Host "  @pe - Prompt Enhancer" -ForegroundColor White
    Write-Host "  @ue - Universal Enhancer" -ForegroundColor White
    Write-Host "  @tg - Test Generator" -ForegroundColor White
    Write-Host "  @ma - Migration Assistant" -ForegroundColor White
    
} catch {
    Write-Host "❌ Error during installation: $_" -ForegroundColor Red
    Write-Host "You can try manual installation:" -ForegroundColor Yellow
    Write-Host "git clone https://github.com/rogelioGuerrero/windsurf-skills.git temp" -ForegroundColor White
    Write-Host "Copy temp/global to ~/.windsurf/skills/global" -ForegroundColor White
    Write-Host "Remove temp directory" -ForegroundColor White
}

Write-Host ""
Write-Host "Happy coding with Windsurf! 🚀" -ForegroundColor Green
