from ui.generate_session import generate_session_id
from utils.central_logging import get_logger
from ui.chat_handler import chat_handler
from ui.contact_handler import contact_handler
import gradio as gr
import os


RESUME_FILE_PATH = "./data/resume.pdf"
USER_AVATAR = None
BOT_AVATAR = "./data/thony.png"

logger = get_logger("gradio")

def get_resume_file():
    if os.path.exists(RESUME_FILE_PATH):
        return RESUME_FILE_PATH
    return None

def reset_session():
    return generate_session_id()

css = """
.avatar-container {
    width:80px !important;
    height: 80px !important;
}
 """

def  launch_ui():
    with gr.Blocks(title="ResumeBot - Cheun Da", theme=gr.themes.Soft(),css=css) as demo:

        gr.Markdown(
            """
                #AskMyResume (Cheun Da)

                Answer questions about my resume**.

                **Features**
                - 💬 Chat Resume Q&A  
                - 📩 Stay in touch form  
                - 📄 Resume download  """ )
        
        session_state = gr.State(generate_session_id())

        with gr.Row():
            session_display = gr.Textbox(
                label="Session Initialisation",
                interactive=False
            )
            reset_session_btn = gr.Button("🔄 New Session")

        
        demo.load(
            fn=lambda sid: sid,
            inputs=session_state,
            outputs=session_display
        )

        reset_session_btn.click(
            fn=reset_session,
            outputs=session_state
        ).then(
            fn=lambda sid: sid,
            inputs=session_state,
            outputs=session_display
        )

        with gr.Tabs():
            with gr.Tab("💬 Chat"):
                chatbot = gr.Chatbot(label="Resume Chat", height=450,avatar_images=(USER_AVATAR, BOT_AVATAR))
                msg = gr.Textbox(label="Ask a question", placeholder="e.g. What projects have you worked on?")
                #send_btn = gr.Button("Send")

                #send_btn.click(
                #    fn=chat_handler,
                #    inputs=[msg, chatbot, session_state],
                #    outputs=[chatbot, session_state,msg])

                msg.submit(
                    fn=chat_handler,
                    inputs=[msg, chatbot, session_state],
                    outputs=[chatbot, session_state,msg]
                )

                clear_btn = gr.Button("🧹 Clear Chat")
                clear_btn.click(lambda: [], outputs=chatbot)
            
            with gr.Tab("📩 Stay In Touch"):
                gr.Markdown("### Recruiter Contact Form (Message Cheun Da Directly)")

                name = gr.Textbox(label="Your Name *")
                email = gr.Textbox(label="Your Email *")
                company = gr.Textbox(label="Company (optional)")
                linkedin = gr.Textbox(label="LinkedIn Profile (optional)")
                message = gr.Textbox(label="Message *", lines=5)

                contact_btn = gr.Button("Send Message")
                contact_status = gr.Textbox(label="Status", interactive=False)

                contact_btn.click(
                    fn=contact_handler,
                    inputs=[name, email, message, linkedin, company, session_state],
                    outputs=[contact_status,name, email, message, linkedin, company]
                )
            
            with gr.Tab("📄 Download Resume"):
                gr.Markdown("### Download Resume PDF")
                resume_file = gr.File(label="Resume File", value=get_resume_file)
            

    demo.queue(default_concurrency_limit=64)
    demo.launch(debug=True, share=False)


