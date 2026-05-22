# Intro

Project to learn langgraph

Chose one and go!

```sh
# install langgraph - I'm using system packages, but you can use the virtual environment of your choice
pip install -U langgraph langchain-core langchain-openai langchain-anthropic python-dotenv --break-system-packages

# install skill locally
npx skills@latest add mattpocock/skills

# setup api key - not free see API Platforms
export OPENAI_API_KEY="" # OpenAI
export ANTHROPIC_API_KEY="" # Anthropic

# only script available, will add more later to get a full working pipeline
python grill_me.py
```

# API Platforms

- [Anthropic](https://platform.claude.com);
- [OpenAI](https://openai.com/api/);

# Required

- [Matt Pocock Skills](https://github.com/mattpocock/skills);
