from local_agents.resume_agent import _save_recruiter_contact
from ui.generate_session import generate_session_id
from utils.central_logging import get_logger

logger =  get_logger("contact_handler")

def contact_handler(name, email, message, linkedin, company, session_id):

    if not session_id:
        session_id = generate_session_id()

    if not name or not email or not message:
        return "⚠️ Name, Email, and Message are required."
    
    print(f"name: {name}")
    print(f"email: {email}")
    print(f"message: {message}")
    print(f"linkedin: {linkedin}, company: {company}")
    try:
        result = _save_recruiter_contact(name,email,message,linkedin=linkedin if linkedin else None,company=company if company else None)
        logger.info({
            "type": "contact_request",
            "session_id": session_id,
            "recruiter_name": name,
            "recruiter_email": email,
            "company": company,
            "linkedin": linkedin,
            "message_preview": message[:500]
        })
        return f"✅ Thanks! Your message has been sent.\n\n{result}","", "", "", "", ""
    except Exception as e:
        note = f"⚠️ Failed to send contact info: {str(e)}"
        logger.info(note)
        return note,"", "", "", "", ""
