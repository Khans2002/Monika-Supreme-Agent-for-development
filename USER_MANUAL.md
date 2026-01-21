# 👩‍💻 MONIKA AGENT (SUPREME INTELLIGENCE EDITION)
**Version:** V1.0 (Trainer Build)
**Location:** `/Volumes/Dr.Khans/Sameer Khan LocalAI /Monika_Agent_Trainer`

## 🌟 Overview
Monika Supreme is an autonomous "Full-Stack Developer Agent" designed to handle the entire software lifecycle. Unlike basic chatbots, she has:
1.  **Memory**: Remembers project context via `.monika/context.json`.
2.  **Vision**: Knows how to structure professional projects (`blueprints`).
3.  **Self-Correction**: Learns from errors and updates her own rules (`feedback_loop`).

## 🚀 How to Use

### 1. The Interactive Mode (Easiest)
Simply run the master script:
```bash
python3 monika.py
```
*Follow the on-screen menu to Build or Improve projects.*

### 2. Command Line Mode (Fastest)

#### A. Build a New Project
Create a complete folder structure, config files, and starter code instantly.
```bash
python3 monika.py build MyNewApp web_modern
```
*Available Types: `web_modern`, `python_pro`, `simple_tool`*

#### B. Improve / Code
Ask Monika to write code within an existing project. She will remember the context.
```bash
python3 monika.py improve ./MyNewApp "Add a dark mode toggle to the navbar"
```

## 🧠 The Intelligence System
Monika is built on 4 pillars:
1.  **Select the Architect**: `Project_Architect.py` (Constructs folders).
2.  **Consult the Memory**: `Context_Manager.py` (Reads history).
3.  **Apply Logic**: `Code_Generator.py` (Think-step-by-step).
4.  **Learn**: `Feedback_Learning.py` (Records errors & fixes).

## 🛠️ Customizing Knowledge
- **Project Blueprints**: Edit `knowledge/blueprints/project_structures.json` to change default templates.
- **Learned Rules**: View `knowledge/learned_rules.json` to see what she has learned.
