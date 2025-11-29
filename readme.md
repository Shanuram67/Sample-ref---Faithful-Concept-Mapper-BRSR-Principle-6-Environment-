# **Faithful Concept Mapper – BRSR Principle 6 (Environment)**

### *Mapping SEBI’s BRSR Framework to Infosys BRSR 2022–23 Using AI + RAG*

---

## **📌 Project Overview**

This project analyzes **how faithfully the environmental principles of SEBI’s Business Responsibility and Sustainability Reporting (BRSR) Framework**—specifically **Principle 6: Environment**—are reflected in the **Infosys BRSR 2022–23** report.

Using AI, RAG (Retrieval-Augmented Generation), and analytical visualizations, the system:

* Maps **BRSR environmental concepts** to **actual company disclosures**
* Scores the **semantic drift** between expected and reported meaning
* Ensures evidence-backed conclusions (non-hallucinated)
* Produces a **Sankey diagram**, **Drift Dashboard**, and a **Reality-Check summary**

This repository contains all code, data structures, and visual elements used to generate the final submission.

---

## **🎯 Objectives**

* Understand the **alignment** between SEBI’s environmental expectations and Infosys’ disclosures
* Reveal where BRSR reporting is **faithful, partially aligned, or vague**
* Provide a **quantitative + visual representation** of reporting quality
* Demonstrate use of **LLMs, retrieval systems, and structured evaluation** in ESG analysis

---

## **📂 Repository Contents**

```
📁 Faithful-Concept-Mapper/
│
├── 📄 README.md
├── 📄 faithful_mapper.ipynb        # Notebook generating Sankey + drift dashboard
├── 📄 mapping_data.csv             # (Optional) Mapping of P6 concepts to disclosures
├── 📁 visuals/
│   ├── sankey_p6.png              # Generated Sankey diagram
│   └── drift_dashboard.png        # Color-coded drift summary
│
├── 📁 documents/
│   ├── Faithfulness_Audit.docx    # Main submission document
│   └── AI_RAG_Concepts.docx       # Second required document (Agentic + RAG concepts)
│
└── 📁 scripts/
    └── sankey_generator.py        # Modular code for diagram creation (optional)
```

---

## **🧠 Methodology**

### **1. Data Sources**

* **Corpus A:** SEBI BRSR Framework 2021
* **Corpus B:** Infosys Integrated Annual Report 2022–23 (BRSR Section)

### **2. AI Workflow**

The pipeline follows a structured, agentic RAG process:

#### **a. Document Chunking**

* SEBI guidelines and Infosys BRSR were broken into semantically meaningful chunks
* Metadata tagging used for tables vs narrative sections

#### **b. Concept Ontology**

* Principle 6 was decomposed into core concepts:
  `Energy`, `Renewables`, `Water`, `GHG`, `Air Emissions`, `Waste`, `ZLD`

#### **c. Dual Retrieval**

Each P6 concept triggers a retrieval of:

* Relevant **SEBI requirement**
* Corresponding **Infosys disclosure**

#### **d. LLM Comparison**

The model produces:

* Alignment score (0–3 drift scale)
* Evidence quotes
* Explanation (non-hallucinated)
* JSON-structured output for plotting

#### **e. Visualization**

The structured outputs generate:

* **Sankey Diagram** showing Principle → Disclosure alignment
* **Drift Dashboard** highlighting conceptual fidelity
* **On-page summary**

---

## **📊 Visual Outputs**

### **Sankey Diagram**

Represents how each P6 concept flows into Infosys’ reported evidence, with line thickness representing faithfulness.
📁 *see: `visuals/sankey_p6.png`*

### **Drift Dashboard**

Color-coded representation of semantic drift:

* 🟩 Green – Fully faithful
* 🟨 Yellow – Mostly aligned
* 🟧 Orange – Partial drift
* 🟥 Red – Vague / performative
  📁 *see: `visuals/drift_dashboard.png`*

---

## **📝 Drift Scoring Rubric (0–3)**

| Score                        | Meaning                                |
| ---------------------------- | -------------------------------------- |
| **0 – Verbatim**             | Perfect alignment with SEBI template   |
| **1 – Mostly Faithful**      | Minor omissions but correct essence    |
| **2 – Partial Alignment**    | Blended with narrative or overly broad |
| **3 – Vague / Performative** | Weak evidence or unclear reporting     |

---

## **💡 Key Findings (Summary)**

* Infosys shows **strong alignment** across most essential indicators (energy, GHG, air emissions).
* Some **narrative claims drift** from strict SEBI definitions:

  * ZLD marked “Yes”, but applies only to main campuses
  * “Zero waste to landfill” vs actual landfill quantities
* Overall, environmental reporting is **highly quantitative, assured, and structured**, with minor conceptual ambiguities.

---

## **⚙️ How to Use This Repository**

### **Run the Analysis Notebook**

```bash
open faithful_mapper.ipynb
```

Inside the notebook, you can:

* Regenerate the Sankey diagram
* Modify drift scores
* Update mappings
* Export new visuals

### **Generate Visuals Programmatically**

```bash
python scripts/sankey_generator.py
```

---

## **📘 Deliverables (Included in Documents Folder)**

✔ Faithfulness Audit Report (Word Document)
✔ AI & RAG Concepts Overview Document
✔ Visual Outputs (Sankey + Dashboard)
✔ Notebook containing full code

This structure matches the required **Internshala submission format**.

---

## **📄 License**

This project is created for educational and evaluation purposes.
Reuse permitted with citation.

---

## **📬 Contact**

For queries or collaboration:
**Christoper — Data Research Intern Applicant**

---

