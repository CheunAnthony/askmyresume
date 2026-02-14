from typing import List, Dict, Any, Optional
from agents import Agent, Runner, trace, function_tool
from rag.retriever import ResumeRetriever
from local_agents.escalation_agent import EscalationAgent
from local_agents.prompt import get_system_prompt
import os

retriever = ResumeRetriever()
escalation_agent = EscalationAgent(confidence_threshold=0.65)


@function_tool
def retrieve_resume_context(query:str,top_k:int) ->  Dict[str, Any]:

    chunks = retriever.retrieve(query=query,top_k=top_k)

    if not chunks:
        return {
            "confidence":0.0,
            "chunks": []
        }
    
    top_score = chunks[0]["score"]

    return {
        "confident": float(top_score),
        "chunks": chunks
    }


@function_tool
def notify_candidate(question: str, draft_answer: str, confidence: float) -> str:
    escalation_agent.notify(question,draft_answer,confidence)
    return "Candidate have been notify via push + email"

@function_tool
def save_recruiter_contact(name:str,email:str,message:str,linkedin:Optional[str]=None,company:Optional[str]=None) -> str:
    
    summary = (
        f"📩 New recruiter contact request\n\n"
        f"Name: {name}\n"
        f"Email: {email}\n"
        f"Company: {company or 'N/A'}\n"
        f"LinkedIn: {linkedin or 'N/A'}\n\n"
        f"Message:\n{message}\n"
    )

    title = "Recruiter contact request"
    escalation_agent.pushover.send(title=title,message=summary,priority=1)
    escalation_agent.sendgrid.send_email(subject=title,content=summary)

    return "Recruiter contact info received. Cheun Da has been notified."


def _save_recruiter_contact(name:str,email:str,message:str,linkedin:Optional[str]=None,company:Optional[str]=None) -> str:
    
    summary = (
        f"📩 New recruiter contact request\n\n"
        f"Name: {name}\n"
        f"Email: {email}\n"
        f"Company: {company or 'N/A'}\n"
        f"LinkedIn: {linkedin or 'N/A'}\n\n"
        f"Message:\n{message}\n"
    )

    title = "Recruiter contact request"
    escalation_agent.pushover.send(title=title,message=summary,priority=1)
    escalation_agent.sendgrid.send_email(subject=title,content=summary)

    return "Recruiter contact info received. Cheun Da has been notified."

resume_agent = Agent(
    name="Resume Aware LLM Chatbot",
     model="gpt-4o-mini",
     instructions = get_system_prompt(),
     tools=[retrieve_resume_context,notify_candidate,save_recruiter_contact]
)

async def answer_resume_question(question:str):
    with trace("resume-agent-stream"):
        result = Runner.run_streamed(resume_agent,input=question)
    
        async for event in result.stream_events():

            if event.type != "raw_response_event":
                continue

            data = event.data
            event_type = getattr(data, "type", None)

            if event_type == "response.output_text.delta":
                yield data.delta
            
            #print(f"type: {event.type}")
            #print(f"event: {event}")
            #if event.type == "final_output_delta":
            #    yield event.delta
    
    
