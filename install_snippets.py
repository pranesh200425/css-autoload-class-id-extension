#!/usr/bin/env python3
"""
VS Code Snippets Installer

This script automatically installs CSS snippets to VS Code's user snippets directory.
It copies the generated css-snippets.json content to VS Code's css.json file.
"""

import os
import json
import shutil
import sys
import platform
from pathlib import Path


def get_vscode_snippets_dir():
    """
    Get the VS Code user snippets directory based on the operating system.
    
    Returns:
        str: Path to VS Code user snippets directory
    """
    system = platform.system()
    
    if system == "Windows":
        # Windows: %APPDATA%\Code\User\snippets
        appdata = os.environ.get('APPDATA')
        if appdata:
            return os.path.join(appdata, 'Code', 'User', 'snippets')
        else:
            return os.path.join(os.path.expanduser('~'), 'AppData', 'Roaming', 'Code', 'User', 'snippets')
    
    elif system == "Darwin":  # macOS
        # macOS: ~/Library/Application Support/Code/User/snippets
        return os.path.join(os.path.expanduser('~'), 'Library', 'Application Support', 'Code', 'User', 'snippets')
    
    else:  # Linux and others
        # Linux: ~/.config/Code/User/snippets
        return os.path.join(os.path.expanduser('~'), '.config', 'Code', 'User', 'snippets')


def install_snippets():
    """
    Install CSS snippets to VS Code user snippets directory.
    """
    # Get paths
    current_dir = os.path.dirname(os.path.abspath(__file__))
    snippets_source = os.path.join(current_dir, 'css-snippets.json')
    vscode_snippets_dir = get_vscode_snippets_dir()
    css_snippets_dest = os.path.join(vscode_snippets_dir, 'css.json')
    
    print(f"Source snippets file: {snippets_source}")
    print(f"VS Code snippets directory: {vscode_snippets_dir}")
    print(f"Destination file: {css_snippets_dest}")
    print()
    
    # Check if source file exists
    if not os.path.exists(snippets_source):
        print(f"Error: Source file '{snippets_source}' not found.")
        print("Please run the CSS generator first to create css-snippets.json")
        return False
    
    # Create VS Code snippets directory if it doesn't exist
    os.makedirs(vscode_snippets_dir, exist_ok=True)
    
    # Read the source snippets
    try:
        with open(snippets_source, 'r', encoding='utf-8') as f:
            snippets_data = json.load(f)
        print(f"✓ Successfully read {len(snippets_data)} snippets from source file")
    except Exception as e:
        print(f"Error reading source file: {e}")
        return False
    
    # Check if destination file exists and backup if needed
    backup_created = False
    if os.path.exists(css_snippets_dest):
        backup_file = css_snippets_dest + '.backup'
        try:
            shutil.copy2(css_snippets_dest, backup_file)
            backup_created = True
            print(f"✓ Created backup of existing css.json: {backup_file}")
        except Exception as e:
            print(f"Warning: Could not create backup: {e}")
    
    # Write snippets to VS Code
    try:
        with open(css_snippets_dest, 'w', encoding='utf-8') as f:
            json.dump(snippets_data, f, indent=2, ensure_ascii=False)
        print(f"✓ Successfully installed snippets to: {css_snippets_dest}")
    except Exception as e:
        print(f"Error writing to destination: {e}")
        return False
    
    print()
    print("🎉 Snippets installation completed!")
    print()
    print("To use the snippets in VS Code:")
    print("1. Open any CSS file")
    print("2. Start typing a class name (e.g., '.card')")
    print("3. VS Code will show autocompletion suggestions")
    print("4. Press Tab or Enter to insert the snippet")
    print()
    print("Available snippets:")
    for snippet_name in snippets_data.keys():
        print(f"  • {snippet_name}")
    
    if backup_created:
        print()
        print("Note: A backup of your previous css.json was created.")
        print("If you need to restore it, copy the .backup file back to css.json")
    
    return True


def main():
    """
    Main function to install snippets.
    """
    print("VS Code CSS Snippets Installer")
    print("=" * 40)
    print()
    
    try:
        success = install_snippets()
        if success:
            print()
            print("✅ Installation completed successfully!")
        else:
            print()
            print("❌ Installation failed!")
            sys.exit(1)
    except KeyboardInterrupt:
        print("\n\nInstallation cancelled by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\nUnexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
