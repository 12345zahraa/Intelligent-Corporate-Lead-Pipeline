# Intelligent Corporate Lead Generation Pipeline (Levels 1-3)

An enterprise-grade, asynchronous corporate intelligence and lead generation pipeline. This system automates end-to-end market research by fetching company domains, crawling public communication layers, and injecting localized Multi-Agent AI teams to map out executive structures.

## 🚀 Key Features & Architectural Layers

- **Level 1 (Target Acquisition):** Asynchronous generation and discovery of target company names and active web domains based on specific industrial niches and regions.
- **Level 2 (Surface Crawling):** Concurrent, highly performant network scraping utilizing `aiohttp` and regular expressions to extract public email addresses and social handles without blocking execution loops.
- **Level 3 (Agentic VIP Intelligence):** Powered by **CrewAI** and a fully localized Large Language Model (`gemma2:2b` via Ollama). Specialized agents (Corporate Analyst and Data Synthesizer) collaborate to reconstruct simulated enterprise hierarchies, target decision-maker roles (CEO, Procurement), and corporate communication patterns.
- **Production-Ready Output:** Automatic formatting layer with `openpyxl` that generates stylized, left-aligned, auto-wrapped Excel sheets ready for corporate deployment.

---

## 🛠️ Tech Stack & Prerequisites

- **Language Environment:** Python (Anaconda Environment Manager)
- **Agentic Framework:** CrewAI 
- **Local Inference Engine:** Ollama (`gemma2:2b`)
- **Networking & Parsing:** `aiohttp`, `BeautifulSoup4`, `Pandas`, `openpyxl`

---

## 💻 Installation & Setup

1. **Clone the Repository:**
```bash
git clone [https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git)
cd YOUR_REPO_NAME
1.Set Up the Local LLM:
Ensure Ollama is active on your host machine and pull the required model:

```bash
ollama pull gemma2:2b
```
Run the End-to-End Pipeline:
```bash
python main.py
```
The system will dynamically execute all three levels and output a professionally formatted file named target_companies_russia.xlsx.