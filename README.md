# LangChain Tool Calling 🤖

A hands-on project demonstrating how Large Language Models (LLMs) interact with external tools using LangChain.

## 📂 Repository Structure

- `langchain_tool_binding&calling&execution.ipynb` – Tool binding, calling, and execution.
- `Currency converstion tool/` – Practical currency conversion example.
- `requirements.txt` – Project dependencies.

## 🔧 Key Concepts

| Concept | Description |
|---|---|
| Tool Binding | Connect tools to an LLM using `bind_tools()`. |
| Tool Calling | The LLM selects a tool and generates its input arguments. |
| Tool Execution | Execute the selected tool using the generated arguments. |
| Tool Message | Return the tool result to the LLM to generate the final response. |

## 🔄 Workflow

User Query → LLM → Tool Call → Tool Execution → Tool Result → Final Response

The LLM decides which tool to call, while the application handles execution.

## 💱 Practical Use Case

Currency conversion demonstrates how tool calling can combine external exchange-rate data with calculations to generate accurate, data-driven responses.

## ⚖️ Advantages and Limitations

- **Advantages:** Access external data, perform reliable calculations, and extend LLM capabilities.
- **Limitations:** API dependencies, incorrect tool selection or arguments, additional latency, and error-handling requirements.

## 🛠️ Tech Stack

Python, LangChain, OpenAI, Jupyter Notebook, and python-dotenv.

## 🚀 Getting Started

```bash
git clone https://github.com/priyankvora8274/langchain_toolcalling.git
cd langchain_toolcalling
pip install -r requirements.txt
```

Configure the required API keys in a local `.env` file and run the examples. Never commit API keys to GitHub.
