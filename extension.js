const vscode = require('vscode');
const path = require('path');
const fs = require('fs');

/**
 * CSS Generator Extension
 * Generates CSS files and VS Code snippets from HTML classes and IDs
 */
function activate(context) {
    console.log('CSS Class & ID Generator extension is now active!');

    // Register commands
    let generateCSS = vscode.commands.registerCommand('css-generator.generateCSS', async (uri) => {
        await generateCSSFromHTML(uri);
    });

    let generateSnippets = vscode.commands.registerCommand('css-generator.generateSnippets', async () => {
        await generateSnippetsFromCurrentHTML();
    });

    let installSnippets = vscode.commands.registerCommand('css-generator.installSnippets', async () => {
        await installSnippetsToVSCode();
    });

    context.subscriptions.push(generateCSS, generateSnippets, installSnippets);
}

/**
 * Generate CSS from HTML file
 */
async function generateCSSFromHTML(uri) {
    try {
        // Get the HTML file path
        const htmlFilePath = uri ? uri.fsPath : await getActiveHTMLFile();
        if (!htmlFilePath) {
            vscode.window.showErrorMessage('No HTML file selected or active');
            return;
        }

        // Get configuration
        const config = vscode.workspace.getConfiguration('cssGenerator');
        const outputCSS = config.get('outputCSS', 'styles.css');
        const generateSnippets = config.get('generateSnippets', true);
        const installSnippets = config.get('installSnippets', true);

        // Read HTML content
        const htmlContent = fs.readFileSync(htmlFilePath, 'utf8');
        
        // Extract classes and IDs
        const { classesSet, idsSet } = extractClassesAndIds(htmlContent);
        
        // Generate CSS content
        const cssContent = generateCSSContent(classesSet, idsSet, path.basename(htmlFilePath));
        
        // Write CSS file
        const cssFilePath = path.join(path.dirname(htmlFilePath), outputCSS);
        fs.writeFileSync(cssFilePath, cssContent);
        
        // Show success message
        vscode.window.showInformationMessage(
            `CSS generated successfully! Found ${classesSet.size} classes and ${idsSet.size} IDs.`
        );

        // Generate snippets if enabled
        if (generateSnippets) {
            const snippetsContent = generateVSCodeSnippets(classesSet, idsSet);
            const snippetsPath = path.join(path.dirname(htmlFilePath), 'css-snippets.json');
            fs.writeFileSync(snippetsPath, snippetsContent);
            
            // Install snippets if enabled
            if (installSnippets) {
                await installSnippetsToVSCode(snippetsPath);
            }
        }

        // Open the generated CSS file
        const cssUri = vscode.Uri.file(cssFilePath);
        await vscode.window.showTextDocument(cssUri);

    } catch (error) {
        vscode.window.showErrorMessage(`Error generating CSS: ${error.message}`);
    }
}

/**
 * Generate snippets from current HTML file
 */
async function generateSnippetsFromCurrentHTML() {
    try {
        const htmlFilePath = await getActiveHTMLFile();
        if (!htmlFilePath) {
            vscode.window.showErrorMessage('No HTML file is currently active');
            return;
        }

        const htmlContent = fs.readFileSync(htmlFilePath, 'utf8');
        const { classesSet, idsSet } = extractClassesAndIds(htmlContent);
        const snippetsContent = generateVSCodeSnippets(classesSet, idsSet);
        
        const snippetsPath = path.join(path.dirname(htmlFilePath), 'css-snippets.json');
        fs.writeFileSync(snippetsPath, snippetsContent);
        
        vscode.window.showInformationMessage(
            `Snippets generated successfully! Found ${classesSet.size} classes and ${idsSet.size} IDs.`
        );

    } catch (error) {
        vscode.window.showErrorMessage(`Error generating snippets: ${error.message}`);
    }
}

/**
 * Install snippets to VS Code
 */
async function installSnippetsToVSCode(snippetsPath) {
    try {
        const vscodeSnippetsDir = getVSCodeSnippetsDir();
        const cssSnippetsDest = path.join(vscodeSnippetsDir, 'css.json');
        
        // Create snippets directory if it doesn't exist
        if (!fs.existsSync(vscodeSnippetsDir)) {
            fs.mkdirSync(vscodeSnippetsDir, { recursive: true });
        }
        
        // Read snippets content
        const snippetsContent = fs.readFileSync(snippetsPath || 'css-snippets.json', 'utf8');
        const snippetsData = JSON.parse(snippetsContent);
        
        // Backup existing file if it exists
        if (fs.existsSync(cssSnippetsDest)) {
            const backupFile = cssSnippetsDest + '.backup';
            fs.copyFileSync(cssSnippetsDest, backupFile);
        }
        
        // Write snippets to VS Code
        fs.writeFileSync(cssSnippetsDest, JSON.stringify(snippetsData, null, 2));
        
        vscode.window.showInformationMessage('Snippets installed successfully to VS Code!');
        
    } catch (error) {
        vscode.window.showErrorMessage(`Error installing snippets: ${error.message}`);
    }
}

/**
 * Get the active HTML file
 */
async function getActiveHTMLFile() {
    const activeEditor = vscode.window.activeTextEditor;
    if (activeEditor && activeEditor.document.languageId === 'html') {
        return activeEditor.document.fileName;
    }
    
    // If no active HTML file, ask user to select one
    const uris = await vscode.window.showOpenDialog({
        canSelectFiles: true,
        canSelectFolders: false,
        canSelectMany: false,
        filters: {
            'HTML files': ['html', 'htm']
        }
    });
    
    return uris && uris.length > 0 ? uris[0].fsPath : null;
}

/**
 * Extract classes and IDs from HTML content
 */
function extractClassesAndIds(htmlContent) {
    const classesSet = new Set();
    const idsSet = new Set();
    
    // Pattern to match class attributes
    const classPattern = /class\s*=\s*["']([^"']+)["']/gi;
    let classMatch;
    while ((classMatch = classPattern.exec(htmlContent)) !== null) {
        const classes = classMatch[1].trim().split(/\s+/);
        classes.forEach(cls => classesSet.add(cls));
    }
    
    // Pattern to match id attributes
    const idPattern = /id\s*=\s*["']([^"']+)["']/gi;
    let idMatch;
    while ((idMatch = idPattern.exec(htmlContent)) !== null) {
        const elementId = idMatch[1].trim();
        if (elementId) {
            idsSet.add(elementId);
        }
    }
    
    return { classesSet, idsSet };
}

/**
 * Generate CSS content
 */
function generateCSSContent(classesSet, idsSet, htmlFilename) {
    const cssContent = [];
    
    // Add header comment
    cssContent.push('/*');
    cssContent.push(' * CSS file generated from HTML classes and IDs');
    cssContent.push(` * Generated for: ${htmlFilename}`);
    cssContent.push(` * Total classes: ${classesSet.size}`);
    cssContent.push(` * Total IDs: ${idsSet.size}`);
    cssContent.push(' */');
    cssContent.push('');
    
    // Add CSS reset and base styles
    cssContent.push('/* CSS Reset and Base Styles */');
    cssContent.push('* {');
    cssContent.push('    margin: 0;');
    cssContent.push('    padding: 0;');
    cssContent.push('    box-sizing: border-box;');
    cssContent.push('}');
    cssContent.push('');
    cssContent.push('body {');
    cssContent.push('    font-family: Arial, sans-serif;');
    cssContent.push('    line-height: 1.6;');
    cssContent.push('    color: #333;');
    cssContent.push('}');
    cssContent.push('');
    
    // Generate class styles
    if (classesSet.size > 0) {
        cssContent.push('/* Class Styles */');
        cssContent.push('/* Autocompletion suggestions for classes: */');
        Array.from(classesSet).sort().forEach(className => {
            cssContent.push(`/* .${className} */`);
        });
        cssContent.push('');
        
        // Generate actual class selectors
        Array.from(classesSet).sort().forEach(className => {
            cssContent.push(`.${className} {`);
            cssContent.push(`    /* TODO: Add styles for ${className} */`);
            cssContent.push(`    /* Example: */`);
            cssContent.push(`    /* display: block; */`);
            cssContent.push(`    /* padding: 10px; */`);
            cssContent.push(`    /* margin: 5px; */`);
            cssContent.push(`}`);
            cssContent.push('');
        });
    }
    
    // Generate ID styles
    if (idsSet.size > 0) {
        cssContent.push('/* ID Styles */');
        cssContent.push('/* Autocompletion suggestions for IDs: */');
        Array.from(idsSet).sort().forEach(elementId => {
            cssContent.push(`/* #${elementId} */`);
        });
        cssContent.push('');
        
        // Generate actual ID selectors
        Array.from(idsSet).sort().forEach(elementId => {
            cssContent.push(`#${elementId} {`);
            cssContent.push(`    /* TODO: Add styles for ${elementId} */`);
            cssContent.push(`    /* Example: */`);
            cssContent.push(`    /* display: block; */`);
            cssContent.push(`    /* padding: 10px; */`);
            cssContent.push(`    /* margin: 5px; */`);
            cssContent.push(`}`);
            cssContent.push('');
        });
    }
    
    return cssContent.join('\n');
}

/**
 * Generate VS Code snippets
 */
function generateVSCodeSnippets(classesSet, idsSet) {
    const snippets = {
        "CSS Classes and IDs": {
            "scope": "css",
            "prefix": "html-classes",
            "body": [
                "/* Available classes from HTML: */",
                ...Array.from(classesSet).sort().map(className => `/* .${className} */`),
                "",
                "/* Available IDs from HTML: */",
                ...Array.from(idsSet).sort().map(elementId => `/* #${elementId} */`)
            ],
            "description": "Show all classes and IDs from HTML file"
        }
    };
    
    // Add individual class snippets
    Array.from(classesSet).sort().forEach(className => {
        snippets[`CSS Class - ${className}`] = {
            "scope": "css",
            "prefix": `.${className}`,
            "body": [
                `.${className} {`,
                `    $1`,
                `}`
            ],
            "description": `CSS class selector for ${className}`
        };
    });
    
    // Add individual ID snippets
    Array.from(idsSet).sort().forEach(elementId => {
        snippets[`CSS ID - ${elementId}`] = {
            "scope": "css",
            "prefix": `#${elementId}`,
            "body": [
                `#${elementId} {`,
                `    $1`,
                `}`
            ],
            "description": `CSS ID selector for ${elementId}`
        };
    });
    
    return JSON.stringify(snippets, null, 2);
}

/**
 * Get VS Code snippets directory
 */
function getVSCodeSnippetsDir() {
    const os = require('os');
    const platform = os.platform();
    
    if (platform === 'win32') {
        const appdata = process.env.APPDATA;
        return path.join(appdata || path.join(os.homedir(), 'AppData', 'Roaming'), 'Code', 'User', 'snippets');
    } else if (platform === 'darwin') {
        return path.join(os.homedir(), 'Library', 'Application Support', 'Code', 'User', 'snippets');
    } else {
        return path.join(os.homedir(), '.config', 'Code', 'User', 'snippets');
    }
}

function deactivate() {}

module.exports = {
    activate,
    deactivate
};
