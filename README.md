
# 🧩 AI Software Engineering & Integration Portfolio

This repository showcases my **AI Software Engineering & Integration** journey — focused on building, securing, and deploying production-grade **AI backend systems** using FastAPI, JWT, and GenAI APIs.
Each project highlights **practical backend integration**, **modular architecture**, and **real-world deployable outcomes** combining ML, LLMs, and microservices.

---

## 📘 Overview

| Phase | Focus Area                | Key Outputs                        | Repository Path             |
| ----- | ------------------------- | ---------------------------------- | --------------------------- |
| 1     | FastAPI Basics & REST API | API Endpoints (GET, POST)          | `/fastapi_basics_demo`      |
| 2     | ML Model Serving          | Predictive API using Joblib Model  | `/ml_api_fastapi_demo`      |
| 3     | Authentication System     | JWT-secured API Access             | `/auth_middleware_demo`     |
| 4     | Middleware & Validation   | Request Logging + Error Handling   | `/middleware_error_demo`    |
| 5     | API Testing               | Pytest + Postman Suite             | `/api_testing_demo`         |
| 6     | API Documentation         | Swagger & OpenAPI Integration      | `/swagger_openapi_demo`     |
| 7     | LLM Integration           | Chat Route with OpenAI/Gemini      | `/llm_api_integration_demo` |
| 8     | Modular Architecture      | Microservice-style FastAPI Backend | `/modular_backend_refactor` |
| 9     | Unified AI Backend System | Combined ML + LLM + Auth System    | `/ai_backend_system`        |

---

## 🧠 Highlight Projects

### **1. FastAPI Basics — REST API Fundamentals**

**Goal:** Learn the foundation of FastAPI — creating routes, handling requests, and returning JSON responses.

**Tech Stack:** FastAPI, Uvicorn
**Key Steps:**

* Implemented `/` (GET) and `/submit` (POST) endpoints
* Practiced request/response handling and local testing

**Files:** `main.py`
**Outcome:** Gained practical understanding of REST API design and testing using FastAPI.

---

### **2. ML Model Serving — Predictive API**

**Goal:** Integrate a saved ML model (Titanic or Digit Recognizer) into an API for real-time prediction.

**Tech Stack:** FastAPI, scikit-learn, joblib
**Pipeline:**

* Load model via `joblib.load()`
* Create `/predict` endpoint accepting JSON input
* Return prediction as API response

**Files:** `ml_api_fastapi_demo/main.py`, `model.pkl`
**Outcome:** Built a functional ML inference API deployable on cloud servers.

---

### **3. Authentication System — JWT / OAuth2**

**Goal:** Implement token-based authentication for API routes.

**Tech Stack:** FastAPI, PyJWT
**Features:**

* `/auth/login` issues JWT token
* JWT-protected routes with middleware validation
* Unauthorized access returns structured error JSON

**Files:** `auth_routes.py`, `jwt_handler.py`, `auth_bearer.py`
**Outcome:** Achieved secure API access pattern suitable for enterprise-grade services.

---

### **4. Middleware, Logging & Error Handling**

**Goal:** Enhance backend observability and reliability.

**Tech Stack:** FastAPI Middleware, Pydantic Validation
**Pipeline:**

* Custom middleware logs request duration
* Centralized error handling for invalid data
* Schema validation with Pydantic models

**Files:** `middleware_error_demo/main.py`
**Outcome:** Implemented a robust, production-ready request pipeline with clean error control.

---

### **5. API Testing — pytest + Postman**

**Goal:** Automate endpoint testing and manual verification.

**Tech Stack:** pytest, Postman
**Tests:**

* Validate `/predict` response status (200 OK)
* Assert schema keys in output
* Manual request collection for all routes

**Files:** `test_main.py`, `postman_collection.json`
**Outcome:** Established a reliable QA foundation for CI/CD workflows.

---

### **6. API Documentation — Swagger & ReDoc**

**Goal:** Generate auto-documentation for APIs.

**Tech Stack:** FastAPI Docs (Swagger UI, ReDoc)
**Steps:**

* Access `/docs` and `/redoc` routes
* Add model schemas and field descriptions
* Auto-generated OpenAPI spec

**Outcome:** Delivered developer-friendly API documentation ready for external integration.

---

### **7. LLM Integration — GenAI API Connection**

**Goal:** Integrate OpenAI / Gemini APIs into backend systems.

**Tech Stack:** OpenAI Python SDK / Google Generative AI
**Features:**

* `/chat` route accepts prompt input
* Calls LLM API and returns model response
* JSON-based chat output for easy frontend integration

**Files:** `llm_api_integration_demo/main.py`
**Outcome:** Created a unified AI backend that connects external LLM services.

---

### **8. Modular Architecture — Microservices Refactor**

**Goal:** Restructure backend into maintainable, reusable modules.

**Architecture:**

```
/routes → API endpoints  
/models → Pydantic schemas  
/services → ML + LLM logic  
/auth → JWT & middleware  
```

**Outcome:** Transitioned from monolithic to modular design — scalable for production and team development.

---

### **9. Unified AI Backend System — ML + LLM + Auth Integration**

**Goal:** Build a complete backend that merges ML prediction, LLM chat, and authentication.

**Tech Stack:** FastAPI, OpenAI API, JWT, scikit-learn
**Features:**

* `/auth/login` → JWT generation
* `/predict` → ML model serving
* `/chat` → LLM-powered responses
* Middleware-protected routes

**Files:**
`main.py`, `/routes`, `/auth`, `/services`, `/models`

**Outcome:** Production-style backend ready for cloud deployment — demonstrating complete AI software integration.

---

## 🧰 Tools & Frameworks Used

* **Backend Frameworks:** FastAPI, Uvicorn
* **Security:** PyJWT, OAuth2, Custom Middleware
* **ML Integration:** scikit-learn, joblib
* **LLM APIs:** OpenAI / Gemini API
* **Testing & Documentation:** pytest, Swagger UI, ReDoc
* **Dev Tools:** VS Code, Postman, GitHub
* **Languages:** Python 3.10+

---

## 🚀 Final Unified System Diagram

```
+-------------------------+
|   Client / Frontend     |
+-----------+-------------+
            |
            v
+-----------+--------------+
| FastAPI Backend          |
|--------------------------|
| /auth/login   -> JWT     |
| /predict      -> ML API  |
| /chat         -> LLM API |
+--------------------------+
            |
            v
+-----------+-------------+
|   External Services     |
| (Gemini / OpenAI APIs)  |
+-------------------------+
```

---

## 📈 Insights Summary

* Mastered **FastAPI** for building modular, production-ready backends.
* Integrated **ML and LLM models** seamlessly within secure API systems.
* Built **JWT-based authentication**, **middleware**, and **automated testing** workflows.
* Designed **microservice-style architecture** for scalability and maintainability.
* Developed **deployable AI backend prototypes** suitable for real-world integration.

---

## ⚙️ Setup Instructions

```bash
git clone https://github.com/yashdesai023/ai-software-integration.git
cd ai-software-integration
pip install -r requirements.txt
```

### Run Locally

```bash
uvicorn main:app --reload
```

### Access:

* **Docs:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
* **ReDoc:** [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)
* **Auth Login:** POST `/auth/login`
* **Predict:** POST `/predict`
* **Chat:** POST `/chat`

---

##  **Author:**
### Hi, I'm Yash Desai  

**Generative AI & LLM Engineer | Java • Python • Spring Boot | Exploring DevOps & SDET | Building Scalable AI Solutions**  

With a strong foundation in **Java backend engineering** and a growing expertise in **Generative AI**, I specialize in building intelligent, production-ready applications that merge the **robustness of enterprise systems** with the **innovation of Large Language Models (LLMs)**.  

I thrive on designing solutions that are **scalable, impactful, and deployment-ready**—bridging backend reliability with AI innovation to deliver **real-world value** for businesses and communities. 

#### 🔥 **About Me**
* 🎓 CSE Student specializing in Artificial Intelligence
* 💻 Experienced in Java | Spring Boot | SQL | Backend Systems
* 🤖 Building applied Generative AI & LLM projects with Python, LangChain & TensorFlow
* ⚙️ Exploring DevOps & SDET practices (CI/CD, Docker, Jenkins, Testing)
* 🌍 Goal: To stand at the intersection of enterprise engineering & AI by delivering scalable, intelligent solutions

<p align="center">
  <a href="https://www.linkedin.com/in/yash-s-desai-/">
    <img src="https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/>
  </a>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://github.com/yashdesai023">
    <img src="https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white" alt="GitHub"/>
  </a>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <a href="mailto:desaisyash1000@gmail.com">
    <img src="https://img.shields.io/badge/Gmail-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Gmail"/>
  </a>
</p>



