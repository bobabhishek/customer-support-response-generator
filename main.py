# This program helps create a polite customer support reply using AI

import os
from dotenv import load_dotenv
from openai import AzureOpenAI
from prompts import GENERAL_SUPPORT_PROMPT

# Load secret details (like API key) from a safe file
load_dotenv()

# Get the Azure OpenAI connection details
API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
DEPLOYMENT_NAME = os.getenv("AZURE_OPENAI_DEPLOYMENT")

# Connect to Azure OpenAI service
client = AzureOpenAI(
    api_key=API_KEY,
    api_version="2024-02-15-preview",
    azure_endpoint=ENDPOINT
)

# Ask the user to enter customer issue details
print("=== Customer Support Response Generator ===\n")

customer_query = input("Enter the customer's problem: ")
product_name = input("Enter the product or service name: ")
issue_type = input("Enter the type of issue (Billing / Technical / Delivery): ")
tone = input("Enter the reply tone (Formal / Friendly): ")

# Combine user input with a predefined support prompt
prompt = GENERAL_SUPPORT_PROMPT.format(
    customer_query=customer_query,
    product_name=product_name,
    issue_type=issue_type,
    tone=tone
)

# Send the prompt to Azure OpenAI and get a response
response = client.chat.completions.create(
    model=DEPLOYMENT_NAME,
    messages=[{"role": "user", "content": prompt}],
    temperature=0.3
)

# Show the generated customer support reply
print("\n--- Generated Customer Support Response ---\n")
print(response.choices[0].message.content)
