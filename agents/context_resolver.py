
import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def context_resolver(task, history):

    print("\n🧠 Context Resolver working...\n")

    recent_history = history[-4:] if history else []

    conversation = ""

    for msg in recent_history:
        conversation += f"""
{msg['role']}:
{str(msg['content'])[:1000]}
"""

    response = client.chat.completions.create(

        model="openai/gpt-oss-120b",

        messages=[
            {
                "role": "system",
                "content": """
You are a Context Resolver AI.

Convert user follow-up questions into complete research requests.

Use previous conversation history.

Examples:
Research TCS + Compare it with Infosys = Compare TCS with Infosys.
Research Tesla + What about revenue? = Tesla revenue analysis.

Rules:
- Return only the rewritten task.
- No explanation.
- No markdown.
"""
            },
            {
                "role": "user",
                "content": f"""
Conversation History:
{conversation}

Current User Request:
{task}
"""
            }
        ],

        temperature=0,
        max_completion_tokens=1024,
        reasoning_effort="low",
        include_reasoning=False
    )

    result = response.choices[0].message.content

    if not result or not result.strip():
        print("Context Resolver returned empty output. Using original task.")
        return task

    return result.strip()
