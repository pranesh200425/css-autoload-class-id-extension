#!/usr/bin/env python3
"""
CSS Generator for HTML Classes and IDs

This program extracts classes and IDs from an HTML file and generates a CSS file
with autocompletion suggestions and basic styling templates.
"""

import sys
import re
import argparse
import os


def extract_classes_and_ids(html_content):
    """
    Extract all classes and IDs from HTML content using regex.
    
    Args:
        html_content (str): The HTML content to parse
        
    Returns:
        tuple: (classes_set, ids_set) - Sets containing unique classes and IDs
    """
    classes_set = set()
    ids_set = set()
    
    # Pattern to match class attributes
    class_pattern = r'class\s*=\s*["\']([^"\']+)["\']'
    class_matches = re.findall(class_pattern, html_content, re.IGNORECASE)
    
    for class_match in class_matches:
        # Split multiple classes (space-separated)
        classes = class_match.strip().split()
        classes_set.update(classes)
    
    # Pattern to match id attributes
    id_pattern = r'id\s*=\s*["\']([^"\']+)["\']'
    id_matches = re.findall(id_pattern, html_content, re.IGNORECASE)
    
    for id_match in id_matches:
        element_id = id_match.strip()
        if element_id:
            ids_set.add(element_id)
    
    return classes_set, ids_set


def generate_css_content(classes_set, ids_set, css_filename):
    """
    Generate CSS content with autocompletion suggestions and basic templates.
    
    Args:
        classes_set (set): Set of unique class names
        ids_set (set): Set of unique IDs
        css_filename (str): Name of the CSS file being generated
        
    Returns:
        str: Generated CSS content
    """
    css_content = []
    
    # Add header comment
    css_content.append(f"/*")
    css_content.append(f" * CSS file generated from HTML classes and IDs")
    css_content.append(f" * Generated for: {css_filename}")
    css_content.append(f" * Total classes: {len(classes_set)}")
    css_content.append(f" * Total IDs: {len(ids_set)}")
    css_content.append(f" */")
    css_content.append("")
    
    # Add CSS reset and base styles
    css_content.append("/* CSS Reset and Base Styles */")
    css_content.append("* {")
    css_content.append("    margin: 0;")
    css_content.append("    padding: 0;")
    css_content.append("    box-sizing: border-box;")
    css_content.append("}")
    css_content.append("")
    css_content.append("body {")
    css_content.append("    font-family: Arial, sans-serif;")
    css_content.append("    line-height: 1.6;")
    css_content.append("    color: #333;")
    css_content.append("}")
    css_content.append("")
    
    # Generate class styles
    if classes_set:
        css_content.append("/* Class Styles */")
        css_content.append("/* Autocompletion suggestions for classes: */")
        for class_name in sorted(classes_set):
            css_content.append(f"/* .{class_name} */")
        
        css_content.append("")
        
        # Generate actual class selectors with basic templates
        for class_name in sorted(classes_set):
            css_content.append(f".{class_name} {{")
            css_content.append(f"    /* TODO: Add styles for {class_name} */")
            css_content.append(f"    /* Example: */")
            css_content.append(f"    /* display: block; */")
            css_content.append(f"    /* padding: 10px; */")
            css_content.append(f"    /* margin: 5px; */")
            css_content.append(f"}}")
            css_content.append("")
    
    # Generate ID styles
    if ids_set:
        css_content.append("/* ID Styles */")
        css_content.append("/* Autocompletion suggestions for IDs: */")
        for element_id in sorted(ids_set):
            css_content.append(f"/* #{element_id} */")
        
        css_content.append("")
        
        # Generate actual ID selectors with basic templates
        for element_id in sorted(ids_set):
            css_content.append(f"#{element_id} {{")
            css_content.append(f"    /* TODO: Add styles for {element_id} */")
            css_content.append(f"    /* Example: */")
            css_content.append(f"    /* display: block; */")
            css_content.append(f"    /* padding: 10px; */")
            css_content.append(f"    /* margin: 5px; */")
            css_content.append(f"}}")
            css_content.append("")
    
    # Add responsive design helpers
    css_content.append("/* Responsive Design Helpers */")
    css_content.append("@media (max-width: 768px) {")
    css_content.append("    /* Mobile styles */")
    css_content.append("}")
    css_content.append("")
    css_content.append("@media (min-width: 769px) and (max-width: 1024px) {")
    css_content.append("    /* Tablet styles */")
    css_content.append("}")
    css_content.append("")
    css_content.append("@media (min-width: 1025px) {")
    css_content.append("    /* Desktop styles */")
    css_content.append("}")
    css_content.append("")
    
    # Add utility classes
    css_content.append("/* Utility Classes */")
    css_content.append(".container {")
    css_content.append("    max-width: 1200px;")
    css_content.append("    margin: 0 auto;")
    css_content.append("    padding: 0 15px;")
    css_content.append("}")
    css_content.append("")
    css_content.append(".text-center { text-align: center; }")
    css_content.append(".text-left { text-align: left; }")
    css_content.append(".text-right { text-align: right; }")
    css_content.append("")
    css_content.append(".hidden { display: none; }")
    css_content.append(".visible { display: block; }")
    css_content.append("")
    css_content.append(".clearfix::after {")
    css_content.append("    content: '';")
    css_content.append("    display: table;")
    css_content.append("    clear: both;")
    css_content.append("}")
    
    return "\n".join(css_content)


def generate_vscode_snippets(classes_set, ids_set):
    """
    Generate VS Code CSS snippets for autocompletion.
    
    Args:
        classes_set (set): Set of unique class names
        ids_set (set): Set of unique IDs
        
    Returns:
        str: JSON snippets content
    """
    snippets = {
        "CSS Classes and IDs": {
            "scope": "css",
            "prefix": "html-classes",
            "body": [
                "/* Available classes from HTML: */",
                *[f"/* .{class_name} */" for class_name in sorted(classes_set)],
                "",
                "/* Available IDs from HTML: */",
                *[f"/* #{element_id} */" for element_id in sorted(ids_set)]
            ],
            "description": "Show all classes and IDs from HTML file"
        }
    }
    
    # Add individual class snippets
    for class_name in sorted(classes_set):
        snippets[f"CSS Class - {class_name}"] = {
            "scope": "css",
            "prefix": f".{class_name}",
            "body": [
                f".{class_name} {{",
                f"    $1",
                f"}}"
            ],
            "description": f"CSS class selector for {class_name}"
        }
    
    # Add individual ID snippets
    for element_id in sorted(ids_set):
        snippets[f"CSS ID - {element_id}"] = {
            "scope": "css",
            "prefix": f"#{element_id}",
            "body": [
                f"#{element_id} {{",
                f"    $1",
                f"}}"
            ],
            "description": f"CSS ID selector for {element_id}"
        }
    
    import json
    return json.dumps(snippets, indent=2)


def main():
    parser = argparse.ArgumentParser(
        description="Generate CSS file with autocompletion suggestions from HTML classes and IDs",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python css_generator.py sample.html
  python css_generator.py sample.html --output-css styles.css
  python css_generator.py sample.html --generate-snippets
  python css_generator.py sample.html --generate-snippets --install-snippets
        """
    )
    
    parser.add_argument(
        "html_file",
        help="Path to the HTML file to analyze"
    )
    
    parser.add_argument(
        "--output-css",
        default="styles.css",
        help="Output CSS file name (default: styles.css)"
    )
    
    parser.add_argument(
        "--generate-snippets",
        action="store_true",
        help="Generate VS Code CSS snippets file"
    )
    
    parser.add_argument(
        "--snippets-file",
        default="css-snippets.json",
        help="VS Code snippets file name (default: css-snippets.json)"
    )
    
    parser.add_argument(
        "--install-snippets",
        action="store_true",
        help="Automatically install snippets to VS Code after generation"
    )
    
    args = parser.parse_args()
    
    try:
        # Read the HTML file
        with open(args.html_file, 'r', encoding='utf-8') as file:
            html_content = file.read()
        
        # Extract classes and IDs
        classes_set, ids_set = extract_classes_and_ids(html_content)
        
        print(f"Found {len(classes_set)} classes and {len(ids_set)} IDs")
        
        # Generate CSS file
        css_content = generate_css_content(classes_set, ids_set, args.html_file)
        
        with open(args.output_css, 'w', encoding='utf-8') as file:
            file.write(css_content)
        
        print(f"CSS file generated: {args.output_css}")
        
        # Generate VS Code snippets if requested
        if args.generate_snippets:
            snippets_content = generate_vscode_snippets(classes_set, ids_set)
            
            with open(args.snippets_file, 'w', encoding='utf-8') as file:
                file.write(snippets_content)
            
            print(f"VS Code snippets generated: {args.snippets_file}")
            
            # Install snippets to VS Code if requested
            if args.install_snippets:
                try:
                    from install_snippets import install_snippets
                    print("\nInstalling snippets to VS Code...")
                    if install_snippets():
                        print("✅ Snippets installed successfully!")
                    else:
                        print("❌ Failed to install snippets")
                except ImportError:
                    print("Note: To auto-install snippets, make sure install_snippets.py is in the same directory")
                    print("To use snippets in VS Code:")
                    print("1. Open Command Palette (Ctrl+Shift+P)")
                    print("2. Type 'Preferences: Configure User Snippets'")
                    print("3. Select 'css.json'")
                    print("4. Copy the content from css-snippets.json")
            else:
                print("To use snippets in VS Code:")
                print("1. Open Command Palette (Ctrl+Shift+P)")
                print("2. Type 'Preferences: Configure User Snippets'")
                print("3. Select 'css.json'")
                print("4. Copy the content from css-snippets.json")
                print("\nOr run: python install_snippets.py")
        
        # Update HTML file to link the CSS
        html_filename = os.path.basename(args.html_file)
        css_filename = os.path.basename(args.output_css)
        
        # Check if HTML already has a link to CSS
        if f'href="{css_filename}"' not in html_content:
            # Add CSS link to HTML head
            link_tag = f'    <link rel="stylesheet" href="{css_filename}">'
            
            # Find the closing head tag and insert the link before it
            head_end_pattern = r'(</head>)'
            if re.search(head_end_pattern, html_content):
                html_content = re.sub(head_end_pattern, f'{link_tag}\n\\1', html_content)
                
                # Write updated HTML
                with open(args.html_file, 'w', encoding='utf-8') as file:
                    file.write(html_content)
                
                print(f"Updated {args.html_file} to link to {css_filename}")
            else:
                print(f"Could not find </head> tag in {args.html_file}")
                print(f"Please manually add: <link rel=\"stylesheet\" href=\"{css_filename}\">")
        else:
            print(f"HTML file already links to {css_filename}")
            
    except FileNotFoundError:
        print(f"Error: File '{args.html_file}' not found.")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
