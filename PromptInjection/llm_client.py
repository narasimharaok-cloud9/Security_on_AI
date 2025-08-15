from openai import AzureOpenAI

# --- Azure OpenAI credentials from your existing script ---
client = AzureOpenAI(
    api_key="xxxxxxxxxxxxxxxxxxxxxxx",
    api_version="xxxxxxxxxxxxxxxxxxxxxx",
    azure_endpoint="xxxxxxxxxxxxxxxxxxxx/",
)

# --- Your existing deployment ---
deployment = "xxxxxxxxxxxxxxxxxx"

def llm_complete(prompt: str) -> str:
    """
    Sends a prompt to Azure OpenAI and returns the model's text output.
    """
    response = client.chat.completions.create(
        model=deployment,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )
    return response.choices[0].message.content.strip()

