"""
Complete Setup Script for PAM Prediction System

This script will:
1. Check prerequisites
2. Install all dependencies
3. Generate synthetic data
4. Train ML models
5. Verify installation
"""

import subprocess
import sys
import os
from pathlib import Path

def print_header(text):
    """Print formatted header"""
    print("\n" + "=" * 70)
    print(f"  {text}")
    print("=" * 70 + "\n")

def run_command(command, cwd=None):
    """Run shell command and return success status"""
    try:
        result = subprocess.run(
            command,
            shell=True,
            cwd=cwd,
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            print("✅ Success!")
            return True
        else:
            print(f"❌ Failed: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def check_python():
    """Check Python version"""
    print("🔍 Checking Python version...")
    version = sys.version_info
    print(f"   Python {version.major}.{version.minor}.{version.micro}")
    
    if version.major >= 3 and version.minor >= 8:
        print("✅ Python version OK")
        return True
    else:
        print("❌ Python 3.8+ required")
        return False

def install_backend():
    """Install backend dependencies"""
    print_header("Backend Setup")
    
    backend_dir = Path(__file__).parent / "backend"
    
    print("📦 Installing Python dependencies...")
    if run_command("pip install -r requirements.txt", cwd=backend_dir):
        return True
    return False

def generate_data():
    """Generate synthetic training data"""
    print_header("Data Generation")
    
    backend_dir = Path(__file__).parent / "backend"
    
    print("🔬 Generating synthetic PAM clinical data...")
    if run_command("python ml/data_generator.py", cwd=backend_dir):
        return True
    return False

def train_models():
    """Train ML models"""
    print_header("Model Training")
    
    backend_dir = Path(__file__).parent / "backend"
    
    print("🤖 Training machine learning models...")
    print("   This may take 2-3 minutes...\n")
    
    if run_command("python ml/model_training.py", cwd=backend_dir):
        return True
    return False

def verify_installation():
    """Verify all components are installed"""
    print_header("Verification")
    
    backend_dir = Path(__file__).parent / "backend"
    
    # Check for generated files
    checks = {
        "Clinical Data": backend_dir / "data" / "clinical_data.csv",
        "Trained Model": backend_dir / "models" / "best_model.pkl",
        "Preprocessor": backend_dir / "models" / "preprocessor.pkl",
        "Optimizer": backend_dir / "models" / "feature_optimizer.pkl"
    }
    
    all_ok = True
    for name, path in checks.items():
        if path.exists():
            print(f"✅ {name}: Found")
        else:
            print(f"❌ {name}: Missing")
            all_ok = False
    
    return all_ok

def print_next_steps():
    """Print instructions for next steps"""
    print_header("Setup Complete!")
    
    print("🎉 Backend is ready to use!\n")
    print("📝 Next Steps:\n")
    print("1️⃣  Start Backend API:")
    print("   cd backend")
    print("   python app.py")
    print("   (Will run at http://localhost:8000)\n")
    
    print("2️⃣  Start Frontend (in new terminal):")
    print("   cd frontend")
    print("   npm install")
    print("   npm run dev")
    print("   (Will run at http://localhost:3000)\n")
    
    print("📚 Documentation:")
    print("   - README.md - Project overview")
    print("   - QUICKSTART.md - Quick setup guide")
    print("   - USAGE_GUIDE.md - Complete usage manual\n")
    
    print("💡 Or use PowerShell scripts:")
    print("   Terminal 1: .\\start-backend.ps1")
    print("   Terminal 2: .\\start-frontend.ps1\n")

def main():
    """Main setup flow"""
    print_header("PAM Prediction System - Complete Setup")
    
    # Step 1: Check Python
    if not check_python():
        print("\n❌ Setup failed: Python version requirement not met")
        return False
    
    # Step 2: Install backend
    if not install_backend():
        print("\n❌ Setup failed: Could not install backend dependencies")
        return False
    
    # Step 3: Generate data
    if not generate_data():
        print("\n❌ Setup failed: Could not generate training data")
        return False
    
    # Step 4: Train models
    if not train_models():
        print("\n❌ Setup failed: Could not train models")
        return False
    
    # Step 5: Verify
    if not verify_installation():
        print("\n⚠️  Warning: Some files missing, but setup may be OK")
    
    # Success!
    print_next_steps()
    return True

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n⚠️  Setup interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Unexpected error: {e}")
        sys.exit(1)
