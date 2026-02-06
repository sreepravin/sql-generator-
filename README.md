# 🤖 AI Database Assistant - Text to SQL

An intelligent web application that converts natural language questions into SQL queries using Google Gemini AI and executes them against a PostgreSQL database.

## 🌟 Features

- **Natural Language Processing**: Ask questions in plain English
- **AI-Powered**: Uses Google Gemini 2.5 Flash for SQL generation
- **Modern UI**: Beautiful React + Vite frontend with gradient design
- **Secure**: Blocks dangerous SQL operations (DROP, DELETE, UPDATE, etc.)
- **Real-time Results**: Instant query execution and table display
- **Colorful Tables**: Bright, eye-catching data visualization

## 🛠️ Tech Stack

### Backend
- Python 3.13
- Flask (REST API)
- SQLAlchemy (Database ORM)
- PostgreSQL (Database)
- Google Gemini AI (LLM)
- Pandas (Data processing)

### Frontend
- React 18
- Vite (Build tool)
- Modern CSS with gradients

## 📋 Prerequisites

- Python 3.13+
- PostgreSQL database
- Node.js 18+
- Google Gemini API key

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/sreepravin/sql-generator-.git
cd sql-generator-
```

### 2. Backend Setup

```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate

# Install dependencies
pip install flask flask-cors sqlalchemy psycopg2 pandas python-dotenv google-genai
```

### 3. Database Configuration

Update `db.py` with your PostgreSQL credentials:

```python
engine = create_engine("postgresql://username:password@localhost:5432/dbname")
```

### 4. Environment Variables

Create a `.env` file:

```
GEMINI_API_KEY=your_gemini_api_key_here
```

### 5. Frontend Setup

```bash
cd frontend
npm install
```

## 🎯 Usage

### Start Backend Server

```bash
python api_server.py
```

Backend runs on: `http://localhost:5000`

### Start Frontend

```bash
cd frontend
npm run dev
```

Frontend runs on: `http://localhost:5173/` (or 5174 if 5173 is in use)

### Example Queries

- "Show all records"
- "Find smokers with charges over 20000"
- "Average BMI by region"
- "Show people older than 50"

## 📁 Project Structure

```
sree_pro/
├── frontend/               # React frontend
│   ├── src/
│   │   ├── App.jsx        # Main component
│   │   ├── App.css        # Styles
│   │   └── main.jsx       # Entry point
│   ├── index.html
│   └── package.json
├── api_server.py          # Flask REST API
├── controller.py          # Request processing logic
├── llm_model.py          # Gemini AI integration
├── security.py           # SQL security validation
├── executor.py           # Query execution
├── db.py                 # Database connection
├── .env                  # Environment variables
└── README.md
```

## 🔒 Security Features

- Blocks dangerous SQL operations (DROP, DELETE, UPDATE, ALTER, TRUNCATE)
- Read-only SELECT queries only
- CORS protection
- Input validation

## 🎨 Customization

### Update Database Schema

Edit the schema in `llm_model.py`:

```python
schema = """
Table: your_table
Columns:
- column1 (type): description
- column2 (type): description
"""
```

### Change UI Colors

Modify `frontend/src/App.css` for custom styling.

## 📝 License

MIT License

## 👨‍💻 Author

**Sree Pravin**
- Email: sreepravin103@gmail.com
- GitHub: [@sreepravin](https://github.com/sreepravin)

## 🙏 Acknowledgments

- Google Gemini AI for natural language processing
- React and Vite for the frontend framework
- Flask for the backend API
