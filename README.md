# AI Enterprise Assistant

This project was built as part of the **Fluid AI – AI Solutions Engineer Assignment**.

The goal was to build a simple AI-powered enterprise assistant that can understand user questions, identify the user's intent using an LLM, and perform basic business actions through a FastAPI API.


## Features

* FastAPI REST API
* Groq LLM (Llama 3.1) for intent understanding
* Employee information lookup
* Ticket creation
* Mock enterprise data
* Request validation using Pydantic
* Error handling with fallback logic
* Interactive Swagger documentation


## Project Structure

fluid-ai-assistant/
│
├── app/
│   ├── main.py
│   ├── models/
│   │   └── request_models.py
│   ├── services/
│   │   ├── ai_service.py
│   │   └── business_service.py
│   └── data/
│       └── mock_data.py
│
├── .env
├── requirements.txt
└── README.md


## How it works

1. The user sends a question to the `/ask` endpoint.
2. The request is validated using Pydantic.
3. The question is sent to the Groq LLM.
4. The LLM identifies the user's intent (employee lookup or ticket creation).
5. Based on the detected intent, the backend calls the appropriate business function.
6. A JSON response is returned to the user.

Flow:


User
   │
   ▼
POST /ask
   │
   ▼
FastAPI
   │
   ▼
Groq LLM
   │
   ▼
Intent Detection
   │
   ├── Employee Lookup
   └── Create Ticket
   │
   ▼
Response



## API

### POST `/ask`

Example Request


{
    "question": "Show details of employee E101"
}


Example Response


{
    "success": true,
    "intent": "fetch_employee",
    "data": {
        "employee_id": "E101",
        "name": "Rahul Sharma",
        "department": "IT",
        "email": "rahul@company.com",
        "status": "Active"
    }
}



## Business Actions

### Employee Lookup

Example:


Show details of employee E101


Returns employee information from the mock database.

### Create Ticket

Example:


My laptop is not charging. Please create a ticket.


Creates a support ticket with a unique ticket ID.



## Engineering Improvement

I added **error handling with fallback logic**.

If the LLM fails or is unavailable, the application falls back to a simple intent detection mechanism so the API can still process common requests instead of returning an error.

This makes the application more reliable.



## Running the Project

   1- Install dependencies: pip install -r requirements.txt

   2- Start the server: python -m uvicorn app.main:app --reload

   3- Open Swagger UI: http://127.0.0.1:8000/docs



## Sample Requests

Employee lookup


    {
        "question": "Show details of employee E101"
    }


    Create a ticket

    {
        "question": "My laptop is not charging. Please create a ticket."
    }


    Invalid request


    {
        "question": "Show employee details"
    }


The API asks the user for the missing employee ID instead of failing.



## Challenges

Initially, I integrated the project with the Gemini API. During testing, I ran into quota limitations, so I switched to Groq for the LLM integration and added fallback logic to make the application more reliable.



## Future Improvements

If I had more time, I would add:

* Database integration
* Authentication
* Conversation memory
* RAG using company documents
* Docker support
* Unit tests



## Author

**Sanjay Behera**
