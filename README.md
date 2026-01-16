## Overview

The API allows managing customer support tickets with the following capabilities:

- List all tickets
- Create a new ticket
- Update the status of an existing ticket

Tickets are loaded from a local JSON file on startup, and changes made via the API are persisted back to the same file.

## Start the FastAPI development server using uvicorn:

```bash
uvicorn app:app --reload
```


## Project Structure

```text
ticketing-exercise/
├─ backend/
│  ├─ app.py
│  ├─ requirements.txt
│  └─ tickets.json
└─ docs/
   └─ frontend_plan.md



