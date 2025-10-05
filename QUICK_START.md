# Quick Start Guide

Get up and running with Google ADK in 10 minutes!

## Step 1: Set Up Virtual Environment (2 min)

```bash
cd google-adk-learning

# Create virtual environment
python3 -m venv .venv

# Activate it
source .venv/bin/activate  # Mac/Linux
# OR
.venv\Scripts\activate     # Windows
```

## Step 2: Install Dependencies (3 min)

```bash
# Install all required packages
pip install -r requirements.txt

# Verify installation
pip show google-adk
```

Expected output: `Version: 0.2.0` (or higher)

## Step 3: Configure Google Cloud (Optional - 5 min)

**For local development without GCP:**
You can skip this and use mock tools in the examples.

**For GCP integration:**

```bash
# Authenticate
gcloud auth application-default login

# Set environment variables
cp .env.example .env

# Edit .env with your project ID
nano .env
```

Add your project ID:
```
GOOGLE_CLOUD_PROJECT=your-project-id
GOOGLE_CLOUD_LOCATION=us-central1
```

## Step 4: Run Your First Agent (1 min)

```bash
# Option 1: Web UI (Recommended)
adk web
```

This opens a browser with an interactive interface!

```bash
# Option 2: Terminal
adk run 01-foundations/hello-agent

# Option 3: Python script
cd 01-foundations/hello-agent
python run_agent.py
```

## What You Just Created

You now have a complete ADK learning environment with:

✅ **3 Foundation modules:**
- Hello Agent (basic agent)
- Tool Basics (agents with capabilities)
- Workflow Agents (orchestration)

✅ **Documentation:**
- Core Concepts guide
- GCP Setup guide
- Best Practices guide

✅ **4-Week Learning Roadmap**

## Your First Conversation

In the web UI or terminal, try:

1. "Hello! What can you do?"
2. "Tell me about yourself"
3. "What is the capital of France?"

## Next Steps

### Option 1: Follow the Roadmap
```bash
cat LEARNING_ROADMAP.md
```

Start with Phase 1, Day 1 exercises.

### Option 2: Jump to Examples

**Week 1 - Foundations:**
```bash
cd 01-foundations/hello-agent     # Basic agent
cd 01-foundations/tool-basics     # Add tools
cd 01-foundations/workflow-agents # Orchestration
```

**Week 2 - Intermediate:**
```bash
cd 02-intermediate/multi-agent    # Multi-agent systems
cd 02-intermediate/session-memory # State management
cd 02-intermediate/evaluation     # Testing
```

**Week 3 - Advanced:**
```bash
cd 03-advanced/vertex-ai         # GCP deployment
cd 03-advanced/advanced-patterns # Complex patterns
cd 03-advanced/deployment        # Production
```

**Week 4 - Capstone:**
```bash
cd 04-capstone  # Build your project
```

### Option 3: Quick Experiments

Try the tool examples:
```bash
cd 01-foundations/tool-basics
python run_calculator.py
python run_weather.py
```

Try workflow examples:
```bash
cd 01-foundations/workflow-agents
python sequential_example.py
python parallel_example.py
```

## Key Commands Reference

```bash
# Interactive web UI
adk web

# Run specific agent
adk run <folder-name>

# Run as API server
adk serve

# Run evaluations
adk eval <folder-name>

# Run tests
pytest
```

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'google.adk'"
```bash
# Ensure venv is activated
source .venv/bin/activate

# Reinstall
pip install google-adk
```

### Issue: "No agent found"
```bash
# Make sure you're in the right folder
cd 01-foundations/hello-agent

# Check __init__.py exists
ls __init__.py
```

### Issue: GCP authentication error
```bash
# For local development without GCP
# Use the examples with mock tools (they work offline!)

# For GCP integration
gcloud auth application-default login
```

## Learning Path

**Beginner (Week 1):**
1. Start with `01-foundations/hello-agent` ← Start here!
2. Move to `01-foundations/tool-basics`
3. Try `01-foundations/workflow-agents`

**Intermediate (Week 2):**
4. Explore `02-intermediate/multi-agent`
5. Learn `02-intermediate/session-memory`
6. Practice `02-intermediate/evaluation`

**Advanced (Week 3):**
7. Deploy to `03-advanced/vertex-ai`
8. Study `03-advanced/advanced-patterns`
9. Production `03-advanced/deployment`

**Expert (Week 4):**
10. Build your `04-capstone` project

## Resources at Your Fingertips

**In this repo:**
- `README.md` - Project overview
- `LEARNING_ROADMAP.md` - Detailed 4-week plan
- `docs/CORE_CONCEPTS.md` - ADK fundamentals
- `docs/GCP_SETUP.md` - Cloud setup
- `docs/BEST_PRACTICES.md` - Production tips

**External:**
- [Official Docs](https://google.github.io/adk-docs/)
- [GitHub Samples](https://github.com/google/adk-samples)
- [Reddit Community](https://reddit.com/r/agentdevelopmentkit)

## Ready to Code?

```bash
# Start your journey
cd 01-foundations/hello-agent

# Launch web UI
adk web

# Or run the example
python run_agent.py
```

**Happy learning! 🚀**

---

**Questions?** Check the documentation in `docs/` or the README files in each exercise folder.
