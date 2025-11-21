import gradio as gr

def respond(query):
    if not query:
        return "Please enter a question."
    return search_faq(query)

demo = gr.Interface(
    fn=respond,
    inputs=gr.Textbox(label="Ask a Question"),
    outputs=gr.Textbox(label="Answer"),
    title="FAQ Assistant",
    description="Ask any question related to the product FAQ."
)

demo.launch()