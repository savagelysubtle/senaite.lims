# SENAITE LIMS - Python 3 Development Branch

## 🎯 Branch Purpose

This `dev/python3-ready` branch contains the complete Python 3 modernization foundation for SENAITE LIMS. It's designed for:

- **Python 3 development work**
- **Testing the modern packaging setup**
- **Contributing to Python 2/3 compatibility fixes**
- **Documentation and tooling improvements**

## ⚠️ Important Notes

**The full SENAITE application cannot run yet** due to the Archetypes → Dexterity migration requirement. See [ARCHETYPES_MIGRATION_ANALYSIS.md](ARCHETYPES_MIGRATION_ANALYSIS.md) for details.

## 🚀 Quick Start

### 1. Prerequisites
- **Python 3.10+** (3.13 recommended)
- **Windows/Linux/macOS**
- **Git**

### 2. Setup Development Environment

```bash
# Clone and checkout the development branch
git clone https://github.com/savagelysubtle/senaite.lims.git
cd senaite.lims
git checkout dev/python3-ready

# Run the setup script
python setup_dev.py
```

### 3. Verify Setup

```bash
# Test that Python 3 setup works
uv run python -c "import six; print('✅ Python 3 setup works!')"

# Check installed packages
uv pip list | grep -E "(plone|six|pillow)"

# Verify Pillow is using binary wheels
uv pip show pillow
```

## 📁 What's Included

| Component | Status | Purpose |
|-----------|--------|---------|
| **UV Package Management** | ✅ Ready | Fast, modern Python packaging |
| **pyproject.toml** | ✅ Ready | Modern dependency management |
| **Python 3 Syntax Fixes** | ✅ Complete | Exception handling, string types |
| **Zope Configuration** | ✅ Ready | Development server setup |
| **Documentation** | ✅ Complete | Migration analysis and guides |

## 🛠️ Development Workflow

### Testing Your Changes

```bash
# Run tests (when available)
uv run python -m pytest

# Test imports
uv run python -c "import senaite.lims; print('Import works')"

# Check syntax
uv run python -m py_compile src/senaite/**/*.py
```

### Making Changes

```bash
# Create a feature branch
git checkout -b feature/your-feature-name

# Make your changes...

# Test with UV
uv sync
uv run python -c "your test code"

# Commit and push
git add .
git commit -m "Your changes"
git push origin feature/your-feature-name
```

### Python 2/3 Compatibility Work

```bash
# Find remaining basestring usage
uv run python -c "
import os
import re
for root, dirs, files in os.walk('src'):
    for file in files:
        if file.endswith('.py'):
            path = os.path.join(root, file)
            with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                if 'basestring' in content:
                    print(f'Found basestring in: {path}')
"

# Fix found issues following the pattern:
# basestring → six.string_types
# Import six at the top of the file
```

## 📊 Progress Tracking

### ✅ Completed
- Modern Python packaging (UV + pyproject.toml)
- Python 3 syntax compatibility (exceptions, strings)
- Cross-platform support (Windows Pillow fix)
- Development environment setup
- Comprehensive documentation

### ⏳ Next Steps (Community Effort)
- Archetypes → Dexterity migration (5-8 months)
- JavaScript library upgrades
- Full application testing

## 🤝 Contributing

### Finding Tasks
- Check [ARCHETYPES_MIGRATION_ANALYSIS.md](ARCHETYPES_MIGRATION_ANALYSIS.md) for the big picture
- Look for `TODO` or `FIXME` comments in the code
- Test the setup on different platforms
- Improve documentation

### Pull Request Process
1. Create a feature branch from `dev/python3-ready`
2. Make your changes and test them
3. Update documentation as needed
4. Submit PR to the main repository
5. Reference this branch in your PR description

## 📞 Support

- **Issues**: Report bugs in the main SENAITE repository
- **Discussions**: Join the SENAITE community discussions
- **Documentation**: See [PYTHON3_UPGRADE_SUMMARY.md](PYTHON3_UPGRADE_SUMMARY.md)

## 🎯 Mission

This development branch serves as the **launchpad for SENAITE's Python 3 future**. While the full application isn't runnable yet, all the infrastructure, tooling, and knowledge needed for the final Archetypes migration is in place.

**Ready to help modernize SENAITE?** This is your starting point! 🚀

---

*Branch: dev/python3-ready*
*Status: Python 3 Foundation Complete, Archetypes Migration Pending*
*Last Updated: January 13, 2026*