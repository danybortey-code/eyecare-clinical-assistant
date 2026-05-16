# 👁️ Clinical Eyecare Assistant

## 🧠 A Multi-Agent Clinical Decision-Support System for Ophthalmic Triage

The **Clinical Eyecare Assistant** is an interactive decision-support application that simulates how optometrists and ophthalmologists synthesize information from patient symptoms, structural imaging, and functional testing to guide clinical decision-making.

The system integrates:

- **Symptoms** (subjective patient complaints)
- **OCT reports** (Optical Coherence Tomography; structural retinal and optic nerve data)
- **Visual Field Tests (VFT)** (functional assessment of visual loss)

into a unified, explainable clinical workflow.

Unlike a traditional chatbot, this application is designed as a **workflow-based multi-agent system** that produces structured, transparent, and clinically meaningful outputs.

---

## 🎯 Project Motivation

Clinical decisions in eyecare are rarely based on a single piece of information.

For example, evaluating a glaucoma suspect may require:

- Symptoms such as blurry vision or eye pain
- OCT evidence of RNFL or GCC thinning
- Visual field defects
- Clinical context and urgency assessment

Most educational tools handle these inputs independently.

This project explores how a **modular AI architecture** can combine multiple clinical signals into a coherent reasoning process that mirrors real-world practice.

---

## 🚀 Key Features

### 🩺 Structured Patient Intake
- Collects symptom descriptions and contextual information
- Detects urgent ophthalmic red flags
- Assigns clinical urgency levels

### 📤 OCT & VFT Interpretation
- Accepts image and PDF uploads
- Extracts text using OCR (Tesseract)
- Interprets common clinical findings

### 🔗 Multi-Agent Reasoning
- Specialized agents analyze individual data sources
- Outputs are integrated into a single clinical assessment

### 📊 Clinical Dashboard
- Displays concern level, score, confidence, reasoning, and action plan

### 🤖 Local LLM Explanation Layer
- Uses Ollama (`llama3.2`) to generate patient-friendly or clinician-focused explanations
- Runs locally with no external API dependency

### 📄 Summary Report
- Provides a concise, structured overview suitable for documentation or communication

---

## 🧠 System Architecture

The system is composed of modular agents, each responsible for a distinct clinical task.

### 🩺 Red Flag Agent
Processes symptom input and detects urgent presentations such as:
- Sudden vision loss
- Flashes and floaters
- Severe eye pain
- Curtain-like visual changes

**Output:**
- Red flags detected
- Urgency level
- Safety recommendations

---

### 🧠 OCT Agent
Analyzes OCR-extracted OCT text and identifies findings such as:
- RNFL thinning
- GCC thinning
- Borderline or outside-normal-limits classifications
- Quadrant-specific abnormalities

**Output:**
- OCT status
- Structured interpretation
- Risk points
- Clinical notes

---

### 📈 VFT Agent
Interprets visual field report terminology and detects:
- Functional defects
- Reliability issues
- Generalized or localized loss

**Output:**
- VFT status
- Structured findings
- Explanations

---

### 🔗 Clinical Reasoning Engine
Synthesizes all available agent outputs.

**Output:**
- Final concern level
- Concern score
- Confidence estimate
- Clinical reasoning
- Recommended next steps
- Action statement

---

### 🤖 LLM Explanation Agent
Uses a local Ollama model to transform structured reasoning into natural-language explanations tailored to:
- **Patient Mode**
- **Doctor Mode**

---

## 🔄 System Workflow

```text
Patient Intake → Red Flag Agent
                    ↓
Upload OCT/VFT → OCR Extraction
                    ↓
OCT Agent + VFT Agent
                    ↓
Clinical Reasoning Engine
                    ↓
Clinical Dashboard
                    ↓
LLM Explanation Agent (Ollama)
                    ↓
Summary Report

📊 Clinical Dashboard (Core Innovation)

The Clinical Dashboard serves as the system’s reasoning interface.

It presents:

Final concern level
Concern score
Confidence level
Transparent reasoning (“Why this result?”)
Recommended next steps
Optional LLM-generated explanation

This design emphasizes explainability and mirrors how clinicians justify decisions.

🤖 LLM Integration with Ollama

The project includes a local LLM explanation layer using:

Ollama
llama3.2

Benefits:

No OpenAI API key required
Runs entirely on the local machine
Produces contextual explanations from structured outputs

This creates a hybrid system:

Deterministic rules for safety-critical logic
LLM-based natural-language explanations
🧪 Evaluation Approach

The system was tested using synthetic clinical scenarios to assess:

Red flag detection reliability
OCT interpretation consistency
VFT interpretation behavior
Stability of integrated reasoning
LLM explanation generation

Synthetic data was used to avoid reliance on real patient information.

⚙️ Technology Stack
Python
Streamlit
Tesseract OCR
Ollama
Llama 3.2
Modular multi-agent architecture

🎯 Design Principles
1. Explainability

Every output is accompanied by interpretable reasoning.

2. Modularity

Each clinical task is encapsulated in a dedicated agent.

3. Safety

Urgent symptoms are handled deterministically.

4. Extensibility

New agents and models can be added with minimal changes.

🚀 Key Contributions
Developed a workflow-based clinical decision-support application
Implemented a multi-agent architecture
Integrated OCR for real-world report ingestion
Added a clinical reasoning dashboard
Incorporated a local LLM explanation layer using Ollama

⚠️ Disclaimer

This application is for educational and decision-support purposes only.

It does not provide a medical diagnosis and should not replace a comprehensive eye examination by a qualified eye care professional.

