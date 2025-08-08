# CSS Autocompletion System Guide

This guide explains how to use the CSS autocompletion system that extracts classes and IDs from your HTML files and provides autocompletion suggestions in your CSS editor.

## What's Included

### 1. **styles.css** - Generated CSS File
- Contains all classes and IDs from your HTML file
- Includes autocompletion suggestions as comments
- Provides basic CSS templates for each selector
- Includes responsive design helpers and utility classes
 
### 2. **css-snippets.json** - VS Code Snippets
- VS Code autocompletion snippets for all classes and IDs
- Type the class or ID name to get autocompletion
- Automatically generates the CSS selector structure

### 3. **css_generator.py** - Automated Generator
- Extracts classes and IDs from any HTML file
- Generates CSS files with autocompletion
- Creates VS Code snippets automatically
- Updates HTML files to link to the generated CSS

## How to Use

### Option 1: Manual Setup (Recommended for immediate use)

1. **Open your CSS file** (`styles.css`) in VS Code
2. **Install VS Code snippets**:
   - Open Command Palette (Ctrl+Shift+P)
   - Type "Preferences: Configure User Snippets"
   - Select "css.json"
   - Copy the content from `css-snippets.json` and paste it

3. **Start typing in your CSS file**:
   - Type `.` followed by a class name (e.g., `.card`)
   - Type `#` followed by an ID name (e.g., `#main-container`)
   - VS Code will show autocompletion suggestions

### Option 2: Automated Generation

1. **Run the CSS generator**:
   ```bash
   python css_generator.py your-html-file.html --generate-snippets
   ```

2. **Or use the batch file** (Windows):
   ```bash
   generate_css.bat
   ```

3. **Or use the PowerShell script**:
   ```powershell
   .\generate_css.ps1
   ```

## Available Classes and IDs

### Classes (21 total):
- `.card` - Card container
- `.card-text` - Card text content
- `.card-title` - Card title
- `.container` - Main container
- `.content` - Main content area
- `.copyright` - Copyright text
- `.footer` - Footer section
- `.header` - Header section
- `.highlight` - Highlighted text
- `.idhu-oru-class` - Custom class
- `.nav-item` - Navigation item
- `.nav-link` - Navigation link
- `.nav-list` - Navigation list
- `.navigation` - Navigation container
- `.section` - Content section
- `.section-title` - Section title
- `.service-description` - Service description
- `.service-grid` - Service grid layout
- `.service-item` - Individual service item
- `.service-title` - Service title
- `.text` - General text
- `.title` - Page title

### IDs (4 total):
- `#main-container` - Main page container
- `#main-content` - Main content area
- `#page-footer` - Page footer
- `#page-header` - Page header

## Autocompletion Features

### 1. **Class Autocompletion**
- Type `.` followed by class name
- Example: Type `.card` → autocompletes to:
  ```css
  .card {
      /* TODO: Add styles for card */
  }
  ```

### 2. **ID Autocompletion**
- Type `#` followed by ID name
- Example: Type `#main-container` → autocompletes to:
  ```css
  #main-container {
      /* TODO: Add styles for main-container */
  }
  ```

### 3. **Quick Reference**
- Type `html-classes` to see all available classes and IDs
- Shows a comment list of all selectors

## VS Code Setup

### Installing Snippets

1. **Open VS Code**
2. **Open Command Palette**: Ctrl+Shift+P
3. **Type**: "Preferences: Configure User Snippets"
4. **Select**: "css.json"
5. **Replace content** with the content from `css-snippets.json`

### Using Snippets

1. **Open a CSS file**
2. **Type a class or ID name**:
   - `.card` → autocompletes to `.card { }`
   - `#main-container` → autocompletes to `#main-container { }`
3. **Press Tab** to accept the suggestion
4. **Add your CSS properties** inside the braces

## Customization

### Adding New Classes/IDs

1. **Update your HTML file** with new classes or IDs
2. **Run the generator again**:
   ```bash
   python css_generator.py your-html-file.html --generate-snippets
   ```
3. **Update your snippets** with the new `css-snippets.json`

### Modifying CSS Templates

1. **Edit `styles.css`** to customize the CSS templates
2. **Update the generator** (`css_generator.py`) to change default templates
3. **Regenerate** when needed

## Tips and Tricks

### 1. **Quick CSS Properties**
After autocompleting a selector, you can quickly add common properties:
```css
.card {
    display: block;
    padding: 10px;
    margin: 5px;
    border: 1px solid #ccc;
    border-radius: 4px;
}
```

### 2. **Responsive Design**
Use the included media queries:
```css
@media (max-width: 768px) {
    .card {
        /* Mobile styles */
    }
}
```

### 3. **Utility Classes**
Use the included utility classes:
```css
.text-center { text-align: center; }
.hidden { display: none; }
.container { max-width: 1200px; margin: 0 auto; }
```

## Troubleshooting

### Snippets Not Working
1. **Check VS Code settings**: Make sure snippets are enabled
2. **Restart VS Code**: Sometimes needed after adding snippets
3. **Check file association**: Make sure you're editing a CSS file

### Generator Not Working
1. **Install Python**: Make sure Python is installed and in PATH
2. **Check file paths**: Make sure HTML file exists
3. **Check permissions**: Make sure you can write to the directory

### CSS Not Linking
1. **Check file paths**: Make sure CSS file is in the same directory as HTML
2. **Check link tag**: Make sure `<link rel="stylesheet" href="styles.css">` is in the HTML head
3. **Check browser cache**: Clear browser cache if changes don't appear

## Advanced Usage

### Multiple HTML Files
You can generate CSS for multiple HTML files:
```bash
python css_generator.py page1.html --output-css page1-styles.css
python css_generator.py page2.html --output-css page2-styles.css
```

### Custom CSS Templates
Modify the `generate_css_content()` function in `css_generator.py` to customize the CSS templates.

### Integration with Build Tools
You can integrate the generator into your build process:
```bash
# Add to package.json scripts
"generate-css": "python css_generator.py src/index.html --generate-snippets"
```

## File Structure

```
your-project/
├── sample.html              # Your HTML file
├── styles.css               # Generated CSS with autocompletion
├── css-snippets.json        # VS Code snippets
├── css_generator.py         # CSS generator script
├── generate_css.bat         # Windows batch file
├── generate_css.ps1         # PowerShell script
└── README.md               # This guide
```

## Benefits

1. **Faster Development**: Autocompletion speeds up CSS writing
2. **Consistency**: All classes and IDs are documented
3. **No Typos**: Autocompletion prevents selector typos
4. **Documentation**: Comments show all available selectors
5. **Maintainability**: Easy to see what classes/IDs exist
6. **Responsive**: Includes responsive design helpers

This system makes CSS development much faster and more organized by providing intelligent autocompletion for all your HTML classes and IDs!
