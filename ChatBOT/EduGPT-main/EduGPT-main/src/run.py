import os
import time
from pathlib import Path

import gradio as gr
from generating_syllabus import generate_syllabus
from teaching_agent import teaching_agent


def _load_env_if_available() -> None:
    env_path = Path(__file__).resolve().parent.parent / ".env"
    if not env_path.exists():
        return

    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip())


_load_env_if_available()


with gr.Blocks() as demo:
    gr.Markdown("# Your AI Instructor")
    with gr.Tab("Input Your Information"):

        def perform_task(input_text):
            task = "Generate a course syllabus to teach the topic: " + input_text
            syllabus = generate_syllabus(input_text, task)
            teaching_agent.seed_agent(syllabus, task)
            return syllabus

        text_input = gr.Textbox(
            label="State the name of topic you want to learn:"
        )
        text_output = gr.Textbox(label="Your syllabus will be showed here:")
        text_button = gr.Button("Build the Bot!!!")
        text_button.click(perform_task, text_input, text_output)

    with gr.Tab("AI Instructor"):
        chatbot = gr.Chatbot(value=[])
        msg = gr.Textbox(label="What do you concern about?")
        clear = gr.Button("Clear")

        def user(user_message, history):
            teaching_agent.human_step(user_message)
            history = list(history or [])
            history.append({"role": "user", "content": user_message})
            history.append({"role": "assistant", "content": ""})
            return "", history

        def bot(history):
            bot_message = teaching_agent.instructor_step()
            history = list(history or [])
            if not history:
                return

            if history[-1].get("role") != "assistant":
                history.append({"role": "assistant", "content": ""})

            partial_response = ""
            for character in bot_message:
                partial_response += character
                history[-1] = {"role": "assistant", "content": partial_response}
                time.sleep(0.05)
                yield history

        msg.submit(user, [msg, chatbot], [msg, chatbot], queue=False).then(
            bot, chatbot, chatbot
        )
        clear.click(lambda: None, None, chatbot, queue=False)


demo.queue().launch(server_name="127.0.0.1", server_port=7860, debug=False)
