# 🧠 AI-Powered Brand Analysis System (LangChain Module)

## 📌 Project Overview

This project implements a **LangChain-based Brand Analysis System** that extracts structured brand intelligence from a website.

The system takes a **website URL**, scrapes content, and uses **LLM-powered agents** to analyze and generate:

* Brand Identity
* Target Audience
* Products/Services
* Brand Tone & Style

Additionally, it generates:

* Product marketing content
* Social media captions

---

## 🚀 Objectives

* Build a modular **agent-based AI system**
* Use **LangChain + LLM (Gemini)** for structured analysis
* Convert unstructured website data into **usable JSON output**
* Demonstrate real-world **AI automation workflow**

---

## 🏗️ System Architecture

The system follows a **multi-agent architecture**:

```
Input URL
   │
   ▼
Web Scraper Tool
   │
   ▼
Text Chunking Tool
   │
   ▼
Main Agent (Orchestrator)
   │
   ├── Brand Identity Agent
   ├── Target Audience Agent
   ├── Products Agent
   └── Brand Tone Agent
   │
   ▼
Validation Tool
   │
   ▼
Structured JSON Output
```

---

## ⚙️ Tech Stack

* Python
* LangChain
* Gemini (Google Generative AI)
* BeautifulSoup (Web Scraping)
* Pydantic (Validation)

---

## 📁 Project Structure

```
project/
│
├── agents/
│   ├── main_agent.py
│   ├── brand_identity_agent.py
│   ├── target_audience_agent.py
│   ├── products_agent.py
│   └── tone_agent.py
│
├── tools/
│   ├── scraper.py
│   ├── chunker.py
│   └── validator.py
│
├── utils/
│   └── json_parser.py
|
│── api/
│   └── routes.py
|
├── config/
│   └── settings.py
│
|── app.py
├── main.py
└── .env
```

---

## 🔄 Workflow (Step-by-Step)

### 1. Input

User provides a website URL.

---

### 2. Web Scraping

The system scrapes:

* Homepage content
* First page data
* 5 individual product pages

Tool used:

```python
web_scraper(url)
```

---

### 3. Text Chunking

Large text is split into smaller chunks to fit LLM limits.

```python
chunk_text(text)
```

---

### 4. Main Agent (Orchestrator)

The **Main Agent** coordinates the workflow:

* Calls tools
* Sends instructions to sub-agents
* Aggregates results

---

### 5. Sub-Agent Processing

Each agent performs a specialized task:

---

#### 🔹 Brand Identity Agent

Extracts:

* Brand Name
* Mission
* Unique Selling Points (USP)

---

#### 🔹 Target Audience Agent

Identifies:

* Age Group
* Customer Type
* Geographic Focus

---

#### 🔹 Products Agent

Extracts:

* Product Name
* Features
* Marketing Post Content
* Social Media Captions (max 3)

---

#### 🔹 Brand Tone Agent

Analyzes:

* Tone (formal, playful, etc.)
* Writing Style

---

### 6. JSON Parsing & Cleaning

Since LLM output may not always be valid JSON:

* Markdown is removed
* Output is safely parsed

```python
safe_json_loads()
```

---

### 7. Validation

Final output is validated using **Pydantic schema** to ensure correctness.

---

## 📤 Output Format

Example:

```json
{
  "brand_identity": {
    "brand_name": "...",
    "mission": "...",
    "usp": ["...", "..."]
  },
  "target_audience": {
    "age_group": "...",
    "customer_type": ["..."],
    "geographic_focus": ["..."]
  },
  "products_services": [
    {
      "name": "...",
      "features": ["..."],
      "post_content": "...",
      "captions": ["...", "...", "..."]
    }
  ],
  "brand_tone": {
    "tone": "...",
    "style": "..."
  }
}
```

---

## ⚠️ Challenges Faced

* ❌ Websites blocking scraping (timeouts, bot protection)
* ❌ LLM returning invalid JSON
* ❌ Handling large text inputs

---

## ✅ Solutions Implemented

* ✔ Added request headers to scraper
* ✔ Implemented text chunking
* ✔ Built safe JSON parser
* ✔ Added strict prompt rules
* ✔ Used schema validation

---

## 🔥 Key Features

* Multi-agent architecture
* Modular and scalable design
* Real-world AI automation pipeline
* Structured output for downstream use

---

## 🧪 How to Run

### 1. Create virtual environment

```bash
python -m venv venv
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Add API key

Create `.env` file:

```
GEMINI_API_KEY=your_api_key
```

### 4. Run project

```bash
python main.py
```

---

## 🎯 Future Improvements

* Multi-page crawling (About, Products, Blog)
* Better scraping using Firecrawl or Playwright
* Multi-chunk aggregation (improve accuracy)
* Add SEO keyword generation
* Integrate with automation tools (n8n)

---

## 👨‍💻 Author

**Munazer Montasir Akash**
CSE Graduate | AI & Software Developer

---

## ⭐ Conclusion

This project demonstrates how **LangChain and LLMs** can be used to transform raw website data into **structured business intelligence**, enabling automated marketing and brand understanding.

---
