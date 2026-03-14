# HiLabs Workshop – Evaluation & Reliability Framework for Clinical AI

## Overview

This project implements an **evaluation framework for analyzing the reliability of a clinical AI pipeline** that processes medical charts.

Modern healthcare AI systems often combine:

- OCR pipelines
- Clinical NLP models
- Structured entity extraction

These systems convert **unstructured medical records into structured clinical entities** such as diagnoses, medications, procedures, and lab tests.

However, such systems may introduce **reasoning errors**, including:

- Incorrect entity classification
- Negation misinterpretation
- Temporality errors
- Subject attribution mistakes

This project focuses on **evaluating the reliability of these extracted entities** and identifying weaknesses in the pipeline.

---

# Dataset

The dataset contains medical charts processed by an AI pipeline.

Each chart contains:

test_data/
│
├── chart_folder/
│ ├── chart.json
│ └── chart.md



### Files

**chart.md**

OCR output of the medical chart.

**chart.json**

Entities extracted by the clinical NLP system.

Example entity:

```json
{
  "type": "PROBLEM",
  "text": "diabetes",
  "assertion": "POSITIVE",
  "temporality": "CURRENT",
  "subject": "PATIENT"
}

