# 📝 Summarize-AI

Summarize-AI is a modular LLM-powered text summarization pipeline built with LangChain.
It demonstrates industry best practices in prompt engineering, structured project organization, and scalable design, making it a great starting point for production-ready AI apps.

## 📸 Project Screenshot
Here’s how the summarizer looks in action:
![Summarizer Screenshot](project_picture_1.png)
![Summarizer Screenshot](project_picture_2.png)
## 🚀 Features

#### Custom Summarization Prompt:

- Expert role definition with clear goals & rules

- Output control (concise, accurate, ≤250 tokens, same language as input)

#### LangChain Integration:

- PromptTemplate for flexible prompt composition

- Supports modular pipelines (prompt | model | parser)

#### Project Structure:

- Organized into core/, models/, utils/, and prompts/

- Prompts stored in JSON for versioning & easy updates

#### Extensible:

- Easy to add new functionality (keywords, sentiment, multi-paragraph summaries)

- Built with Pydantic for structured outputs

#### 🛠️ Tech Stack:

- LangChain Core

- OpenAI GPT (3.5-turbo / 4o)

- Pydantic (structured validation, extensibility)

- Python 3.10+