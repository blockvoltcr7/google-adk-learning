# Google Agent Development Kit (ADK) Learning Project

Welcome to your comprehensive learning journey for Google's Agent Development Kit!

## What is Google ADK?

The Agent Development Kit (ADK) is Google's flexible framework for developing and deploying AI agents. It's:
- **Model-agnostic**: Works with any LLM (optimized for Gemini)
- **Deployment-agnostic**: Run locally, Cloud Run, Vertex AI, or Docker
- **Production-ready**: Built-in evaluation, monitoring, and scaling

## What You'll Learn

### Core Skills
✅ Building AI agents from scratch
✅ Creating custom tools for agents
✅ Multi-agent orchestration (Sequential, Parallel, Loop)
✅ Session and memory management
✅ Agent evaluation and testing
✅ GCP integration (Vertex AI, Memory Bank, RAG)
✅ Production deployment patterns

### Project Structure

```
google-adk-learning/
├── README.md                 # This file
├── LEARNING_ROADMAP.md       # Detailed learning path
├── requirements.txt          # Python dependencies
├── .env.example             # Environment variables template
├── 01-foundations/          # Week 1: Basics
│   ├── hello-agent/
│   ├── tool-basics/
│   └── workflow-agents/
├── 02-intermediate/         # Week 2: Multi-agent systems
│   ├── multi-agent/
│   ├── session-memory/
│   └── evaluation/
├── 03-advanced/            # Week 3: GCP & Production
│   ├── vertex-ai/
│   ├── advanced-patterns/
│   └── deployment/
├── 04-capstone/           # Week 4: Real projects
│   └── your-project/
└── docs/                  # Additional notes & resources
    ├── CORE_CONCEPTS.md
    ├── GCP_SETUP.md
    └── BEST_PRACTICES.md
```

## Prerequisites

- **Python**: 3.10+ installed
- **Google Cloud**: Account with billing enabled
- **Knowledge**: Basic Python, understanding of APIs
- **Background**: Google Cloud Solutions Associate certification (you already have this!)

## Quick Start

### 1. Clone or Use This Folder
You're already in the `google-adk-learning` folder!

### 2. Set Up Virtual Environment

```bash
# Create virtual environment
python3 -m venv .venv

# Activate it
source .venv/bin/activate  # Mac/Linux
# or
.venv\Scripts\activate     # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Google Cloud (Optional for local development)

```bash
# Install gcloud CLI if not already installed
# Then authenticate
gcloud auth application-default login

# Set your project
gcloud config set project YOUR_PROJECT_ID

# Enable Vertex AI API
gcloud services enable aiplatform.googleapis.com
```

### 5. Configure Environment Variables

```bash
# Copy the example file
cp .env.example .env

# Edit .env with your details
nano .env
```

### 6. Start Learning!

```bash
# Follow the learning roadmap
cat LEARNING_ROADMAP.md

# Start with foundations
cd 01-foundations/hello-agent
```

## Learning Approach

This course follows a **hands-on, project-based** approach:

1. **Read**: Understand the concept
2. **Code**: Implement the example
3. **Experiment**: Modify and extend
4. **Test**: Validate with evaluations
5. **Deploy**: Push to production (later phases)

## Key Resources

### Official Documentation
- [ADK Docs](https://google.github.io/adk-docs/)
- [Quickstart Guide](https://cloud.google.com/vertex-ai/generative-ai/docs/agent-development-kit/quickstart)
- [GitHub Repository](https://github.com/google/adk-python)
- [Sample Agents](https://github.com/google/adk-samples)

### Community
- [r/agentdevelopmentkit](https://reddit.com/r/agentdevelopmentkit)

## Development Tools

### ADK CLI Commands

```bash
# Launch web development UI
adk web

# Run agent in terminal
adk run agent_folder

# Serve as API
adk serve

# Run evaluations
adk eval agent_folder
```

### Testing

```bash
# Run tests with pytest
pytest

# Run specific test
pytest tests/test_agent.py
```

## Common Commands Reference

```bash
# Create new agent folder structure
mkdir my_agent && cd my_agent
touch __init__.py agent.py .env

# Install specific ADK version
pip install google-adk==0.2.0

# Install development version from GitHub
pip install git+https://github.com/google/adk-python.git@main

# Check installed version
pip show google-adk

# Update ADK
pip install --upgrade google-adk
```

## Troubleshooting

### Issue: Import errors
**Solution**: Ensure virtual environment is activated and google-adk is installed

### Issue: GCP authentication errors
**Solution**: Run `gcloud auth application-default login`

### Issue: Model not found
**Solution**: Check GOOGLE_CLOUD_PROJECT and GOOGLE_CLOUD_LOCATION in .env

### Issue: Tool not working in agent
**Solution**: Check function docstring (agents use it to understand the tool)

## Next Steps

1. ✅ Read this README (you're here!)
2. 📖 Open `LEARNING_ROADMAP.md` for detailed schedule
3. 🚀 Start with `01-foundations/hello-agent/`
4. 💡 Experiment and have fun!

## Progress Tracking

Check off as you complete each phase:

- [ ] **Week 1**: Foundation (Setup, Tools, Workflows)
- [ ] **Week 2**: Intermediate (Multi-agent, Memory, Evaluation)
- [ ] **Week 3**: Advanced (Vertex AI, Patterns, Deployment)
- [ ] **Week 4**: Capstone (Build real project)

## Support

If you get stuck:
1. Check `docs/` folder for additional notes
2. Review official ADK documentation
3. Search GitHub issues
4. Ask in r/agentdevelopmentkit

---

**Let's build some amazing AI agents!** 🚀

Start your journey: `cd 01-foundations/hello-agent`
