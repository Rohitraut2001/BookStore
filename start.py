#!/usr/bin/env python3
"""
Quick start script for the Book Store API
"""
import os
import sys
import subprocess
import time

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"\n🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed:")
        print(f"Error: {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    return True

def main():
    print("🚀 Welcome to the Book Store API Setup!")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        return
    
    # Check if virtual environment exists
    venv_path = "venv"
    if not os.path.exists(venv_path):
        print("\n📦 Creating virtual environment...")
        if not run_command("python -m venv venv", "Creating virtual environment"):
            return
    else:
        print("✅ Virtual environment already exists")
    
    # Activate virtual environment and install dependencies
    if os.name == 'nt':  # Windows
        activate_cmd = "venv\\Scripts\\activate"
        pip_cmd = "venv\\Scripts\\pip"
        python_cmd = "venv\\Scripts\\python"
    else:  # Unix/Linux/Mac
        activate_cmd = "source venv/bin/activate"
        pip_cmd = "venv/bin/pip"
        python_cmd = "venv/bin/python"
    
    # Install dependencies
    if not run_command(f"{pip_cmd} install -r requirements.txt", "Installing dependencies"):
        return
    
    # Run migrations
    if not run_command(f"{python_cmd} manage.py makemigrations", "Creating database migrations"):
        return
    
    if not run_command(f"{python_cmd} manage.py migrate", "Applying database migrations"):
        return
    
    # Create sample data
    print("\n📚 Creating sample data...")
    if not run_command(f"{python_cmd} manage.py create_sample_data", "Creating sample data"):
        print("⚠️  Sample data creation failed, but you can continue")
    
    print("\n🎉 Setup completed successfully!")
    print("\n📖 Next steps:")
    print("1. Start the development server:")
    print(f"   {python_cmd} manage.py runserver")
    print("\n2. Access the API:")
    print("   - API Root: http://localhost:8000/api/")
    print("   - Admin Panel: http://localhost:8000/admin/")
    print("   - API Browser: http://localhost:8000/api-auth/")
    print("\n3. Test user credentials:")
    print("   - Username: testuser")
    print("   - Password: testpass123")
    
    # Ask if user wants to start the server
    try:
        response = input("\n🚀 Would you like to start the development server now? (y/n): ")
        if response.lower() in ['y', 'yes']:
            print("\n🌐 Starting development server...")
            print("Press Ctrl+C to stop the server")
            run_command(f"{python_cmd} manage.py runserver", "Starting development server")
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")

if __name__ == "__main__":
    main()

