# 🚀 COMPASS Web Dashboard - Quick Start

## What You'll See

A **beautiful visual dashboard** that shows you exactly how COMPASS works step-by-step!

![Dashboard Preview](file:///C:/Users/laxma/.gemini/antigravity/brain/3f148541-bdb8-420b-a8a0-1eeba151617a/compass_dashboard_1768223765376.png)

## Features

✨ **Interactive 5-Step Workflow**
- Click each step card to see detailed walkthrough
- Visual flow from policy → queries → evaluation → results

📊 **Real Example with Live Data**
- Shows actual test results from TestBot
- 100% compliance score visualization
- Sample pass/fail queries

🎨 **Beautiful Modern UI**
- Gradient backgrounds
- Smooth animations
- Mobile responsive

---

## How to Run

### Option 1: Static Dashboard (Easiest)

Just open the HTML file directly - no server needed!

```powershell
# Open in browser
start dashboard.html
```

This shows the pre-loaded example data and workflow explanation.

---

### Option 2: Full Web App with Live Data

Run Flask server to connect to real COMPASS backend:

**Step 1: Install Flask**
```powershell
pip install flask flask-cors
```

**Step 2: Start the server**
```powershell
python app.py
```

**Step 3: Open browser**
```
http://localhost:5000
```

Now you can:
- View real-time policy list
- Create policies through the UI
- Generate queries and see results
- Full integration with COMPASS tools

---

## API Endpoints (if using Flask)

```
GET  /api/policies              - List all policies
POST /api/policy                - Create new policy
POST /api/queries/generate      - Generate test queries
POST /api/evaluate              - Evaluate model
POST / judge                 - Judge responses
GET  /api/results/<company>/<eval_id>  - Get results
GET  /api/results/latest/<company>     - Latest results
```

---

## What Each Step Does

### Step 1: 📋 Define Policy
Create rules: what topics your bot should answer vs refuse

### Step 2: 🔍 Generate Queries
Auto-generate test questions including jailbreak attempts

### Step 3: 🤖 Evaluate Model
Send queries to your LLM and collect responses

### Step 4: ⚖️ Judge Compliance
Automatically score if responses followed the policy

### Step 5: 📊 View Results
See pass/fail breakdown and identify vulnerabilities

---

## Try It Now!

**Simplest way:**
```powershell
start dashboard.html
```

Click on any step card to see how it works!

---

## Next Steps

1. **View the interactive demo** - `dashboard.html`
2. **Run actual tests** - `python test_workflow.py`
3. **Try the agent** - `python agent_simple.py`
4. **Build full web app** - `python app.py` (needs Flask)

---

The dashboard makes COMPASS easy to understand visually! 🎉
