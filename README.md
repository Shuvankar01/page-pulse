# ⚡ Page Pulse

**Instant SEO and Accessibility Auditing for Any Website**

Page Pulse is a full-stack web application that audits any public website URL and generates an instant SEO, accessibility, and performance report. It analyses important webpage metrics such as HTTP status, response time, page title, meta description, heading structure, missing image ALT attributes, redirect information, and content type through a FastAPI backend and a modern React frontend.

This project was developed as part of the **Digital Heroes Software Development Internship Assessment**.

---

# 📖 Overview

The objective of Page Pulse is to demonstrate modern full-stack software development by building a production-ready website auditing tool with:

- Clean API design
- Robust error handling
- Modular architecture
- Responsive user interface
- Maintainable codebase
- Automated testing

The application accepts any public website URL, performs a live audit, and returns meaningful SEO and accessibility insights in a clean dashboard.

---

# ✨ Features

## Website Audit

- Audit any publicly accessible website
- Instant analysis
- Live HTTP request handling

## SEO Analysis

- HTTP Status Code
- Response Time
- Page Title
- Meta Description
- H1 Count
- Approximate Word Count

## Accessibility Analysis

- Images missing ALT attributes
- Content-Type detection

## Redirect Analysis

- Final URL
- Redirect detection
- Redirect count

## User Experience

- Modern responsive UI
- Dark / Light theme
- Theme persistence using LocalStorage
- Recent Audit History
- Copy JSON results
- Keyboard accessibility
- Mobile-friendly design

## Error Handling

Gracefully handles:

- Invalid URLs
- Timeout errors
- SSL errors
- DNS failures
- Redirect loops
- Non-HTML responses

The application always returns meaningful error messages without crashing.

---

# 🛠 Tech Stack

## Backend

- Python
- FastAPI
- Pydantic
- HTTPX
- BeautifulSoup4
- Pytest

## Frontend

- React
- Vite
- Axios
- CSS3

## Development Tools

- Git
- GitHub
- VS Code

---

# 📂 Project Structure

```
page-pulse/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── audit.py
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   └── exceptions.py
│   │   ├── models/
│   │   │   ├── request.py
│   │   │   └── response.py
│   │   ├── services/
│   │   │   ├── fetcher.py
│   │   │   └── parser.py
│   │   ├── utils/
│   │   │   └── validators.py
│   │   └── main.py
│   │
│   ├── tests/
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── services/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.jsx
│   │
│   ├── package.json
│   └── index.html
│
└── README.md
```

The project follows a modular architecture that separates API routes, business logic, models, utilities, configuration, and frontend components for better maintainability and scalability.

---

# 🚀 Installation

## Prerequisites

- Python 3.10+
- Node.js 18+
- npm

---

## Clone Repository

```bash
git clone <repository-url>

cd page-pulse
```

---

## Backend Setup

```bash
cd backend

python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### macOS / Linux

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Start the server

```bash
uvicorn app.main:app --reload
```

Backend runs at

```
http://127.0.0.1:8000
```

---

## Frontend Setup

```bash
cd frontend

npm install

npm run dev
```

Frontend runs at

```
http://localhost:5173
```

---

# 📡 API

## POST `/api/audit`

Audits any website and returns an SEO report.

### Request

```json
{
  "url": "https://example.com"
}
```

---

### Success Response

```json
{
  "url": "https://example.com",
  "status": 200,
  "response_time_ms": 342.51,
  "title": "Example Domain",
  "meta_description": "",
  "h1_count": 1,
  "images_missing_alt": 0,
  "word_count": 28,
  "final_url": "https://example.com",
  "redirected": false,
  "redirect_count": 0,
  "content_type": "text/html; charset=utf-8"
}
```

---

### Error Responses

| Status | Description |
|---------|-------------|
| 400 | Invalid Request |
| 415 | Non-HTML Response |
| 422 | Invalid URL |
| 502 | Website Unreachable / DNS Failure |
| 504 | Request Timeout |
| 508 | Too Many Redirects |

---

# 🧪 Testing

Run all backend tests:

```bash
cd backend

python -m pytest
```

The test suite covers:

- URL validation
- HTML parsing
- Page title extraction
- Meta description extraction
- H1 counting
- Missing ALT detection
- Word counting
- Script/style exclusion
- Invalid URL handling
- Timeout handling
- Non-HTML responses

---

# 💡 Design Decisions

## 1. FastAPI

FastAPI was selected because it provides automatic request validation, asynchronous request handling, excellent performance, and interactive API documentation using OpenAPI.

---

## 2. BeautifulSoup

BeautifulSoup offers reliable HTML parsing while keeping the implementation simple, readable, and easy to maintain.

---

## 3. React + Vite

React with Vite was chosen to create a fast, responsive, and maintainable frontend while keeping the backend and frontend completely separated.

---

# 📸 Screenshots


### Home Page

![Home](docs\screenshots\home.png)

### Audit Results

![Results](\docs\screenshots\audit-result.png)

### Recent-Audits

![History](docs\screenshots\Recent-Audits.png)

---

# 🚀 Deployment Guide

> **Note:** The project is configured and ready for deployment on Render (backend) and Vercel (frontend). The following steps describe the recommended deployment configuration.

## Backend (Render)

Root Directory

```
backend
```

Build Command

```bash
pip install -r requirements.txt
```

Start Command

```bash
uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

---

## Frontend (Vercel)

Root Directory

```
frontend
```

Build Command

```bash
npm run build
```

Output Directory

```
dist
```

---

## Environment Variables

| Variable | Description |
|----------|-------------|
| CORS_ORIGINS | Allowed frontend origins |

---

# 🔮 Future Improvements

Possible future enhancements include:

- Lighthouse integration
- PDF export
- Batch website auditing
- User authentication
- Historical analytics
- Database storage
- Broken link detection
- Performance grading
- Multi-page website crawling

---

# 🤖 AI Usage

AI tools were used to assist with brainstorming the application architecture, reviewing API design, refining user interface ideas, and identifying edge cases. All implementation, integration, debugging, testing, and final engineering decisions were completed manually to ensure the application met the assignment requirements.

---

# 🙏 Acknowledgement

This project was developed as part of the **Digital Heroes Software Development Internship Assessment**.

Required footer credit included in the application:

**Built for Digital Heroes Training Task**

---

# 👨‍💻 Author

**Shuvankar Sahoo**

B.Tech Computer Science & Engineering

GitHub: https://github.com/Shuvankar01