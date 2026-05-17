# 👁️ Clinical Eyecare Assistant

## 🧠 A Hybrid Multi-Agent Clinical Decision-Support System for Ophthalmic Triage

The **Clinical Eyecare Assistant** is an interactive decision-support application that simulates how optometrists and ophthalmologists synthesize information from patient symptoms, structural imaging, and functional testing to guide clinical decision-making.

The system integrates:

- **Symptoms** (subjective patient complaints)
- **OCT Reports** (Optical Coherence Tomography; structural retinal and optic nerve data)
- **Visual Field Tests (VFT)** (functional assessment of visual loss)

into a unified, explainable clinical workflow.

Unlike a traditional chatbot, this application is designed as a **workflow-based hybrid multi-agent system** that combines deterministic clinical logic with local large language models (LLMs) to produce structured, transparent, and clinically meaningful outputs.

---

## 🎯 Project Motivation

Clinical decisions in eyecare are rarely based on a single piece of information.

For example, evaluating a glaucoma suspect may require:

- Symptoms such as blurry vision or eye pain
- OCT evidence of RNFL or GCC thinning
- Visual field defects
- Clinical context and urgency assessment

Most educational tools handle these inputs independently.

This project explores how a modular AI architecture can combine multiple clinical signals into a coherent reasoning process that mirrors real-world practice.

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

### 🔗 Multi-Agent Clinical Reasoning
- Specialized agents analyze individual data sources
- Outputs are integrated into a single clinical assessment

### 📊 Clinical Dashboard
- Displays concern level, score, confidence, reasoning, and action plan

### 🤖 Local LLM Layer (Ollama + Llama 3.2)
- Generates patient-friendly or clinician-focused explanations
- Performs LLM-based clinical classification
- Runs locally with no external API dependency

### 📄 Summary Report
- Provides a concise, structured overview suitable for documentation or communication

---

## 🧠 System Architecture

The system is composed of six core agents.

### 1. 🩺 Red Flag Agent
Processes symptom input and detects urgent presentations such as:

- Sudden vision loss
- Flashes and floaters
- Severe eye pain
- Curtain-like visual changes

**Outputs:**
- Red flags detected
- Urgency level
- Safety recommendations

### 2. 🧠 OCT Agent
Analyzes OCR-extracted OCT text and identifies findings such as:

- RNFL thinning
- GCC thinning
- Borderline or outside-normal-limits classifications
- Quadrant-specific abnormalities

**Outputs:**
- OCT status
- Structured interpretation
- Risk points
- Clinical notes

### 3. 📈 VFT Agent
Interprets visual field report terminology and detects:

- Functional defects
- Reliability issues
- Generalized or localized loss

**Outputs:**
- VFT status
- Structured findings
- Explanations

### 4. 🔗 Clinical Reasoning Agent
Synthesizes all available agent outputs.

**Outputs:**
- Final concern level
- Concern score
- Confidence estimate
- Clinical reasoning
- Recommended next steps
- Action statement

### 5. 🤖 LLM Explanation Agent
Uses a local Ollama model to convert structured reasoning into natural-language explanations tailored to:

- Patient Mode
- Doctor Mode

### 6. 🤖 LLM Classifier Agent
Uses Ollama (`llama3.2`) to perform LLM-based classification of:

- Symptoms
- OCT reports
- VFT reports
- Integrated dashboard summaries

This provides genuine model-based reasoning beyond keyword matching.

---

## 🔄 System Workflow

```text
Patient Intake → Red Flag Agent
                    ↓
Upload OCT/VFT → OCR Extraction
                    ↓
OCT Agent + VFT Agent
                    ↓
Clinical Reasoning Agent
                    ↓
Clinical Dashboard
                    ↓
LLM Explanation Agent
LLM Classifier Agent
                    ↓
Summary Report
```

---

## 📊 Clinical Dashboard (Core Innovation)

The Clinical Dashboard serves as the system’s reasoning interface.

It presents:

- Final concern level
- Concern score
- Confidence level
- Transparent reasoning ("Why this result?")
- Recommended next steps
- Optional LLM-generated explanation
- Optional LLM-based clinical classification

This design emphasizes explainability and mirrors how clinicians justify decisions.

---

## 🤖 LLM Integration with Ollama

The project uses:

- **Ollama**
- **Llama 3.2**

### Benefits

- No OpenAI API key required
- Runs entirely on the local machine
- Works offline
- Produces contextual explanations and classifications

### Hybrid Design

- Deterministic rules for safety-critical logic
- LLM-based classification and explanation

This architecture directly addresses the limitations of purely rule-based systems.

---

## 🧪 Evaluation Approach

The system was tested using synthetic clinical scenarios to assess:

- Red flag detection reliability
- OCT interpretation consistency
- VFT interpretation behavior
- Stability of integrated reasoning
- LLM explanation generation
- LLM clinical classification

Synthetic data was used to avoid reliance on real patient information.

---

## ⚙️ Technology Stack

- Python
- Streamlit
- Tesseract OCR
- Ollama
- Llama 3.2
- Modular multi-agent architecture

---

## 🎯 Design Principles

### 1. Explainability
Every output is accompanied by interpretable reasoning.

### 2. Modularity
Each clinical task is encapsulated in a dedicated agent.

### 3. Safety
Urgent symptoms are handled deterministically.

### 4. Hybrid Intelligence
Rule-based clinical safeguards are combined with LLM-based reasoning.

### 5. Extensibility
New agents and models can be added with minimal changes.

---

## 🚀 Key Contributions

- Developed a workflow-based clinical decision-support application
- Implemented a six-agent modular architecture
- Integrated OCR for real-world report ingestion
- Added a clinical reasoning dashboard
- Incorporated local LLM explanation and classification using Ollama

---

## ▶️ How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/danybortey-code/eyecare-clinical-assistant.git
cd eyecare-clinical-assistant
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Install Tesseract OCR

Download and install Tesseract from:
https://github.com/tesseract-ocr/tesseract

### 4. Install Ollama

Download and install Ollama from:
https://ollama.com

Then pull the model:

```bash
ollama pull llama3.2
```

### 5. Run the Application

```bash
streamlit run app.py
```

---

## 📁 Project Structure

```text
eyecare-clinical-assistant/
├── app.py
├── README.md
├── requirements.txt
├── generated_reports/
├── src/
│   ├── agents/
│   │   ├── red_flag_agent.py
│   │   ├── oct_agent.py
│   │   ├── vft_agent.py
│   │   ├── llm_explanation_agent.py
│   │   └── llm_classifier_agent.py
│   └── tools/
│       ├── clinical_reasoning.py
│       ├── image_reader.py
│       ├── pdf_reader.py
│       ├── report_generator.py
│       └── voice_to_text.py
```

---

## ⚠️ Disclaimer

This application is for **educational and decision-support purposes only**.

It does **not** provide a medical diagnosis and should not replace a comprehensive eye examination by a qualified eye care professional.

