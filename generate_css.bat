@echo off
echo Generating CSS file with autocompletion suggestions...
echo.

REM Try different Python commands
python css_generator.py sample.html --generate-snippets
if %errorlevel% neq 0 (
    py css_generator.py sample.html --generate-snippets
    if %errorlevel% neq 0 (
        python3 css_generator.py sample.html --generate-snippets
        if %errorlevel% neq 0 (
            echo Python not found. Please install Python or add it to PATH.
            echo.
            echo You can also run the script manually:
            echo python css_generator.py sample.html --generate-snippets
            pause
            exit /b 1
        )
    )
)

echo.
echo CSS generation completed!
echo Files created:
echo - styles.css (CSS file with all classes and IDs)
echo - css-snippets.json (VS Code snippets for autocompletion)
echo.
echo To use VS Code snippets:
echo 1. Open Command Palette (Ctrl+Shift+P)
echo 2. Type 'Preferences: Configure User Snippets'
echo 3. Select 'css.json'
echo 4. Copy the content from css-snippets.json
echo.
pause
