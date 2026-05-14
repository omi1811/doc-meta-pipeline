# 📦 doc-meta-pipeline

> A production-grade CLI tool for extracting metadata from text, JSON, and PDF documents. Built with OOP, type hints, and testing.

## 🚀 Quick Start
```bash
# Clone & setup
git clone <your-repo>
cd doc-meta-pipeline
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Run pipeline
python -m src.pipeline --input ./data

# Run tests
pytest tests/ --cov=src

Architecture Diagram

┌─────────────────┐
│   CLI / API     │
└────────┬────────┘
         │
┌────────▼────────┐
│   Pipeline      │
│  (orchestrator) │
└────────┬────────┘
         │
┌────────▼────────┐
│  Extractors     │
│ • TextExtractor │
│ • JsonExtractor │
│ • PDFExtractor  │
└─────────────────┘
