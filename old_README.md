# Windows PATH Manager 🛠️

A comprehensive, production-ready CLI tool for managing Windows user PATH environment variables with safety features, backup/restore capabilities, and automation support.

![Python Version](https://img.shields.io/badge/python-3.6%2B-blue)
![Platform](https://img.shields.io/badge/platform-Windows-lightgrey)
![License](https://img.shields.io/badge/license-MIT-green)

## ✨ Features

- ✅ **Add/Remove Paths** - Intelligent duplicate detection and path normalization
- ✅ **Clean Invalid Paths** - Automatically remove non-existent entries
- ✅ **Deduplicate** - Remove duplicate paths while preserving order
- ✅ **Search** - Find paths containing specific text
- ✅ **Backup & Restore** - Safety net for all operations
- ✅ **Export** - Export PATH in multiple formats (TXT, CSV, Markdown)
- ✅ **Position Control** - Add paths to start, end, or specific positions
- ✅ **Automation Ready** - Force mode for scripting and CI/CD
- ✅ **Concurrency Safe** - Handles concurrent PATH modifications
- ✅ **No Dependencies** - Uses only Python standard library

## 📥 Installation

### Quick Start

1. **Download the script:**
   ```bash
   # Save app.py to your desired location
   ```

2. **Verify Python installation:**
   ```bash
   python --version
   # Requires Python 3.6 or higher
   ```

3. **Test the tool:**
   ```bash
   python app.py list
   ```

### Optional: Create Standalone Executable

```bash
# Install PyInstaller
pip install pyinstaller

# Build executable
pyinstaller --onefile --name path-manager app.py

# Executable will be in: dist\path-manager.exe
```

## 🚀 Quick Start

```bash
# 1. Backup your current PATH (recommended!)
python app.py backup

# 2. View current PATH entries
python app.py list

# 3. Clean up non-existent paths
python app.py clean

# 4. Remove duplicates
python app.py deduplicate

# 5. Add a new path
python app.py add "C:\MyTools\bin"
```

## 📖 Usage

### Basic Commands

#### List Paths
```bash
# Show all PATH entries with status indicators
python app.py list
```

Output:
```
User PATH contains 15 entries:
--------------------------------------------------------------------------------
  1. [✓] C:\Python39\Scripts
  2. [✗] C:\OldTool\bin
  3. [✓] %USERPROFILE%\AppData\Local\Programs (expands to: C:\Users\John\AppData\Local\Programs)
--------------------------------------------------------------------------------
✓ = Path exists | ✗ = Path not found
```

#### Add Path
```bash
# Add to end (default)
python app.py add "C:\MyTools"

# Add to beginning
python app.py add --position start "C:\Python39\Scripts"

# Add at specific position (zero-indexed)
python app.py add --position 3 "C:\CustomPath"
```

#### Remove Path
```bash
# Remove a path
python app.py remove "C:\OldPath"

# Multiple matches will be removed
python app.py remove "C:\Python27"
```

#### Search Paths
```bash
# Find all paths containing "python"
python app.py search python

# Case-insensitive search
python app.py search CONDA
```

### Maintenance Commands

#### Clean Non-Existent Paths
```bash
# Interactive mode (asks for confirmation)
python app.py clean

# Auto-confirm with --force
python app.py clean --force
```

#### Remove Duplicates
```bash
# Interactive mode
python app.py deduplicate

# Auto-confirm
python app.py deduplicate --force
```

### Backup & Restore

#### Create Backup
```bash
# Auto-generated filename with timestamp
python app.py backup
# Creates: path_backup_20250103_143022.json

# Custom filename
python app.py backup my_path_backup.json
```

Backup file format:
```json
{
  "timestamp": "2025-01-03T14:30:22.123456",
  "raw_value": "C:\\Python39;C:\\Tools;...",
  "paths": [
    "C:\\Python39",
    "C:\\Tools"
  ],
  "count": 15
}
```

#### Restore from Backup
```bash
# Restore from backup file
python app.py restore path_backup_20250103_143022.json

# With force mode (skip confirmation)
python app.py restore --force backup.json
```

### Export Options

#### Plain Text
```bash
python app.py export txt > paths.txt
```

#### CSV Format
```bash
python app.py export csv > paths.csv
```

Output:
```csv
Index,Path,Exists,Expanded
1,"C:\Python39\Scripts",True,"C:\Python39\Scripts"
2,"C:\Tools",False,"C:\Tools"
3,"%USERPROFILE%\bin",True,"C:\Users\John\bin"
```

#### Markdown Format
```bash
python app.py export markdown > paths.md
```

Output:
```markdown
# User PATH Entries

Total: 15 entries

| # | Status | Path |
|---|--------|------|
| 1 | ✓ | `C:\Python39\Scripts` |
| 2 | ✗ | `C:\Tools` |
```

## 🎛️ Command-Line Options

### Global Flags

| Flag | Short | Description |
|------|-------|-------------|
| `--force` | `-f` | Skip all confirmations (for automation) |
| `--verbose` | `-v` | Show detailed debug output |
| `--quiet` | `-q` | Suppress non-error messages |
| `--position` | `-p` | Position for add command (start/end/number) |
| `--help` | `-h` | Show help message |

### Examples with Flags

```bash
# Verbose mode (see debug info)
python app.py --verbose clean

# Quiet mode (minimal output)
python app.py --quiet add "C:\Tools"

# Force mode (automation/scripting)
python app.py --force deduplicate

# Combine flags
python app.py --force --quiet clean
```

## 📋 Complete Command Reference

| Command | Arguments | Description | Example |
|---------|-----------|-------------|---------|
| `list` | None | Display all PATH entries | `python app.py list` |
| `add` | `<path>` | Add a path to PATH | `python app.py add "C:\Tools"` |
| `remove` | `<path>` | Remove a path from PATH | `python app.py remove "C:\OldPath"` |
| `clean` | None | Remove non-existent paths | `python app.py clean` |
| `deduplicate` | None | Remove duplicate paths | `python app.py deduplicate` |
| `search` | `<query>` | Search for paths containing text | `python app.py search python` |
| `backup` | `[filename]` | Backup current PATH | `python app.py backup` |
| `restore` | `<filename>` | Restore PATH from backup | `python app.py restore backup.json` |
| `export` | `[format]` | Export PATH (txt/csv/markdown) | `python app.py export csv` |

## 💡 Use Cases & Examples

### Development Environment Setup

```bash
# Add Python and Node.js to PATH
python app.py add "C:\Python39"
python app.py add "C:\Python39\Scripts"
python app.py add "C:\Program Files\nodejs"

# Verify additions
python app.py search python
python app.py search node
```

### System Maintenance

```bash
# Before maintenance - create backup
python app.py backup before_maintenance.json

# Clean up invalid paths
python app.py clean --force

# Remove duplicates
python app.py deduplicate --force

# Verify results
python app.py list
```

### CI/CD & Automation

```bash
# Silent installation of tool
python app.py --force --quiet add "C:\BuildTools\bin"

# Check if path exists (exit code 0 if found)
python app.py search BuildTools

# Export for documentation
python app.py export markdown > build_env_paths.md
```

### Troubleshooting Environment Issues

```bash
# Find all Python installations
python app.py search python

# Export current state
python app.py export csv > debug_paths.csv

# Clean and deduplicate
python app.py clean --force
python app.py deduplicate --force
```

## 🔒 Safety Features

1. **Automatic Backups**: Always backup before major operations
   ```bash
   python app.py backup safety_backup.json
   ```

2. **Confirmation Prompts**: Interactive mode asks before destructive operations
   - Adding non-existent paths
   - Cleaning invalid paths
   - Removing duplicates
   - Restoring backups

3. **Concurrency Protection**: Retry logic handles concurrent PATH modifications
   - 3 automatic retry attempts
   - Detects changes made by other processes
   - Prevents race conditions

4. **Validation**: Input validation before making changes
   - Path length limits (4096 chars)
   - Invalid character detection (`;`, null bytes, newlines)
   - Empty path prevention

5. **Non-Destructive Operations**: Search and list don't modify PATH

## 🐛 Troubleshooting

### Permission Errors
```bash
# Run as Administrator if you get permission errors
# Right-click Command Prompt → "Run as administrator"
python app.py add "C:\Tools"
```

### PATH Changes Not Taking Effect
```
Note: You may need to restart applications for changes to take effect.
```
- Close and reopen Command Prompt/PowerShell
- Restart applications that need the updated PATH
- In some cases, log out and log back in

### Backup Not Restoring
```bash
# Verify backup file format
python app.py restore --verbose backup.json

# Check backup contents
type backup.json
```

### Tool Not Found After Adding
```bash
# Verify path was added
python app.py list

# Search for the path
python app.py search YourPath

# Check if directory actually exists
dir "C:\YourPath"
```

## 📊 Exit Codes

The tool uses standard exit codes for scripting:

| Code | Description |
|------|-------------|
| `0` | Success |
| `1` | General error |
| `2` | Permission error |
| `3` | Concurrent modification conflict |
| `4` | Validation error |

Example usage in batch script:
```batch
@echo off
python app.py clean --force
if %ERRORLEVEL% EQU 0 (
    echo Success!
) else (
    echo Failed with error code %ERRORLEVEL%
    exit /b %ERRORLEVEL%
)
```

## 🏗️ Advanced Usage

### Batch Operations

Create a script for setting up a development environment:

```batch
@echo off
echo Setting up development environment...

REM Backup current PATH
python app.py backup dev_setup_backup.json

REM Clean existing PATH
python app.py clean --force
python app.py deduplicate --force

REM Add required tools
python app.py add "C:\Python39"
python app.py add "C:\Python39\Scripts"
python app.py add "C:\Program Files\Git\cmd"
python app.py add "C:\Program Files\nodejs"
python app.py add "C:\Users\%USERNAME%\AppData\Local\Programs\Microsoft VS Code\bin"

REM Verify
python app.py list

echo Development environment setup complete!
```

### PowerShell Integration

```powershell
# Function to safely add path
function Add-PathSafe {
    param([string]$Path)
    
    # Check if path exists
    if (Test-Path $Path) {
        python app.py add $Path
    } else {
        Write-Warning "Path does not exist: $Path"
    }
}

# Use the function
Add-PathSafe "C:\MyTools"
```

## 🤝 Contributing

Contributions are welcome! Areas for improvement:

- System-wide PATH modification (requires admin)
- GUI version
- Path validation improvements
- Additional export formats
- Undo/redo functionality
- Path reordering commands

## 📄 License

MIT License - Feel free to use, modify, and distribute.

## 🙏 Acknowledgments

- Built with Python standard library only
- Uses Windows Registry API via `winreg`
- Follows Windows PATH best practices

## 📞 Support

For issues, questions, or suggestions:
- Check the troubleshooting section
- Review command examples
- Use `--verbose` flag for detailed output

---

**Made with ❤️ for Windows developers**

**Version:** 1.0.0  
**Last Updated:** January 2025  
**Python Version:** 3.6+  
**Platform:** Windows only