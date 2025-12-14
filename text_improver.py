import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def improve_text(text, tone="professional"):
    """
    Improve the given text with better grammar, clarity, and tone.
    
    Args:
        text: The text to improve
        tone: Desired tone (professional, casual, friendly)
    """
    
    # Different system prompts for different tones
    system_prompts = {
        "professional": """You are a professional editor. Improve the text for business 
                          communication while maintaining the core message. Fix grammar, 
                          enhance clarity, and use professional language.""",
        
        "casual": """You are a friendly editor. Improve the text to sound casual and 
                     conversational while keeping it clear. Fix any grammar issues but 
                     keep it relaxed.""",
        
        "friendly": """You are a warm editor. Improve the text to sound friendly and 
                       approachable. Fix grammar and make it sound inviting."""
    }
    
    system_prompt = system_prompts.get(tone, system_prompts["professional"])
    
    print(f"\n🔄 Improving text with '{tone}' tone...")
    print("-" * 70)
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Improve this text:\n\n{text}"}
            ],
            temperature=0.7,
            max_tokens=300
        )
        
        improved = response.choices[0].message.content
        tokens_used = response.usage.total_tokens
        
        # Calculate cost
        cost = (response.usage.prompt_tokens / 1000) * 0.00015 + \
               (response.usage.completion_tokens / 1000) * 0.0006
        
        print(f"\n✅ Improved Text:\n")
        print(f"{improved}\n")
        print("-" * 70)
        print(f"📊 Tokens: {tokens_used} | Cost: ${cost:.6f}")
        print("-" * 70)
        
        return improved
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return None

def run_examples():
    """Run some example improvements"""
    print("\n" + "=" * 70)
    print("          AI TEXT IMPROVER - EXAMPLES")
    print("=" * 70)
    
    examples = [
        {
            "text": "hey can u send me that report i need it asap thx",
            "tone": "professional",
            "description": "Casual → Professional"
        },
        {
            "text": "I am writing to formally request information regarding the status of my application.",
            "tone": "casual",
            "description": "Formal → Casual"
        },
        {
            "text": "We must discuss the matter at your earliest convenience.",
            "tone": "friendly",
            "description": "Stiff → Friendly"
        }
    ]
    
    for i, example in enumerate(examples, 1):
        print(f"\n{'='*70}")
        print(f"EXAMPLE {i}: {example['description']}")
        print(f"{'='*70}")
        print(f"\n📝 Original:\n{example['text']}")
        
        improve_text(example['text'], example['tone'])
        
        if i < len(examples):
            input("\n👉 Press Enter for next example...")

def interactive_mode():
    """Let user input their own text"""
    print("\n" + "=" * 70)
    print("          INTERACTIVE MODE")
    print("=" * 70)
    print("\nNow try your own text!")
    print("Type 'quit' or 'exit' to stop\n")
    
    while True:
        print("-" * 70)
        user_text = input("\n📝 Enter text to improve (or 'quit'): ").strip()
        
        if user_text.lower() in ['quit', 'exit', 'q']:
            print("\n👋 Thanks for using AI Text Improver!")
            print("=" * 70)
            break
        
        if not user_text:
            print("⚠️  Please enter some text!")
            continue
        
        print("\nChoose tone:")
        print("1. Professional (business communication)")
        print("2. Casual (relaxed and friendly)")
        print("3. Friendly (warm and approachable)")
        
        tone_choice = input("\nEnter number (1-3): ").strip()
        
        tone_map = {
            "1": "professional",
            "2": "casual",
            "3": "friendly"
        }
        
        tone = tone_map.get(tone_choice, "professional")
        
        improve_text(user_text, tone)

def main():
    """Main function"""
    print("\n" + "=" * 70)
    print("          🤖 AI TEXT IMPROVER 🤖")
    print("          Powered by OpenAI GPT-4o-mini")
    print("=" * 70)
    
    print("\nWhat would you like to do?")
    print("1. See examples")
    print("2. Improve my own text")
    print("3. Both (examples first, then interactive)")
    
    choice = input("\nEnter number (1-3): ").strip()
    
    if choice == "1":
        run_examples()
    elif choice == "2":
        interactive_mode()
    elif choice == "3":
        run_examples()
        input("\n👉 Press Enter to start interactive mode...")
        interactive_mode()
    else:
        print("Invalid choice. Running examples...")
        run_examples()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Program interrupted by user")
        print("👋 Goodbye!")