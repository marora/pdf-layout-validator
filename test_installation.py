#!/usr/bin/env python3
"""
Quick installation test for PDF Layout Validator.
Verifies all dependencies are installed correctly.
"""

import sys

def test_imports():
    """Test that all required packages can be imported."""
    print("Testing package imports...")
    
    tests = [
        ("PyMuPDF (fitz)", "fitz"),
        ("pandas", "pandas"),
        ("matplotlib", "matplotlib"),
        ("Pillow (PIL)", "PIL"),
        ("pdf2image", "pdf2image"),
        ("Azure AI Document Intelligence", "azure.ai.documentintelligence"),
    ]
    
    failed = []
    
    for name, module in tests:
        try:
            __import__(module)
            print(f"  ✓ {name}")
        except ImportError as e:
            print(f"  ✗ {name} - {e}")
            failed.append(name)
    
    return len(failed) == 0, failed

def test_poppler():
    """Test that poppler is available for pdf2image."""
    print("\nTesting poppler (required for pdf2image)...")
    try:
        from pdf2image.exceptions import PDFInfoNotInstalledError
        from pdf2image import pdfinfo_from_path
        
        # Try to get version info
        import subprocess
        result = subprocess.run(
            ["pdfinfo", "-v"],
            capture_output=True,
            text=True,
            timeout=5
        )
        
        if result.returncode == 0:
            print(f"  ✓ poppler installed")
            return True
        else:
            print(f"  ✗ poppler not found or not working")
            return False
    except FileNotFoundError:
        print(f"  ✗ poppler not found in PATH")
        return False
    except Exception as e:
        print(f"  ⚠ Could not verify poppler: {e}")
        return True  # Don't fail on this

def test_jupyter():
    """Test that Jupyter is available."""
    print("\nTesting Jupyter...")
    try:
        import notebook
        import jupyter
        print(f"  ✓ Jupyter Notebook")
        return True
    except ImportError as e:
        print(f"  ✗ Jupyter not installed: {e}")
        return False

def main():
    print("="*60)
    print("PDF Layout Validator - Installation Test")
    print("="*60 + "\n")
    
    imports_ok, failed_imports = test_imports()
    poppler_ok = test_poppler()
    jupyter_ok = test_jupyter()
    
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    if imports_ok and jupyter_ok:
        print("\n✅ All required packages are installed correctly!")
        
        if not poppler_ok:
            print("\n⚠ Warning: poppler may not be installed or accessible.")
            print("   Install it for PDF rendering:")
            print("   - Ubuntu/Debian: sudo apt-get install poppler-utils")
            print("   - macOS: brew install poppler")
            print("   - Windows: Download from poppler-windows releases")
        
        print("\n📝 Next steps:")
        print("   1. Set Azure credentials (optional):")
        print("      export AZURE_DOC_INTELLIGENCE_ENDPOINT='...'")
        print("      export AZURE_DOC_INTELLIGENCE_KEY='...'")
        print("   2. Start Jupyter: jupyter notebook")
        print("   3. Open: pdf_layout_validator.ipynb")
        
        return 0
    else:
        print("\n❌ Some packages are missing!")
        
        if failed_imports:
            print("\nMissing packages:")
            for pkg in failed_imports:
                print(f"  - {pkg}")
            print("\nInstall missing packages:")
            print("  pip install -r requirements.txt")
        
        if not jupyter_ok:
            print("\nJupyter is not installed:")
            print("  pip install jupyter notebook")
        
        return 1

if __name__ == "__main__":
    sys.exit(main())
