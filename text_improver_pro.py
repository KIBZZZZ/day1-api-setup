import os
import json
from datetime import datetime
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Global tracking
session_cost = 0.0
session_calls = 0

def track_usage(tokens, cost):
    """Track API usage"""
    global session_cost, session_calls
    session_cost += cost
    session_calls += 1
    
    # Save to log file
    log_entry = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "tokens": tokens,
        "cost": f"${cost:.6f}"
    }
    
    try:
        with open("usage_log.json", "a") as f:
            f.write(json.dumps(log_entry) + "\n")
    except Exception:
        pass  # Silent fail if can't write log

def improve_text_safe(text, tone="professional", max_retries=3):
    """
    Safely improve text with error handling and retries
    """
    
    system_prompts = {
        "professional": "You are a professional editor. Improve the text for business communication.",
        "casual": "You are a friendly editor. Improve the text to sound casual and conversational.",
        "friendly": "You are a warm editor. Improve the text to sound friendly and approachable."
    }
    
    system_prompt = system_prompts.get(tone, system_prompts["professional"])
    
    for attempt in range(max_retries):
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": f"Improve this text:\n\n{text}"}
                ],
                temperature=0.7,
                max_tokens=300,
                timeout=30
            )
            
            improved = response.choices[0].message.content
            tokens = response.usage.total_tokens
            
            # Calculate cost
            cost = (response.usage.prompt_tokens / 1000) * 0.00015 + \
                   (response.usage.completion_tokens / 1000) * 0.0006
            
            # Track usage
            track_usage(tokens, cost)
            
            return {
                "success": True,
                "improved_text": improved,
                "tokens": tokens,
                "cost": cost
            }
            
        except Exception as e:
            if attempt < max_retries - 1:
                print(f"⚠️  Attempt {attempt + 1} failed, retrying...")
            else:
                return {
                    "success": False,
                    "error": str(e)
                }
    
    return {"success": False, "error": "Max retries exceeded"}

def show_stats():
    """Show session statistics"""
    print("\n" + "=" * 70)
    print("          📊 SESSION STATISTICS")
    print("=" * 70)
    print(f"API Calls Made: {session_calls}")
    print(f"Total Cost: ${session_cost:.6f}")
    print(f"Remaining Credit: ${5.00 - session_cost:.6f} (approx)")
    print("=" * 70)

def main():
    """Main function"""
    print("\n" + "=" * 70)
    print("          🤖 AI TEXT IMPROVER PRO 🤖")
    print("          With Error Handling & Cost Tracking")
    print("=" * 70)
    print("\nCommands:")
    print("  • Type your text to improve it")
    print("  • Type 'stats' to see usage statistics")
    print("  • Type 'quit' or 'exit' to stop")
    print("=" * 70 + "\n")
    
    while True:
        text = input("📝 Enter text (or command): ").strip()
        
        if text.lower() in ['quit', 'exit', 'q']:
            show_stats()
            print("\n👋 Goodbye!")
            break
        
        if text.lower() == 'stats':
            show_stats()
            continue
        
        if not text:
            print("⚠️  Please enter some text!\n")
            continue
        
        # Ask for tone
        print("\nChoose tone:")
        print("1. Professional  2. Casual  3. Friendly")
        tone_input = input("Enter number (1-3) [default: 1]: ").strip()
        
        tone_map = {"1": "professional", "2": "casual", "3": "friendly"}
        tone = tone_map.get(tone_input, "professional")
        
        print(f"\n🔄 Improving with '{tone}' tone...")
        print("-" * 70)
        
        # Improve text
        result = improve_text_safe(text, tone)
        
        if result["success"]:
            print(f"\n✅ Improved Text:\n")
            print(result["improved_text"])
            print("\n" + "-" * 70)
            print(f"📊 Tokens: {result['tokens']} | Cost: ${result['cost']:.6f}")
            print("-" * 70 + "\n")
        else:
            print(f"\n❌ Error: {result['error']}\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Program interrupted")
        show_stats()