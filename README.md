# LangChain Agent with Memory

This project implements a basic LangChain agent that uses OpenAI's model and includes memory capabilities. The agent can answer questions while maintaining context from previous interactions. It uses SerpAPI for web searches to provide up-to-date information.

## Setup

1. Create a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows use: .venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment variables:
   - Create a copy of `.env` file
   - Add your OpenAI API key: `OPENAI_API_KEY=your_api_key_here`
   - Add your SerpAPI key: `SERPAPI_API_KEY=your_serpapi_key_here`
   
   You can get API keys from:
   - OpenAI API key: https://platform.openai.com/account/api-keys
   - SerpAPI key: https://serpapi.com/

## Features

- Interactive Q&A with memory of conversation context
- Web search capability using SerpAPI
- Conversational AI powered by OpenAI's GPT model

## Usage

1. Run the main script:
```bash
python src/main.py
```

2. Start asking questions! For example:
   - "What's the latest news about artificial intelligence?"
   - "Who won the last Super Bowl?"
   - Ask follow-up questions - the agent maintains conversation context

Type 'quit' to exit the program.

## Troubleshooting

If you encounter any issues:
1. Ensure both API keys are correctly set in the `.env` file
2. Verify that all dependencies are installed correctly
3. Make sure you're running the script from within the activated virtual environment
