#!/usr/bin/env python3
"""
HTML Class and ID Extractor

This program extracts all class names and ID values from an HTML file.
It uses BeautifulSoup for reliable HTML parsing and provides a clean output.
"""

import sys
import re
from bs4 import BeautifulSoup
from collections import defaultdict
import argparse


def extract_classes_and_ids(html_content):
    """
    Extract all classes and IDs from HTML content.
    
    Args:
        html_content (str): The HTML content to parse
        
    Returns:
        tuple: (classes_set, ids_set) - Sets containing unique classes and IDs
    """
    soup = BeautifulSoup(html_content, 'html.parser')
    
    classes_set = set()
    ids_set = set()
    
    # Find all elements with class attributes
    for element in soup.find_all(attrs={"class": True}):
        class_list = element.get("class", [])
        if isinstance(class_list, str):
            # Handle single class as string
            classes_set.add(class_list)
        else:
            # Handle multiple classes as list
            classes_set.update(class_list)
    
    # Find all elements with id attributes
    for element in soup.find_all(attrs={"id": True}):
        element_id = element.get("id", "")
        if element_id:
            ids_set.add(element_id)
    
    return classes_set, ids_set


def format_output(classes_set, ids_set, output_format="text"):
    """
    Format the output based on the specified format.
    
    Args:
        classes_set (set): Set of unique class names
        ids_set (set): Set of unique IDs
        output_format (str): Output format ('text', 'json', 'csv')
        
    Returns:
        str: Formatted output
    """
    if output_format == "json":
        import json
        result = {
            "classes": sorted(list(classes_set)),
            "ids": sorted(list(ids_set)),
            "total_classes": len(classes_set),
            "total_ids": len(ids_set)
        }
        return json.dumps(result, indent=2)
    
    elif output_format == "csv":
        import csv
        import io
        
        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(["Type", "Name"])
        
        for class_name in sorted(classes_set):
            writer.writerow(["class", class_name])
        
        for element_id in sorted(ids_set):
            writer.writerow(["id", element_id])
        
        return output.getvalue()
    
    else:  # text format
        output = []
        output.append("=" * 50)
        output.append("HTML CLASSES AND IDS EXTRACTOR")
        output.append("=" * 50)
        
        if classes_set:
            output.append(f"\nCLASSES ({len(classes_set)} found):")
            output.append("-" * 20)
            for class_name in sorted(classes_set):
                output.append(f"• {class_name}")
        else:
            output.append("\nNo classes found.")
        
        if ids_set:
            output.append(f"\nIDS ({len(ids_set)} found):")
            output.append("-" * 20)
            for element_id in sorted(ids_set):
                output.append(f"• {element_id}")
        else:
            output.append("\nNo IDs found.")
        
        output.append(f"\nSUMMARY:")
        output.append(f"Total classes: {len(classes_set)}")
        output.append(f"Total IDs: {len(ids_set)}")
        output.append("=" * 50)
        
        return "\n".join(output)


def main():
    parser = argparse.ArgumentParser(
        description="Extract classes and IDs from HTML files",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python html_extractor.py input.html
  python html_extractor.py input.html --output-format json
  python html_extractor.py input.html --output-format csv > output.csv
        """
    )
    
    parser.add_argument(
        "html_file",
        help="Path to the HTML file to analyze"
    )
    
    parser.add_argument(
        "--output-format",
        choices=["text", "json", "csv"],
        default="text",
        help="Output format (default: text)"
    )
    
    parser.add_argument(
        "--output-file",
        help="Output file path (if not specified, prints to stdout)"
    )
    
    args = parser.parse_args()
    
    try:
        # Read the HTML file
        with open(args.html_file, 'r', encoding='utf-8') as file:
            html_content = file.read()
        
        # Extract classes and IDs
        classes_set, ids_set = extract_classes_and_ids(html_content)
        
        # Format output
        output = format_output(classes_set, ids_set, args.output_format)
        
        # Write output
        if args.output_file:
            with open(args.output_file, 'w', encoding='utf-8') as file:
                file.write(output)
            print(f"Results written to: {args.output_file}")
        else:
            print(output)
            
    except FileNotFoundError:
        print(f"Error: File '{args.html_file}' not found.")
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
