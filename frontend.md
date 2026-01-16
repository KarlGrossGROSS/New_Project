# Frontend Design & Integration Plan

This document describes a simple frontend design for the Ticketing API implemented in the backend.  
The goal is to provide a minimal, clear MVP frontend that demonstrates correct API integration and sensible UI structure, without over-engineering.

---

## 1. Frontend Scope

The frontend reflects the capabilities of the backend API exactly.  
It supports the following user actions:

- View all existing tickets
- Create a new ticket
- Update the status of an existing ticket

No additional features (authentication, pagination, filtering, deletion) are included, as they are not supported by the backend and are out of scope for this exercise.

---

## 2. Pages and Components

The frontend can be implemented as a single-page application with one main page.

### Tickets Page

This page contains all functionality.

**Components:**

#### TicketList
- Displays a list of all tickets
- Shows:
  - Title
  - Description
  - Status
  - Creation timestamp (formatted for readability)
- Data source: `GET /tickets`

#### TicketStatusControl
- Rendered per ticket
- Dropdown with the values:
  - `open`
  - `in_progress`
  - `closed`
- On change, updates the ticket status using:
  - `PATCH /tickets/{id}`

#### CreateTicketForm
- Input fields:
  - Title
  - Description
- On submit:
  - Calls `POST /tickets`
  - Refreshes the ticket list on success

No routing is required.

---

## 3. Technology Stack

A simple and commonly used stack is sufficient:

- React (SPA)
- TypeScript
- Fetch API for HTTP requests
- Basic CSS or a minimal styling solution

This stack is chosen to keep the project lightweight and easy to understand while still reflecting real-world practices.

---

## 4. API Communication

The frontend communicates with the backend using JSON over HTTP.

### Endpoints used

| Action              | Method | Endpoint             |
|---------------------|--------|----------------------|
| Fetch tickets       | GET    | /tickets             |
| Create ticket       | POST   | /tickets             |
| Update ticket state | PATCH  | /tickets/{id}        |

All requests use `Content-Type: application/json`.

The frontend treats the backend as the source of truth and re-fetches the ticket list after creating or updating tickets.

---

## 5. Loading States

Loading states are handled explicitly:

- Initial ticket loading:
  - Show a loading indicator while `GET /tickets` is in progress
- Ticket creation:
  - Disable the submit button while the request is in progress
- Ticket status update:
  - Disable the status selector for the affected ticket during the update

---

## 6. Error Handling

Basic error handling is implemented:

- If an API request fails:
  - Display a user-friendly error message (e.g. “Failed to load tickets”)
- No advanced retry or recovery logic is implemented, as this is out of scope for an MVP

Backend validation errors (HTTP 422) and not-found errors (HTTP 404) are handled generically.

---

## 7. Form Validation

Client-side validation mirrors backend requirements:

- Title: required
- Description: required

The submit button is disabled if required fields are empty.  
The backend remains responsible for final validation.

---

## 8. State Management

State is managed locally using React state:

- Ticket list
- Loading indicators
- Error messages

No global state management library is used, as the application is small.

---

## 9. Project Structure (Example)

```text
frontend/
├─ src/
│  ├─ api.ts
│  ├─ types.ts
│  ├─ TicketsPage.tsx
│  ├─ components/
│  │  ├─ TicketList.tsx
│  │  ├─ TicketStatusControl.tsx
│  │  └─ CreateTicketForm.tsx
│  └─ main.tsx
s