import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def test_basic_call():
    """Make a simple API call to OpenAI"""
    print("Testing OpenAI API...")
    print("=" * 60)
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful AI assistant."},
                {"role": "user", "content": "Say hello and tell me one interesting fact about AI automation."}
            ],
            max_tokens=100,
            temperature=0.7
        )
        
        # Extract and print the response
        message = response.choices[0].message.content
        print(f"\n✅ SUCCESS! OpenAI Response:\n")
        print(f"{message}\n")
        
        # Show token usage
        print("=" * 60)
        print(f"📊 Tokens used: {response.usage.total_tokens}")
        print(f"   - Input tokens: {response.usage.prompt_tokens}")
        print(f"   - Output tokens: {response.usage.completion_tokens}")
        
        # Calculate cost
        input_cost = (response.usage.prompt_tokens / 1000) * 0.00015
        output_cost = (response.usage.completion_tokens / 1000) * 0.0006
        total_cost = input_cost + output_cost
        
        print(f"\n💰 Cost of this call: ${total_cost:.6f}")
        print(f"   (You have ~$5.00 free credit)")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}\n")
        print("Troubleshooting tips:")
        print("1. Check your API key in .env file")
        print("2. Verify internet connection")
        print("3. Check you have free credits at platform.openai.com")

if __name__ == "__main__":
    test_basic_call()