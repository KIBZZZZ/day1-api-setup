import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def test_temperature():
    """See how temperature affects responses"""
    print("🧪 EXPERIMENT 1: Testing Temperature")
    print("=" * 70)
    print("Temperature controls randomness/creativity")
    print("0.0 = Very focused and deterministic")
    print("2.0 = Very creative and random")
    print("=" * 70 + "\n")
    
    prompt = "Write a creative tagline for a coffee shop."
    temperatures = [0.0, 0.7, 1.0, 1.5]
    
    for temp in temperatures:
        print(f"🌡️  Temperature: {temp}")
        print("-" * 70)
        
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=temp,
            max_tokens=30
        )
        
        result = response.choices[0].message.content
        print(f"Response: {result}\n")
    
    input("Press Enter to continue to next experiment...")

def test_system_prompts():
    """See how system prompts change behavior"""
    print("\n🧪 EXPERIMENT 2: Testing System Prompts")
    print("=" * 70)
    print("System prompts control the AI's behavior and personality")
    print("=" * 70 + "\n")
    
    user_message = "Tell me about Python programming."
    
    system_prompts = [
        ("Aussie Mode", "You are a local 22 year old Aussie man who is quite farmiliar with aussie slang "),
        ("Teacher Mode", "You are a patient teacher explaining to a university graduate."),
        ("Expert Mode", "You are a technical expert writing for senior dveelopers."),
        ("Pirate Mode", "You are a pirate who loves coding. Speak like a pirate!")
    ]
    
    for name, system_prompt in system_prompts:
        print(f"👤 {name}")
        print(f"System: {system_prompt}")
        print("-" * 70)
        
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            max_tokens=80
        )
        
        result = response.choices[0].message.content
        print(f"Response: {result}\n")
        print("=" * 70 + "\n")
    
    input("Press Enter to continue to next experiment...")

def test_max_tokens():
    """See how max_tokens affects response length"""
    print("\n🧪 EXPERIMENT 3: Testing Max Tokens")
    print("=" * 70)
    print("max_tokens controls how long the response can be")
    print("Roughly: 1 token ≈ 0.75 words")
    print("=" * 70 + "\n")
    
    prompt = "Explain what an API is."
    token_limits = [20, 50, 150]
    
    for tokens in token_limits:
        print(f"📏 Max Tokens: {tokens} (≈ {int(tokens * 0.75)} words)")
        print("-" * 70)
        
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=tokens
        )
        
        result = response.choices[0].message.content
        actual_tokens = response.usage.completion_tokens
        print(f"Response ({actual_tokens} tokens): {result}\n")
    
    print("=" * 70)

if __name__ == "__main__":
    print("\n" + "=" * 70)
    print("          API PARAMETERS EXPERIMENTS")
    print("=" * 70 + "\n")
    
    test_temperature()
    test_system_prompts()
    test_max_tokens()
    
    print("\n✅ All experiments complete!")
    print("\n📝 KEY LEARNINGS:")
    print("   • Temperature: Controls creativity (0.0-2.0)")
    print("   • System Prompts: Control personality and behavior")
    print("   • Max Tokens: Control response length")
    print("   • These are your main tools for controlling AI responses!")