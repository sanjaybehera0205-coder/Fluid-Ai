import uuid
from app.data.mock_data import EMPLOYEES, TICKETS

# Business logic functions for employee lookup and ticket management
def fetch_employee(employee_id):
    if not employee_id:
        return None
    return EMPLOYEES.get(employee_id.upper())

# Ticket management functions
def create_ticket(issue):
    ticket = {
        "ticket_id": "TCK-" + str(uuid.uuid4())[:8].upper(),
        "issue": issue,
        "status": "Created"
    }

    TICKETS.append(ticket)

    return ticket

# Function to retrieve all tickets
def get_all_tickets():
    return TICKETS