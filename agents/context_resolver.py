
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
        conversation += (
            f"\n{msg['role']}:\n"
            f"{str(msg['content'])[:1000]}\n"
        )

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": """
You are a Context Resolver AI.

Your job is to convert user follow-up questions
into complete research requests.

Examples:

History:
User: Research TCS

New question:
Compare it with Infosys

Output:
Compare TCS with Infosys

History:
User: Research Tesla

New question:
What about revenue?

Output:
Tesla revenue analysis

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

        message = response.choices[0].message

        print("DEBUG CONTENT:", repr(message.content))

        result = message.content

        if not result or not result.strip():
            print("Empty response. Using original task.")
            return task

        return result.strip()

    except Exception as e:
        print("Context Resolver Error:", str(e))
        print("Using original task as fallback.")
        return task
