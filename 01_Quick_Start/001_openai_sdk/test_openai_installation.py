#!/usr/bin/env python3
"""
Test script to verify OpenAI package installation
"""

try:
    from openai import OpenAI
    print("✅ OpenAI package imported successfully!")
    
    # Create a simple client instance
    client = OpenAI(
        base_url="http://localhost:11434/v1",
        api_key="something-doesnt-matter",
    )
    print("✅ OpenAI client created successfully!")
    
    # Print version information
    import openai
    print(f"✅ OpenAI version: {openai.__version__}")
    
except ImportError as e:
    print(f"❌ Import error: {e}")
except Exception as e:
    print(f"❌ Other error: {e}")

print("Installation test completed.")