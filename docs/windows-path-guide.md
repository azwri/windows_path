# Windows PATH Manager 🛠️

A comprehensive, production-ready CLI and library for managing the Windows user `PATH` environment variable with safety features, backup/restore capabilities, and automation support.

![Python Version](https://img.shields.io/badge/python-3.6%2B-blue)
![Platform](https://img.shields.io/badge/platform-Windows-lightgrey)
![License](https://img.shields.io/badge/license-MIT-green)

> This document preserves the original long-form guide from the standalone script while updating commands to the packaged **`windows_path`** CLI. The compatibility wrapper `python app.py` still works, and the `windows-path` alias remains available, but `windows_path` (or `python -m windows_path`) is the recommended entry point for the PyPI package.

## ✨ Features

- ✅ **Add/Remove Paths** – Intelligent duplicate detection and path normalization
- ✅ **Clean Invalid Paths** – Automatically remove non-existent entries
- ✅ **Deduplicate** – Remove duplicate paths while preserving order
- ✅ **Search** – Find paths containing specific text
- ✅ **Backup & Restore** – Safety net for all operations
- ✅ **Export** – Export PATH in multiple formats (TXT, CSV, Markdown)
- ✅ **Position Control** – Add paths to start, end, or specific positions
- ✅ **Automation Ready** – Force mode for scripting and CI/CD
- ✅ **Concurrency Safe** – Handles concurrent PATH modifications
- ✅ **No Dependencies** – Uses only the Python standard library

## 📥 Installation

### Quick Start

1. **Install via pip:**
   ```powershell
  pip install windows_path
   ```

2. **Verify Python installation:**
   ```powershell
   python --version
   # Requires Python 3.6 or higher
   ```

3. **Smoke test the tool:**
   ```powershell
  windows_path list
   ```

### Optional: Create a Standalone Executable

```powershell
# Install PyInstaller
pip install pyinstaller

# Build executable
pyinstaller --onefile --name path-manager -m windows_path

# Executable will be in: dist\path-manager.exe
```

## 🚀 Quick Start

```powershell
# 1. Backup your current PATH (recommended!)
windows_path backup

# 2. View current PATH entries
windows_path list

# 3. Clean up non-existent paths
windows_path clean

# 4. Remove duplicates
windows_path deduplicate

# 5. Add a new path
windows_path add "C:\MyTools\bin"
```

## 📖 Usage

### Basic Commands

#### List Paths
```powershell
# Show all PATH entries with status indicators
windows_path list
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
```powershell
# Add to end (default)
windows_path add "C:\MyTools"

# Add to beginning
windows_path add --position start "C:\Python39\Scripts"

# Add at specific position (zero-indexed)
windows_path add --position 3 "C:\CustomPath"
```

#### Remove Path
```powershell
# Remove a path
windows_path remove "C:\OldPath"

# Multiple matches will be removed
windows_path remove "C:\Python27"
```

#### Search Paths
```powershell
# Find all paths containing "python"
windows_path search python

# Case-insensitive search
windows_path search CONDA
```

### Maintenance Commands

#### Clean Non-Existent Paths
```powershell
# Interactive mode (asks for confirmation)
windows_path clean

# Auto-confirm with --force
windows_path clean --force
```

#### Remove Duplicates
```powershell
# Interactive mode
windows_path deduplicate

# Auto-confirm
windows_path deduplicate --force
```

### Backup & Restore

#### Create Backup
```powershell
# Auto-generated filename with timestamp
windows_path backup
# Creates: path_backup_20250103_143022.json

# Custom filename
windows_path backup my_path_backup.json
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
```powershell
# Restore from backup file
windows_path restore path_backup_20250103_143022.json

# With force mode (skip confirmation)
windows_path --force restore backup.json
```

### Export Options

#### Plain Text
```powershell
windows_path export txt > paths.txt
```

#### CSV Format
```powershell
windows_path export csv > paths.csv
```

Output:
```csv
Index,Path,Exists,Expanded
1,"C:\\Python39\\Scripts",True,"C:\\Python39\\Scripts"
2,"C:\\Tools",False,"C:\\Tools"
3,"%USERPROFILE%\\bin",True,"C:\\Users\\John\\bin"
```

#### Markdown Format
```powershell
windows_path export markdown > paths.md
```

Output:
```markdown
# User PATH Entries

Total: 15 entries

| # | Status | Path |
|---|--------|------|
| 1 | ✓ | `C:\\Python39\\Scripts` |
| 2 | ✗ | `C:\\Tools` |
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

```powershell
# Verbose mode (see debug info)
windows_path --verbose clean

# Quiet mode (minimal output)
windows_path --quiet add "C:\Tools"

# Force mode (automation/scripting)
windows_path --force deduplicate

# Combine flags
windows_path --force --quiet clean
```

## 📋 Complete Command Reference

| Command | Arguments | Description | Example |
|---------|-----------|-------------|---------|
| `list` | None | Display all PATH entries | `windows_path list` |
| `add` | `<path>` | Add a path to PATH | `windows_path add "C:\Tools"` |
| `remove` | `<path>` | Remove a path from PATH | `windows_path remove "C:\OldPath"` |
| `clean` | None | Remove non-existent paths | `windows_path clean` |
| `deduplicate` | None | Remove duplicate paths | `windows_path deduplicate` |
| `search` | `<query>` | Search for paths containing text | `windows_path search python` |
| `backup` | `[filename]` | Backup current PATH | `windows_path backup` |
| `restore` | `<filename>` | Restore PATH from backup | `windows_path restore backup.json` |
| `export` | `[format]` | Export PATH (txt/csv/markdown) | `windows_path export csv` |

## 💡 Use Cases & Examples

### Development Environment Setup

```powershell
# Add Python and Node.js to PATH
windows_path add "C:\Python39"
windows_path add "C:\Python39\Scripts"
windows_path add "C:\Program Files\nodejs"

# Verify additions
windows_path search python
windows_path search node
```

### System Maintenance

```powershell
# Before maintenance - create backup
windows_path backup before_maintenance.json

# Clean up invalid paths
windows_path clean --force

# Remove duplicates
windows_path deduplicate --force

# Verify results
windows_path list
```

### CI/CD & Automation

```powershell
# Silent installation of tool
windows_path --force --quiet add "C:\BuildTools\bin"

# Check if path exists (exit code 0 if found)
windows_path search BuildTools

# Export for documentation
windows_path export markdown > build_env_paths.md
```

### Troubleshooting Environment Issues

```powershell
# Find all Python installations
windows_path search python

# Export current state
windows_path export csv > debug_paths.csv

# Clean and deduplicate
windows_path clean --force
windows_path deduplicate --force
```

## 🔒 Safety Features

1. **Automatic Backups:** Always back up before major operations
   ```powershell
  windows_path backup safety_backup.json
   ```
2. **Confirmation Prompts:** Interactive mode asks before destructive operations (adding non-existent paths, cleaning invalid paths, removing duplicates, restoring backups)
3. **Concurrency Protection:** Retry logic handles concurrent PATH modifications (three automatic attempts)
4. **Validation:** Input validation before making changes (length limits, invalid characters, empty paths)
5. **Non-Destructive Operations:** Search and list don't modify PATH

## 🐛 Troubleshooting

### Permission Errors
```powershell
# Run PowerShell as Administrator if you get permission errors
# Right-click PowerShell → "Run as administrator"
windows_path add "C:\Tools"
```

### PATH Changes Not Taking Effect
```
Note: You may need to restart applications for changes to take effect.
```
- Close and reopen Command Prompt/PowerShell
- Restart applications that need the updated PATH
- In some cases, log out and log back in

### Backup Not Restoring
```powershell
# Verify backup file format
windows_path --verbose restore backup.json

# Inspect backup contents
Get-Content backup.json
```

### Tool Not Found After Adding
```powershell
# Verify path was added
windows_path list

# Search for the path
windows_path search YourPath

# Check if directory actually exists
Test-Path "C:\YourPath"
```

## 📊 Exit Codes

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
windows_path clean --force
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
windows_path backup dev_setup_backup.json

REM Clean existing PATH
windows_path clean --force
windows_path deduplicate --force

REM Add required tools
windows_path add "C:\Python39"
windows_path add "C:\Python39\Scripts"
windows_path add "C:\Program Files\Git\cmd"
windows_path add "C:\Program Files\nodejs"
windows_path add "C:\Users\%USERNAME%\AppData\Local\Programs\Microsoft VS Code\bin"

REM Verify
windows_path list

echo Development environment setup complete!
```

### PowerShell Integration

```powershell
function Add-PathSafe {
    param([string]$Path)

    if (Test-Path $Path) {
  windows_path add $Path
    } else {
        Write-Warning "Path does not exist: $Path"
    }
}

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

MIT License – Feel free to use, modify, and distribute.

## 🙏 Acknowledgments

- Built with the Python standard library only
- Uses Windows Registry API via `winreg`
- Follows Windows PATH best practices

## 📞 Support

For issues, questions, or suggestions:
- Check the troubleshooting section
- Review command examples
- Use `--verbose` for detailed output
- File an issue on the project repository

---

**Made with ❤️ for Windows developers**

**Version:** 0.1.0  
**Python Version:** 3.6+  
**Platform:** Windows only
