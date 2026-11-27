from gemini_client import gemini_client
import os

# Test Gemini 2.5 Flash Lite (stable, lower token usage)
print("\nTesting Gemini 2.5 Flash Lite...")
client = gemini_client()
resp = client.models.generate_content(
    model="gemini-2.5-flash-lite",
    contents="What is 2+2? Explain simply."
)
print(f"Gemini 2.5 Flash Lite: {resp.text[:100]}...")