# CSS Class & ID Generator - VS Code Extension

[![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)](https://marketplace.visualstudio.com/items?itemName=your-publisher.css-class-id-generator)
[![Downloads](https://img.shields.io/badge/downloads-0-brightgreen.svg)](https://marketplace.visualstudio.com/items?itemName=your-publisher.css-class-id-generator)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

A powerful VS Code extension that automatically generates CSS files and VS Code snippets from HTML classes and IDs. No more manual copy-pasting of snippets!

## Features

- 🎯 **Automatic CSS Generation**: Extract classes and IDs from HTML files and generate complete CSS files
- 📝 **VS Code Snippets**: Generate autocompletion snippets for all your HTML classes and IDs
- 🔧 **One-Click Installation**: Install snippets directly to VS Code with a single command
- ⚙️ **Configurable**: Customize output filenames and behavior through settings
- 🎨 **Smart Templates**: Generate CSS with helpful comments and example styles
- 🔄 **Context Menu Integration**: Right-click on HTML files to generate CSS

## Installation

### From VS Code Marketplace
1. Open VS Code
2. Go to Extensions (Ctrl+Shift+X)
3. Search for "CSS Class & ID Generator"
4. Click Install

### Manual Installation
1. Download the `.vsix` file
2. In VS Code, go to Extensions
3. Click the "..." menu and select "Install from VSIX..."
4. Select the downloaded file

## Usage

### Method 1: Command Palette
1. Open an HTML file in VS Code
2. Press `Ctrl+Shift+P` (or `Cmd+Shift+P` on Mac)
3. Type "CSS Generator" and select one of the commands:
   - **Generate CSS from HTML**: Creates CSS file from current HTML
   - **Generate VS Code Snippets**: Creates snippets file
   - **Install Snippets to VS Code**: Installs snippets to VS Code

### Method 2: Context Menu
1. Right-click on an HTML file in the Explorer
2. Select "Generate CSS from HTML"

### Method 3: Active HTML File
1. Open an HTML file in the editor
2. Use Command Palette to run "Generate CSS from HTML"
3. The extension will use the currently active HTML file

## Configuration

Open VS Code Settings (Ctrl+,) and search for "CSS Generator" to customize:

- **Output CSS Filename**: Default CSS output filename (default: `styles.css`)
- **Generate Snippets**: Automatically generate VS Code snippets (default: `true`)
- **Install Snippets**: Automatically install snippets to VS Code (default: `true`)

## What Gets Generated

### CSS File
- CSS reset and base styles
- Class selectors for all HTML classes
- ID selectors for all HTML IDs
- Helpful comments and example styles
- Responsive design helpers
- Utility classes

### VS Code Snippets
- Individual snippets for each class (e.g., `.card`)
- Individual snippets for each ID (e.g., `#main-container`)
- Summary snippet showing all classes and IDs
- Automatic installation to VS Code

## Example

**Input HTML:**
```html
<div class="card">
  <h2 class="card-title">Title</h2>
  <p class="card-text">Content</p>
</div>
<div id="main-container">
  <nav class="navigation">
    <ul class="nav-list">
      <li class="nav-item"><a class="nav-link" href="#">Link</a></li>
    </ul>
  </nav>
</div>
```

**Generated CSS:**
```css
/*
 * CSS file generated from HTML classes and IDs
 * Generated for: sample.html
 * Total classes: 6
 * Total IDs: 1
 */

/* CSS Reset and Base Styles */
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: Arial, sans-serif;
    line-height: 1.6;
    color: #333;
}

/* Class Styles */
/* Autocompletion suggestions for classes: */
/* .card */
/* .card-text */
/* .card-title */
/* .nav-item */
/* .nav-link */
/* .nav-list */
/* .navigation */

.card {
    /* TODO: Add styles for card */
    /* Example: */
    /* display: block; */
    /* padding: 10px; */
    /* margin: 5px; */
}

/* ... more class styles ... */

/* ID Styles */
/* Autocompletion suggestions for IDs: */
/* #main-container */

#main-container {
    /* TODO: Add styles for main-container */
    /* Example: */
    /* display: block; */
    /* padding: 10px; */
    /* margin: 5px; */
}
```

**Generated Snippets:**
- `.card` → `.card { $1 }`
- `.card-title` → `.card-title { $1 }`
- `.nav-link` → `.nav-link { $1 }`
- `#main-container` → `#main-container { $1 }`
- And more...

## Commands

| Command | Description |
|---------|-------------|
| `css-generator.generateCSS` | Generate CSS from HTML file |
| `css-generator.generateSnippets` | Generate VS Code snippets |
| `css-generator.installSnippets` | Install snippets to VS Code |

## Requirements

- VS Code 1.60.0 or higher
- HTML files to analyze

## Extension Settings

This extension contributes the following settings:

* `cssGenerator.outputCSS`: Default output CSS filename
* `cssGenerator.generateSnippets`: Automatically generate VS Code snippets
* `cssGenerator.installSnippets`: Automatically install snippets to VS Code

## Known Issues

- Large HTML files may take a moment to process
- Snippets are installed globally to VS Code (not workspace-specific)

## Release Notes

### 1.0.0
- Initial release
- CSS generation from HTML classes and IDs
- VS Code snippets generation and installation
- Context menu integration
- Configurable settings

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT License - see LICENSE file for details

## Support

- **Issues**: [GitHub Issues](https://github.com/your-username/css-class-id-generator/issues)
- **Documentation**: [GitHub Wiki](https://github.com/your-username/css-class-id-generator/wiki)

---

**Made with ❤️ for the VS Code community**
