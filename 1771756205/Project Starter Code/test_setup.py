#!/usr/bin/env python3
"""
Test Script for Google Cloud Setup (Udacity Lab Version)
=========================================================
This version supports Application Default Credentials (ADC)
used in Udacity lab environments.

Usage:
    python test_setup.py
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


def test_environment_variables():
    """Check if required environment variables are set."""
    print("\n🔍 Checking Environment Variables...")
    print("-" * 40)

    required_vars = {
        'PROJECT_ID': 'Google Cloud Project ID'
    }

    optional_vars = {
        'LOCATION': 'Google Cloud region (default: us-central1)',
        'MODEL': 'AI model name (default: gemini-2.0-flash)',
        'DEBUG': 'Debug mode (default: false)',
        'PORT': 'Server port (default: 8000)'
    }

    all_good = True

    # Check required variables
    for var, description in required_vars.items():
        value = os.getenv(var)
        if value:
            print(f"✅ {var}: {value}")
        else:
            print(f"❌ {var}: NOT SET - {description}")
            all_good = False

    # Check optional variables
    print("\n📝 Optional Variables:")
    for var, description in optional_vars.items():
        value = os.getenv(var)
        if value:
            print(f"   {var}: {value}")
        else:
            print(f"   {var}: Not set ({description})")

    print("\nℹ️  Using Application Default Credentials (Udacity Lab Environment)")
    return all_good


def test_service_account_file():
    """
    In Udacity lab, service account JSON file is NOT required.
    Authentication is handled automatically.
    """
    print("\n🔑 Checking Service Account Key File...")
    print("-" * 40)
    print("ℹ️  Skipping service account key check (Udacity Lab uses ADC)")
    print("✅ Service Account File: Not required")
    return True


def test_google_auth():
    """Test authentication with Google Cloud."""
    print("\n🔐 Testing Google Cloud Authentication...")
    print("-" * 40)

    try:
        from google.auth import default
        from google.auth.exceptions import DefaultCredentialsError

        credentials, project = default()

        print("✅ Authentication successful!")
        print(f"   Project: {project}")

        try:
            from google import genai
            print("✅ Google Gen AI SDK imported successfully")
        except ImportError:
            print("❌ Google Gen AI SDK not installed.")
            print("Run: pip install google-genai")
            return False

        return True

    except DefaultCredentialsError as e:
        print(f"❌ Authentication failed: {e}")
        return False
    except ImportError:
        print("❌ Google Auth library not installed.")
        print("Run: pip install google-auth")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False


def test_vertex_ai_connection():
    """Test connection to Vertex AI using Google Gen AI SDK."""
    print("\n🤖 Testing Vertex AI Connection...")
    print("-" * 40)

    try:
        from google import genai

        project_id = os.getenv('PROJECT_ID')
        location = os.getenv('LOCATION', 'us-central1')

        if not project_id:
            print("❌ PROJECT_ID not set")
            return False

        client = genai.Client(
            vertexai=True,
            project=project_id,
            location=location
        )

        print("✅ Vertex AI client initialized")
        print(f"   Project: {project_id}")
        print(f"   Location: {location}")

        model_name = os.getenv('MODEL', 'gemini-2.0-flash')
        print(f"✅ Model configured: {model_name}")

        return True

    except ImportError:
        print("❌ Google Gen AI SDK not installed.")
        print("Run: pip install google-genai")
        return False
    except Exception as e:
        print(f"❌ Vertex AI connection failed: {e}")
        return False


def main():
    """Run all setup tests."""
    print("=" * 50)
    print("🚀 Legal Intelligence AI System - Setup Test")
    print("=" * 50)

    results = {
        'Environment Variables': test_environment_variables(),
        'Service Account File': test_service_account_file(),
        'Google Authentication': test_google_auth(),
        'Vertex AI Connection': test_vertex_ai_connection()
    }

    print("\n" + "=" * 50)
    print("📊 SETUP TEST SUMMARY")
    print("=" * 50)

    all_passed = True
    for test_name, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{test_name}: {status}")
        if not passed:
            all_passed = False

    print("=" * 50)

    if all_passed:
        print("\n🎉 All tests passed! Your environment is ready.")
        print("You can now run: python main.py")
        return 0
    else:
        print("\n⚠️  Some tests failed. Please fix the issues above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())