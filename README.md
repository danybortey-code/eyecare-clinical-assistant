# 👁️ Clinical Eyecare Assistant

## 🧠 A Multi-Agent Clinical Decision-Support System

The **Clinical Eyecare Assistant** is a workflow-driven application that simulates how eye care professionals evaluate patients by integrating:

- **Symptoms (subjective input)**
- **OCT imaging (structural data)**
- **Visual Field Testing (functional data)**

into a unified, explainable clinical decision process.

This system moves beyond chatbot-style interaction and instead implements a **multi-agent architecture** that produces structured, interpretable outputs.

---

## 🎯 Motivation

Clinical decision-making in eyecare requires synthesizing multiple sources of information:

- Patient-reported symptoms  
- Structural retinal imaging (OCT)  
- Functional testing (visual fields)  

Most simple systems handle these inputs in isolation.

This project explores how a **modular, multi-agent system** can combine these signals into a **coherent clinical reasoning workflow**, similar to real-world practice.

---

## 🧠 System Architecture

The system is composed of independent agents, each responsible for a specific clinical task:

### 🩺 Red Flag Agent
- Processes symptom input  
- Detects urgent conditions (e.g., flashes, floaters, sudden vision loss)  
- Assigns **clinical urgency level**

---

### 🧠 OCT Agent
- Interprets OCT report text (via OCR)
- Detects:
  - RNFL thinning  
  - GCC thinning  
  - Quadrant involvement  
  - Color-coded sector abnormalities  
- Produces:
  - **Structured status**
  - **Risk points**
  - **Clinical notes**

---

### 📈 VFT Agent
- Interprets visual field test reports  
- Identifies:
  - Abnormal patterns  
  - Reliability issues  
  - Functional vision loss indicators  

---

### 🔗 Clinical Reasoning Engine (Core)
- Integrates outputs from all agents  
- Generates:
  - **Final concern level (Low → High)**
  - **Concern score**
  - **Confidence level**
  - **Explainable reasoning**
  - **Recommended next steps**

👉 This is the key layer that transforms outputs into **decision-support**

---

## 🔄 System Workflow
