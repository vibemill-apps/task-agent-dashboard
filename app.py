import os
import gradio as gr
from openai import OpenAI
from utils import build_system_prompt

SYSTEM_PROMPT = build_system_prompt()

def respond(message, history):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "Please set the OPENAI_API_KEY environment variable in this Space's secrets to enable the AI agent."
    client = OpenAI(api_key=api_key)
    msgs = [{"role": "system", "content": SYSTEM_PROMPT}]
    for user_msg, asst_msg in history:
        msgs.append({"role": "user", "content": user_msg})
        msgs.append({"role": "assistant", "content": asst_msg})
    msgs.append({"role": "user", "content": message})
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=msgs,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Inference error: {e}"

examples = [
    "Alice hasn't touched the API docs in 48 hours — should we reassign?",
    "We're 3 days away from the midterm milestone, what's the risk profile?",
    "I just pushed the frontend changes, who should review?",
    "Give me a status breakdown across all active deliverables.",
]

with gr.Blocks(title="Autodelegate — Fetch.ai Project Agent") as demo:
    gr.Markdown(
        """
        # 🤖 Autodelegate: Autonomous Task Delegation for Group Projects
        A Fetch.ai-inspired agent that monitors milestones, negotiates handoffs, and surfaces blockers before they cascade. Built for deadline-obsessed college teams.
        """
    )
    with gr.Row():
        with gr.Column(scale=3):
            chatbot = gr.ChatInterface(
                fn=respond,
                title="Autonomous Delegation Agent",
                description="I track your team's deliverables, detect when someone ghosts, and autonomously reassign tasks to keep everything moving. Ask me about your project health.",
                examples=examples,
                multimodal=False,
            )
        with gr.Column(scale=1):
            gr.Markdown(
                """
                ### 📊 Task Tracker
                See your project's health at a glance. This panel simulates the real-time autonomous monitoring network.
                """
            )
            status_box = gr.JSON(
                value={
                    "Deliverables": 5,
                    "Completed": 2,
                    "Behind Schedule": 2,
                    "Blocked": 1,
                    "Agents Active": 3,
                    "Last Rebalancing": "47s ago",
                },
                label="Project Status",
            )
            gr.Markdown(
                """
                **Recent Agent Actions**
                - 🤖 Spike agent reassigned API task from Alice → Bob
                - 🤖 Deadlock detected on frontend integration → spawned negotiator
                - 🤖 Milestone 'Sprint 2 Demo' slippage risk → notified PM
                """
            )

if __name__ == "__main__":
    demo.launch()
# recheck this
# works
# tweak
# recheck this
# hmm
# not sure why
