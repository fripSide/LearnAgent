import os
from typing import List, Optional, Any, Dict
from openai import OpenAI

api_key: Optional[str] = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key, base_url="https://api.deepseek.com")

REACT_INSTRUCTION = """Solve a question answering task with interleaving Thought, Action, Observation steps. Thought can reason about the current situation, and Action must be three types: 
(1) Search[entity], which searches the exact entity on Wikipedia and returns the first paragraph if it exists. If not, it will return some similar entities to search.
(2) Lookup[keyword], which returns the next sentence containing keyword in the last passage successfully found by Search.
(3) Finish[answer], which returns the answer and finishes the task.
You may take as many steps as necessary. Ensure that your responses MUST strictly to the above formats, especially Action must be one of the three types.
Here are some examples:
{examples}
(END OF EXAMPLES)
{reflections}
Question: {question}{scratchpad}"""

def llm_call(prompt: str) -> str:
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[{"role": "system", "content": REACT_INSTRUCTION},
            {"role": "user", "content": "Question: " + prompt}],
        stream=False,
    )
    return response.choices[0].message.content


def tool_call(tool_name: str, tool_args: Dict[str, Any]) -> Any:
    pass


def agent_loop(task_desc: str) -> bool:
    pass

print(llm_call("What is the capital of France?"))
