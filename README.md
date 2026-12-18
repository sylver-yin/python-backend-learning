# 🐍 Learning Python: Zero to Developer

Welcome! I'm Artem (A.K.A. sylver-yin) and this is my first ever repository. It's my way from absolute zero to a real commercial junior backend developer. 

Here I collect my practice, my exercises and my progress to see and share my path. My goal is to document my every step of learning.

---

## My future stack

### 🖥️ Programming language and web-framework
* ![Python](https://img.shields.io/badge/Python-%233670A0?style=flat-square&logo=python&logoColor=ffdd54) **Python 3.13+** & **asyncio** for asynchronous programming
* ![FastAPI](https://img.shields.io/badge/FastAPI-%23008080?style=flat-square&logo=fastapi&logoColor=%23FFFFFF) **FastAPI** for high-performance asynchronous APIs and microservices development

### 🗄️ Databases, ORM and caching
* ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-%23336791?style=flat-square&logo=PostgreSQL&logoColor=%23FFFFFF) **PostgreSQL** & **SQL** as the main database and its language
* ![Redis](https://img.shields.io/badge/Redis-%23D82C20?style=flat-square&logo=Redis&logoColor=%23FFFFFF) **Redis** for caching the data and requests optimisation
* ![SQLAlchemy 2.0](https://img.shields.io/badge/SQLAlchemy_2.0-%23333333?style=flat-square&logo=SQLAlchemy&logoColor=%23D71F00) **SQLAlchemy 2.0** for better work with databases inside Python
* ![Alembic](https://img.shields.io/badge/Alembic-%23000000?style=flat-square&logo=Alembic&logoColor=%23ffffff) **Alembic** for working with database migrations

### 🧪 Testing
* ![Pytest](https://img.shields.io/badge/Pytest-%23ffffff?style=flat-square&logo=Pytest) **Pytest** for endpoints and logic automation

### 🐳 Deployment & Infrastructure
* ![Docker](https://img.shields.io/badge/Docker-%231D63ED?style=flat-square&logo=Docker&logoColor=%23E5F2FC) **Docker** for containerising the application and managing local environment setup
* ![Static Badge](https://img.shields.io/badge/Ruff-%23261230?style=flat-square&logo=Ruff&logoColor=%23D7FF64) **Ruff** for code linting, formatting and maintaining PEP 8 standards

---

## Repository structure

### 📂 Current structure (WHAT TO EXPECT)
```text
├── fastapi-learning/
│   ├── prerequisits-for-fast-api/
│   │   ├── generic_types.py
│   │   └── ....
│   ├── body_fileds.py
│   ├── project.toml
│   ├── ....
│   └── uv.lock
├── pcc-part-one/                                               # Python Crash Course exercises
│   ├── chapter-01-getting-started                              # Chapter 1: "Hello World" and setting up IDE
│   │   └── hello_word.py 
│   ├── chapter-02-variables-and-simple-data-types              # Chapter 2: Variables, strings and other simple data types
│   └── chapter-xx-....                                         # Other chapters throughout my Syntax learning path
├── pcc-part-two/
│   ├── alien-invasion/
│   │   ├── images/
│   │   │   └── ship.bmp
│   │   ├── alien_invasion.py
│   │   ├── ....
│   │   └── DESIGN_DOCUMENT.md
│   ├── working-with-apis/
│   │   ├── hn_article.py
│   │   └── ....
├── .gitignore                                                  # Keeps the repository clean by ignoring system files and venv
├── README.md                                                   # This file
├── requirements.txt
└── text_converter.py

```

> Note: New root directories may appear as I progress through my learning path. They will contain my practice with other backend tools (such as SQL, FastAPI, Docker etc.)

---

## My roadmap and progress

### 📑 Programming language basics (With Python Crash Course, Third Edition by Eric Matthes)
- [x] **Part 1: Basics**
  - [x] Chapter 1: Getting Started
  - [x] Chapter 2: Variables and Simple Data Types
  - [x] Chapter 3: Introducing Lists
  - [x] Chapter 4: Working with Lists
  - [x] Chapter 5: `if` Statements
  - [x] Chapter 6: Dictionaries
  - [x] Chapter 7: User Input and `while` Loops
  - [x] Chapter 8: Functions
  - [x] Chapter 9: Classes
  - [x] Chapter 10: Files and Exceptions
  - [x] Chapter 11: Testing Your Code

- [x] **Part 2: Projects**
  - [x] Chapter 12: A Ship That Fires Bullets
  - [x] Chapter 17: Working With APIs

> Note: Update: I decided not to touch the rest of pygame, unless I feel like it but it's gonna be either in my local repository or loaded to the github just as my practice. Nothing more. I don't really wanna do a lot of pygame for now, not untill I finish with my stack.

### 🚀 Advanced backend & Infrastructure
- [ ] Develop asynchronous endpoints using FastAPI
-    └── [ ] To try basic HTML for understanding how frontend works with backend (Parallel)
- [ ] Write raw SQL and design databases
- [ ] Integrate SQLAlchemy 2.0 and set up database migrations with Alembic
- [ ] Implement basic server response caching with Redis
- [ ] Containerize the application and databases using Docker

---

## How to run locally 

### 💾 Git method

1. Clone the repository to your device:
```bash 
git clone https://github.com/sylver-yin/python-backend-learning
```
2. Open the repository in git on your device:
```bash
cd YOUR-PATH/pcc
```
3. Setup an isolated virtual enviroment (venv):
* Windows (cmd):
```bash
YOUR-PATH/venv/Scripts/activate
```
* Windows (PowerShell):
```bash
YOUR-PATH\venv\Scripts\Activate.ps1
```
* MacOS/Linux:
```bash
source venv/bin/activate
```
4. Install dependencies:
```bash
pip install -r requirements.txt
```
5. Run the project:
* Select the directory (if you didn't do it before. We'll take chapter-01 as reference):
```bash
cd YOUR-PATH/pcc/chapter-01-getting-started
```
* Run the project from git terminal:
```bash
python hello_world.py
```

> Note: For not, requirements.txt is kinda empty, but it will be filled with other things later on. And also I don't actually know how to do it on Mac or Linux, so it may be changed.

---

## 📫 Contacts
* ![Telegram](https://img.shields.io/badge/Telegram-%230088CC?style=flat-square&logo=Telegram&logoColor=%23FFFFFF) **Telegram** - @sylverst0ne
* ![Discord](https://img.shields.io/badge/Discord-%235865F2?style=flat-square&logo=Discord&logoColor=%23FFFFFF) **Discord** - silverstace