# HTML Class and ID Extractor

A Python program that extracts all class names and ID values from HTML files. This tool is useful for analyzing HTML structure, CSS organization, and understanding the styling patterns in web documents.

## Two Versions Available

### 1. Full Version (`html_extractor.py`)
- Uses BeautifulSoup for robust HTML parsing
- More accurate parsing of complex HTML
- Requires external dependencies

### 2. Simple Version (`html_extractor_simple.py`)
- Uses only standard library modules (no external dependencies)
- Uses regex for HTML parsing
- Works with basic HTML structures
- **Recommended for immediate use**

## Features

- **Comprehensive Extraction**: Finds all classes and IDs in HTML files
- **Multiple Output Formats**: Text, JSON, and CSV output options
- **Duplicate Handling**: Automatically removes duplicate classes and IDs
- **Error Handling**: Robust error handling for file operations
- **Command Line Interface**: Easy-to-use CLI with helpful options

## Installation

### Option 1: Simple Version (Recommended)
The simple version requires no installation - it uses only Python standard library modules.

### Option 2: Full Version
1. **Install the required dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

   Or install manually:
   ```bash
   pip install beautifulsoup4 lxml
   ```

## Usage

### Basic Usage

**Simple version (no dependencies):**
```bash
python html_extractor_simple.py sample.html
```

**Full version (requires BeautifulSoup):**
```bash
python html_extractor.py sample.html
```

### Output Formats

**Text format (default):**
```bash
python html_extractor_simple.py sample.html
```

**JSON format:**
```bash
python html_extractor_simple.py sample.html --output-format json
```

**CSV format:**
```bash
python html_extractor_simple.py sample.html --output-format csv
```

### Save Output to File

```bash
python html_extractor_simple.py sample.html --output-file results.txt
python html_extractor_simple.py sample.html --output-format json --output-file results.json
python html_extractor_simple.py sample.html --output-format csv --output-file results.csv
```

### Command Line Options

- `html_file`: Path to the HTML file to analyze (required)
- `--output-format`: Output format - `text`, `json`, or `csv` (default: `text`)
- `--output-file`: Save output to a file instead of printing to console

## Example Output

### Text Format
```
==================================================
HTML CLASSES AND IDS EXTRACTOR
==================================================

CLASSES (20 found):
--------------------
• card
• card-text
• card-title
• container
• content
• copyright
• footer
• header
• highlight
• nav-item
• nav-link
• nav-list
• navigation
• section
• section-title
• service-description
• service-grid
• service-item
• service-title
• text
• title

IDS (4 found):
--------------------
• main-container
• main-content
• page-footer
• page-header

SUMMARY:
Total classes: 20
Total IDs: 4
==================================================
```

### JSON Format
```json
{
  "classes": [
    "card",
    "card-text",
    "card-title",
    "container",
    "content",
    "copyright",
    "footer",
    "header",
    "highlight",
    "nav-item",
    "nav-link",
    "nav-list",
    "navigation",
    "section",
    "section-title",
    "service-description",
    "service-grid",
    "service-item",
    "service-title",
    "text",
    "title"
  ],
  "ids": [
    "main-container",
    "main-content",
    "page-footer",
    "page-header"
  ],
  "total_classes": 20,
  "total_ids": 4
}
```

### CSV Format
```csv
Type,Name
class,card
class,card-text
class,card-title
class,container
class,content
class,copyright
class,footer
class,header
class,highlight
class,nav-item
class,nav-link
class,nav-list
class,navigation
class,section
class,section-title
class,service-description
class,service-grid
class,service-item
class,service-title
class,text
class,title
id,main-container
id,main-content
id,page-footer
id,page-header
```

## Testing

The repository includes a `sample.html` file that you can use to test the program:

```bash
python html_extractor_simple.py sample.html
```

## Requirements

### Simple Version
- Python 3.6 or higher (standard library only)

### Full Version
- Python 3.6 or higher
- BeautifulSoup4
- lxml parser

## How It Works

### Simple Version
1. **Regex Parsing**: Uses regular expressions to find class and id attributes
2. **Class Extraction**: Finds all `class="..."` patterns and extracts unique class names
3. **ID Extraction**: Finds all `id="..."` patterns and extracts unique ID values
4. **Output Formatting**: Formats results in the requested output format

### Full Version
1. **HTML Parsing**: Uses BeautifulSoup with lxml parser for reliable HTML parsing
2. **Class Extraction**: Finds all elements with `class` attributes and extracts unique class names
3. **ID Extraction**: Finds all elements with `id` attributes and extracts unique ID values
4. **Output Formatting**: Formats results in the requested output format
5. **Error Handling**: Provides clear error messages for common issues

## Use Cases

- **CSS Analysis**: Understand the class structure of a website
- **Code Review**: Identify unused or duplicate classes/IDs
- **Documentation**: Generate documentation of HTML structure
- **Migration**: Analyze existing HTML for refactoring
- **Auditing**: Check for naming conventions and consistency

## License

This project is open source and available under the MIT License.
