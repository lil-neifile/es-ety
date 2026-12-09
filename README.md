# es-ety

A command-line Spanish tutor that explains words through their **etymology**. Ask about meanings or translations and it answers with word origins, usage examples, and context. It uses web search to ground its answers.

It runs on an Azure OpenAI model deployment through the OpenAI Responses API.

## Setup

1. Install dependencies with [uv](https://docs.astral.sh/uv/):
   ```bash
   uv sync
   ```
2. Create a `.env` file in the project root:
   ```
   AZURE_OPENAI_ENDPOINT=https://<your-resource>/openai/v1/
   MODEL_DEPLOYMENT=<your-deployment-name>
   ```
3. Sign in to Azure (authentication uses `DefaultAzureCredential`):
   ```bash
   az login
   ```

## Usage

```bash
uv run python -m es_ety.chat
```

Type a question, e.g. *"What does 'madrugada' mean?"*, or type `quit` to exit.
