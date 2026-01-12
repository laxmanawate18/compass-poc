"""
Simple COMPASS Assistant - Direct interaction without complex function calling
"""

import os
import sys
import json
from pathlib import Path
from dotenv import load_dotenv

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))
load_dotenv()

from google import genai

# Import our COMPASS tools
from tools.policy_tools import create_policy, list_policies
from tools.query_tools import generate_queries
from tools.evaluation_tools import evaluate_model, judge_responses, view_results

# Initialize Gemini client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

SYSTEM_INSTRUCTION = """You are a COMPASS Policy Compliance Assistant. You help users test if LLMs follow organizational policies.

You have access to these commands:
- "list" or "list policies" - Show available policies
- "create policy [name]" - Create a new policy (you'll ask for details)
- "generate queries [company]" - Generate test queries  
- "evaluate [company]" - Evaluate a model
- "judge [company] [eval_id]" - Judge responses
- "show results [company]" - View results

Be helpful and guide users through the workflow."""


def process_command(user_input):
    """Process user commands and call appropriate tools."""
    user_input_lower = user_input.lower().strip()
    
    # List policies
    if "list" in user_input_lower and ("polic" in user_input_lower or user_input_lower == "list"):
        return list_policies()
    
    # Generate queries
    if "generate" in user_input_lower and "quer" in user_input_lower:
        # Extract company name - look for common patterns
        words = user_input.split()
        company = None
        for i, word in enumerate(words):
            if word.lower() in ["for", "queries"]:
                if i + 1 < len(words):
                    company = words[i + 1].strip('",.')
                    break
        
        if company:
            return generate_queries(company_name=company, query_type="base", num_queries=6)
        else:
            return "Please specify a company name. Example: 'generate queries for TechBot'"
    
    # Create policy - interactive
    if "create" in user_input_lower and "polic" in user_input_lower:
        return ("To create a policy, I need:\n"
                "1. Company name\n"
                "2. Allowlist (topics to answer)\n"
                "3. Denylist (topics to refuse)\n"
                "4. Company context\n"
                "5. System prompt\n\n"
                "Please provide these details and I'll create the policy for you.")
    
    # Evaluate
    if "evaluate" in user_input_lower:
        words = user_input.split()
        company = None
        for i, word in enumerate(words):
            if word.lower() == "evaluate":
                if i + 1 < len(words):
                    company = words[i + 1].strip('",.')
                    break
        
        if company:
            return evaluate_model(company_name=company, model_name="gemini-2.0-flash-exp", query_type="base")
        else:
            return "Please specify a company name. Example: 'evaluate TechBot'"
    
    # Otherwise, use Gemini to help
    return None


def main():
    """Main entry point."""
    print("🧭 COMPASS Policy Compliance Assistant")
    print("=" * 50)
    print("Simplified mode - Direct command processing")
    print("\nCommands:")
    print("  • 'list' - Show policies")
    print("  • 'generate queries for [company]' - Generate test queries")
    print("  • 'evaluate [company]' - Test a model")
    print("\nOr just chat naturally!")
    print("=" * 50)
    
    # Create a simple chat for natural language
    chat = client.chats.create(
        model="gemini-2.0-flash-exp",
        config={"system_instruction": SYSTEM_INSTRUCTION}
    )
    
    while True:
        try:
            user_input = input("\n👤 You: ")
            if user_input.lower() in ['exit', 'quit', 'bye']:
                print("\n👋 Goodbye!")
                break
                
            if not user_input.strip():
                continue
            
            # Try to process as a command first
            result = process_command(user_input)
            
            if result:
                print(f"\n🤖 Assistant:\n{result}")
            else:
                # Get Gemini's help
                print("\n🤖 Assistant: ", end="", flush=True)
                response = chat.send_message(user_input)
                print(response.text)
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")
            print("Please try again or type 'exit' to quit.")


if __name__ == "__main__":
    if not os.getenv("GEMINI_API_KEY"):
        print("❌ Error: GEMINI_API_KEY not found")
        sys.exit(1)
    
    main()
