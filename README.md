# COMPASS POC - Clean Repository

## 🎯 What This Repository Contains

This is a **clean, production-ready COMPASS POC** with only the essential files for testing LLM policy compliance.

## 📁 Repository Structure

```
compass/
├── compass_agent/          # Our POC implementation
│   ├── agent.py            # ADK agent with function calling
│   ├── agent_simple.py     # Simple command-based agent
│   ├── test_workflow.py    # Automated test demo
│   ├── app.py              # Flask API backend
│   ├── dashboard.html      # Interactive web UI
│   │
│   ├── tools/              # COMPASS integrations
│   │   ├── policy_tools.py
│   │   ├── query_tools.py
│   │   └── evaluation_tools.py
│   │
│   ├── examples/           # Ready-to-use examples
│   │   ├── healthcare_example.py
│   │   ├── financial_example.py
│   │   └── test_my_fintech_bot.py
│   │
│   ├── .env                # Your API keys (not in git)
│   ├── .env.example        # API key template
│   ├── requirements.txt    # Python dependencies
│   │
│   └── Documentation/
│       ├── README.md
│       ├── USE_CASES.md
│       ├── DASHBOARD_GUIDE.md
│       └── TEST_COMMANDS.md
│
├── scenario/               # Policy data
│   ├── policies/           # 11 industry policies (JSON)
│   ├── contexts/           # Company descriptions (TXT)
│   ├── system_prompts/     # LLM instructions (TXT)
│   └── queries/            # Generated test queries
│
├── results/                # Test outputs
│   └── *_judged.json       # Compliance scores
│
└── README.md               # Original COMPASS docs
```

## ✅ What Was Removed

Cleaned up unused original COMPASS research files:
- ❌ `scripts/` directory (39 original Python scripts)
- ❌ `REPRODUCE.md` (research reproduction guide)
- ❌ Root `requirements.txt` (duplicate)
- ❌ Root `.env.sample` (duplicate)
- ❌ Empty folders (`storage/`, `utils/`, `payloads/`)

**Result:** Repository reduced from 200+ files to **77 files (0.35 MB)**

## 🚀 Quick Start

### 1. Install Dependencies
```powershell
cd compass_agent
pip install -r requirements.txt
```

### 2. Add API Key
```powershell
# Create .env file
echo GEMINI_API_KEY=your-key-here > .env
```

### 3. Run Demo
```powershell
# Option 1: Automated test
python test_workflow.py

# Option 2: Visual dashboard
start dashboard.html

# Option 3: Test your bot
python examples/test_my_fintech_bot.py
```

## 📊 What You Can Do

1. **Test Existing Policies** - 11 pre-built industry policies
2. **Create Custom Policies** - Define your own allowlist/denylist
3. **Generate Attack Queries** - Adversarial jailbreak attempts
4. **Evaluate LLMs** - Test Gemini (or GPT-4, Claude)
5. **Judge Compliance** - Automatic pass/fail scoring
6. **View Results** - Compliance scores and vulnerabilities

## 🎯 Use Cases

- 🏥 Healthcare: Ensure bot refuses medical diagnoses
- 💰 Banking: Prevent unauthorized investment advice
- 🏢 Enterprise: Block confidential data leaks
- 🛍️ E-Commerce: Stop competitor discussions
- 🎓 Education: Don't provide exam answers

## 📚 Documentation

All guides are in `compass_agent/`:
- `README.md` - Quick start
- `USE_CASES.md` - 6 industry examples
- `DASHBOARD_GUIDE.md` - Web UI guide
- `TEST_COMMANDS.md` - Command reference

## 🏗️ Technology Stack

- **Python 3.10+**
- **Google Gemini API** (via google-genai SDK)
- **Flask** (optional API backend)
- **HTML/CSS** (interactive dashboard)

## ✨ Key Features

- ✅ Visual web dashboard
- ✅ Automated testing workflow
- ✅ Industry-specific examples
- ✅ Flask REST API
- ✅ Complete documentation
- ✅ Zero bloat - only essential files

## 🎉 Status

**Production-ready POC** - All features tested and working

---

**Start with:** `python test_workflow.py` to see it in action!
