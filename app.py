# import gradio as gr
# from dotenv import load_dotenv

# from pro_implementation.answer import answer_question

# load_dotenv(override=True)


# def format_context(context):
#     result = "<h2 style='color: #ff7800;'>Relevant Context</h2>\n\n"
#     for doc in context:
#         result += f"<span style='color: #ff7800;'>Source: {doc.metadata['source']}</span>\n\n"
#         result += doc.page_content + "\n\n"
#     return result


# def chat(history):
#     last_message = history[-1]["content"]
#     prior = history[:-1]
#     answer, context = answer_question(last_message, prior)
#     history.append({"role": "assistant", "content": answer})
#     return history, format_context(context)


# def main():
#     # def put_message_in_chatbot(message, history):
#     #     return "", history + [[message, ""]]
#     def put_message_in_chatbot(message, history):
#         history = history or []
#         history.append({"role": "user", "content": message})
#         return "", history

#     theme = gr.themes.Soft(font=["Inter", "system-ui", "sans-serif"])

#     with gr.Blocks(title="Insurellm Expert Assistant", theme=theme) as ui:
#         gr.Markdown("# 🏢 Insurellm Expert Assistant\nAsk me anything about Insurellm!")

#         with gr.Row():
#             with gr.Column(scale=1):
#                 chatbot = gr.Chatbot(
#                     label="💬 Conversation", height=600, 
#                 )
#                 message = gr.Textbox(
#                     label="Your Question",
#                     placeholder="Ask anything about Insurellm...",
#                     show_label=False,
#                 )

#             with gr.Column(scale=1):
#                 context_markdown = gr.Markdown(
#                     label="📚 Retrieved Context",
#                     value="*Retrieved context will appear here*",
#                     container=True,
#                     height=600,
#                 )

#         message.submit(
#             put_message_in_chatbot, inputs=[message, chatbot], outputs=[message, chatbot]
#         ).then(chat, inputs=chatbot, outputs=[chatbot, context_markdown])

#     ui.launch(inbrowser=True)


# if __name__ == "__main__":
#     main()

import gradio as gr
from dotenv import load_dotenv
from pro_implementation.answer import answer_question

load_dotenv(override=True)


def extract_text(content):
    """Normalize Gradio message content to string."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return " ".join(str(c) for c in content)
    return str(content)


def format_context(context):
    result = "<h2 style='color: #ff7800;'>Relevant Context</h2>\n\n"
    for doc in context:
        source = doc.metadata.get("source", "Unknown")
        result += f"<span style='color: #ff7800;'>Source: {source}</span>\n\n"
        result += doc.page_content + "\n\n"
    return result


def chat(history):
    if not history:
        return history, ""

    last_message = extract_text(history[-1]["content"])

    prior = [
        {
            "role": m["role"],
            "content": extract_text(m["content"]),
        }
        for m in history[:-1]
    ]

    answer, context = answer_question(last_message, prior)
    history.append({"role": "assistant", "content": answer})

    return history, format_context(context)


def main():
    def put_message_in_chatbot(message, history):
        if not message.strip():
            return "", history

        history = history or []
        history.append({"role": "user", "content": message})
        return "", history

    theme = gr.themes.Soft(font=["Inter", "system-ui", "sans-serif"])

    with gr.Blocks(title="Insurellm Expert Assistant") as ui:
        gr.Markdown("# 🏢 Insurellm Expert Assistant\nAsk me anything about Insurellm!")

        with gr.Row():
            with gr.Column(scale=1):
                chatbot = gr.Chatbot(
                    label="💬 Conversation",
                    height=600,
                
                )

                message = gr.Textbox(
                    placeholder="Ask anything about Insurellm...",
                    show_label=False,
                )

            with gr.Column(scale=1):
                context_markdown = gr.Markdown(
                    value="*Retrieved context will appear here*",
                    container=True,
                    height=600,
                )

        message.submit(
            put_message_in_chatbot,
            inputs=[message, chatbot],
            outputs=[message, chatbot],
        ).then(
            chat,
            inputs=chatbot,
            outputs=[chatbot, context_markdown],
        )

    ui.launch(inbrowser=True, theme=theme)


if __name__ == "__main__":
    main()
