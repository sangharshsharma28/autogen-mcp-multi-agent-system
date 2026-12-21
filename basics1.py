import asyncio
import os
from os import name

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient

os.environ["OPENAI_API_KEY"] = ""  # Enter your API key here


async def main1():
    print("I am inside function")

    model_client = OpenAIChatCompletionClient(model="gpt-4o")
    assistant = AssistantAgent(name="assistant", model_client=model_client)
    await Console(assistant.run_stream(task="What is 25 * 8?"))
    await model_client.close()


if __name__ == "__main__":
    asyncio.run(main1())
