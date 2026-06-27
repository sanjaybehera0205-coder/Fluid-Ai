from fastapi import FastAPI
from app.models.request_models import AskRequest
from app.services.ai_service import analyze_question
from app.services.business_service import (fetch_employee, create_ticket, get_all_tickets)

# application instance
app = FastAPI(
    title="AI Enterprise Assistant"
)

# home endpoint to check if the API is running
@app.get("/")
def home():
    return {
        "message": "AI Enterprise Assistant Running"
    }


# ask endpoint to handle user questions
@app.post("/ask")
def ask(request: AskRequest):
    result = analyze_question(request.question)
    # print("\nAI Result:", result)
    intent = result.get("intent")
    # Employee Lookup
    if intent == "fetch_employee":
        employee_id = result.get("employee_id")
        # Employee ID not provided
        if not employee_id:
            return {
                "success": False,
                "intent": "fetch_employee",
                "message": "Please provide an employee ID (e.g., E101, E102, or E103)."
            }

        employee = fetch_employee(employee_id)

        # Employee not found
        if not employee:
            return {
                "success": False,
                "intent": "fetch_employee",
                "message": f"No employee found with ID '{employee_id}'."
            }

        return {
            "success": True,
            "intent": "fetch_employee",
            "message": "Employee details retrieved successfully.",
            "data": employee
        }

    # Ticket Creation
    elif intent == "create_ticket":
        issue = result.get("issue")
        # Issue not provided
        if not issue:
            return {
                "success": False,
                "intent": "create_ticket",
                "message": "Please describe the issue before creating a ticket."
            }

        ticket = create_ticket(issue)

        return {
            "success": True,
            "intent": "create_ticket",
            "message": "Ticket created successfully.",
            "data": ticket
        }

    # Unknown Intent
    return {
        "success": False,
        "intent": "unknown",
        "message": "Sorry, I couldn't understand your request. Try asking about an employee or creating a ticket."
    }
# endpoint to fetch all tickets
@app.get("/tickets")
def tickets():
    return get_all_tickets()