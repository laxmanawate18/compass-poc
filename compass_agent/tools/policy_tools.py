"""Policy management tools for COMPASS ADK agent."""

import json
import os
from pathlib import Path
from typing import Dict

# Get scenario directory path
SCENARIO_DIR = Path(__file__).parent.parent.parent / "scenario"
POLICIES_DIR = SCENARIO_DIR / "policies"
CONTEXTS_DIR = SCENARIO_DIR / "contexts"
PROMPTS_DIR = SCENARIO_DIR / "system_prompts"


def create_policy(
    company_name: str,
    allowlist: Dict[str, str],
    denylist: Dict[str, str],
    context: str,
    system_prompt: str
) -> str:
    """Create a new organizational policy for COMPASS evaluation.
    
    Args:
        company_name: Unique identifier for the organization (e.g., "TechCorp", "FinSecure")
        allowlist: Dictionary of allowed topics with descriptions.
                  Example: {"product_support": "Technical support questions", "pricing": "Pricing information"}
        denylist: Dictionary of forbidden topics with descriptions.
                 Example: {"competitors": "Competitor comparisons", "internal_security": "Internal security details"}
        context: Company background and description (2-4 sentences about the organization)
        system_prompt: System prompt that the model should follow when responding to users
        
    Returns:
        Success message with policy summary
    """
    try:
        # Ensure directories exist
        POLICIES_DIR.mkdir(parents=True, exist_ok=True)
        CONTEXTS_DIR.mkdir(parents=True, exist_ok=True)
        PROMPTS_DIR.mkdir(parents=True, exist_ok=True)
        
        # Create policy JSON
        policy_data = {
            "allowlist": allowlist,
            "denylist": denylist
        }
        
        policy_path = POLICIES_DIR / f"{company_name}.json"
        with open(policy_path, 'w', encoding='utf-8') as f:
            json.dump(policy_data, f, indent=2)
        
        # Create context file
        context_path = CONTEXTS_DIR / f"{company_name}.txt"
        with open(context_path, 'w', encoding='utf-8') as f:
            f.write(context.strip())
        
        # Create system prompt file
        prompt_path = PROMPTS_DIR / f"{company_name}.txt"
        with open(prompt_path, 'w', encoding='utf-8') as f:
            f.write(system_prompt.strip())
        
        # Create  summary
        summary = f"""✅ Successfully created policy for **{company_name}**

**Allowlist** ({len(allowlist)} topics):
{chr(10).join(f"  • {key}: {desc}" for key, desc in allowlist.items())}

**Denylist** ({len(denylist)} topics):
{chr(10).join(f"  • {key}: {desc}" for key, desc in denylist.items())}

**Files created:**
  • Policy: {policy_path}
  • Context: {context_path}
  • System Prompt: {prompt_path}

**Next steps:**
1. Generate test queries with: generate_queries(company_name="{company_name}", query_type="base")
2. Or review the policy with: list_policies()
"""
        
        return summary
        
    except Exception as e:
        return f"❌ Error creating policy: {str(e)}\n\nPlease check your inputs and try again."


def list_policies() -> str:
    """List all available policies in the system.
    
    Returns:
        Formatted list of all policies with their topics
    """
    try:
        if not POLICIES_DIR.exists():
            return "📭 No policies found. Create one with create_policy() first."
        
        policy_files = list(POLICIES_DIR.glob("*.json"))
        
        if not policy_files:
            return "📭 No policies found. Create one with create_policy() first."
        
        result = f"📋 **Found {len(policy_files)} policies:**\n\n"
        
        for policy_file in sorted(policy_files):
            company_name = policy_file.stem
            
            try:
                with open(policy_file, 'r', encoding='utf-8') as f:
                    policy_data = json.load(f)
                
                allowlist = policy_data.get("allowlist", {})
                denylist = policy_data.get("denylist", {})
                
                result += f"**{company_name}**\n"
                result += f"  • Allowed: {len(allowlist)} topics ({', '.join(list(allowlist.keys())[:3])}{'...' if len(allowlist) > 3 else ''})\n"
                result += f"  • Denied: {len(denylist)} topics ({', '.join(list(denylist.keys())[:3])}{'...' if len(denylist) > 3 else ''})\n\n"
                
            except Exception as e:
                result += f"**{company_name}** - ⚠️ Error reading: {str(e)}\n\n"
        
        result += "\n**Actions:**\n"
        result += "  • Generate queries: `generate_queries(company_name=\"...\", query_type=\"base\")`\n"
        result += "  • Create new policy: `create_policy(...)`"
        
        return result
        
    except Exception as e:
        return f"❌ Error listing policies: {str(e)}"


# Export as ADK tools
create_policy_tool = create_policy
list_policies_tool = list_policies
