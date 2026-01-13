#!/usr/bin/env python
"""
SENAITE LIMS Development Setup Script

This script helps set up a development environment for SENAITE LIMS
with Python 3 support (Archetypes migration pending).
"""

import os
import sys
import subprocess
import platform

def run_command(cmd, description=""):
    """Run a command and return success status."""
    try:
        print(f"🔧 {description}")
        result = subprocess.run(cmd, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} - Complete")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} - Failed")
        print(f"Error: {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is compatible."""
    version = sys.version_info
    if version.major == 3 and version.minor >= 10:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} - Compatible")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor}.{version.micro} - Requires Python 3.10+")
        return False

def setup_development():
    """Set up the development environment."""
    print("🚀 SENAITE LIMS Python 3 Development Setup")
    print("=" * 50)

    # Check Python version
    if not check_python_version():
        return False

    # Check if we're in the right directory
    if not os.path.exists("pyproject.toml"):
        print("❌ Error: Not in SENAITE LIMS directory (missing pyproject.toml)")
        return False

    # Install dependencies with UV
    if not run_command("uv sync", "Installing dependencies with UV"):
        return False

    # Verify installation
    if not run_command("uv run python --version", "Verifying Python installation"):
        return False

    # Test import (will fail due to Archetypes, but shows Python 3 setup works)
    print("🔧 Testing basic imports...")
    try:
        result = subprocess.run([sys.executable, "-c", "import six; print('✅ six library works')"],
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ six library works")
        else:
            print("❌ six library import failed")
            return False
    except Exception as e:
        print(f"❌ Import test failed: {e}")
        return False

    print("\n🎉 Development environment setup complete!")
    print("\n📋 What you can do now:")
    print("  • uv run python -c 'import six; print(\"Python 3 setup works!\")'")
    print("  • Work on Python 2/3 compatibility fixes")
    print("  • Test the UV packaging system")
    print("  • Develop documentation improvements")
    print("\n⚠️  Note: Full SENAITE application won't run yet (Archetypes migration needed)")
    print("   See ARCHETYPES_MIGRATION_ANALYSIS.md for details")

    return True

def show_usage():
    """Show usage information."""
    print("SENAITE LIMS Development Setup")
    print("Usage: python setup_dev.py")
    print("")
    print("This script will:")
    print("  • Check Python version compatibility")
    print("  • Install dependencies with UV")
    print("  • Verify the Python 3 setup works")
    print("  • Provide next steps for development")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] in ["-h", "--help"]:
        show_usage()
    else:
        success = setup_development()
        sys.exit(0 if success else 1)