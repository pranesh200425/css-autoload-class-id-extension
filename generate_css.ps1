# PowerShell script to generate CSS with autocompletion suggestions

Write-Host "Generating CSS file with autocompletion suggestions..." -ForegroundColor Green
Write-Host ""

# Try to find Python
$pythonCommands = @("python", "py", "python3")

$pythonFound = $false
foreach ($cmd in $pythonCommands) {
    try {
        $null = Get-Command $cmd -ErrorAction Stop
        Write-Host "Found Python: $cmd" -ForegroundColor Yellow
        
        # Run the CSS generator
        & $cmd css_generator.py sample.html --generate-snippets
        
        if ($LASTEXITCODE -eq 0) {
            $pythonFound = $true
            break
        }
    }
    catch {
        Write-Host "Command '$cmd' not found" -ForegroundColor Red
    }
}

if (-not $pythonFound) {
    Write-Host "Python not found. Please install Python or add it to PATH." -ForegroundColor Red
    Write-Host ""
    Write-Host "You can also run the script manually:" -ForegroundColor Yellow
    Write-Host "python css_generator.py sample.html --generate-snippets" -ForegroundColor Cyan
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""
Write-Host "CSS generation completed!" -ForegroundColor Green
Write-Host "Files created:" -ForegroundColor Yellow
Write-Host "- styles.css (CSS file with all classes and IDs)" -ForegroundColor White
Write-Host "- css-snippets.json (VS Code snippets for autocompletion)" -ForegroundColor White
Write-Host ""
Write-Host "To use VS Code snippets:" -ForegroundColor Cyan
Write-Host "1. Open Command Palette (Ctrl+Shift+P)" -ForegroundColor White
Write-Host "2. Type 'Preferences: Configure User Snippets'" -ForegroundColor White
Write-Host "3. Select 'css.json'" -ForegroundColor White
Write-Host "4. Copy the content from css-snippets.json" -ForegroundColor White
Write-Host ""
Read-Host "Press Enter to exit"
