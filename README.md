# Resume Scanner AI — MCP-Powered Recruiting Assistant

A recruiter-focused hiring assistant that fetches resumes through a **Model Context Protocol
(MCP)** server, parses CVs and job descriptions, and ranks candidates with **hybrid semantic
matching** — combining keyword-skill overlap with sentence-embedding similarity. It explains
each candidate's fit, flags missing skills, and compares candidates side by side.

> Built during my AI/ML internship at InfoBeans.

---

## What it does

- **Fetches and parses** resumes (PDF / DOCX / TXT) and a job description through MCP tools.
- **Ranks candidates** with a hybrid score: keyword-skill match + semantic similarity.
- **Explains fit** — matched skills, missing skills, and a plain-English recommendation
  (Strong / Moderate / Weak).
- **Compares two candidates** head-to-head with a reasoned verdict.
- **Exports** shortlists for downstream use.

## Why MCP

Instead of hardcoding file access into the app, this project exposes its capabilities as
**MCP tools** (`read_resume_file`, `parse_resume_file`, `parse_jd_file`, `match_cv_with_jd`,
`rank_all_resumes`). The Streamlit app is an MCP **client** that calls the server over stdio.
This makes the resume/JD source pluggable — today it's a local folder; the same interface can
later back onto a Google Drive or ATS MCP tool with no change to the ranking logic.

## Architecture

```
┌────────────────────────┐        MCP (stdio)        ┌──────────────────────────┐
│   Streamlit client     │ ────────────────────────► │      MCP server          │
│  (app.py, mcp_client)  │                           │   (FastMCP, mcp_server)  │
└────────────────────────┘                           └────────────┬─────────────┘
                                                                   │
                    ┌──────────────────────────────────────────────┼───────────────┐
                    │                          │                    │               │
             ┌──────▼──────┐          ┌────────▼────────┐   ┌───────▼──────┐  ┌─────▼──────┐
             │ file_reader │          │ resume/jd parse │   │   matcher    │  │   ranker   │
             │ pdf/docx/txt│          │ skills + fields │   │ hybrid score │  │ rank folder│
             └─────────────┘          └─────────────────┘   └──────┬───────┘  └────────────┘
                                                                   │
                                                          ┌────────▼────────┐
                                                          │ semantic_matcher│
                                                          │ MiniLM cos-sim  │
                                                          └─────────────────┘
```

## Scoring

```
final_score = 0.70 * keyword_skill_match  +  0.30 * semantic_similarity
```

- **Keyword match** — overlap between skills extracted from the resume and the JD.
- **Semantic similarity** — cosine similarity of `all-MiniLM-L6-v2` embeddings of the full
  resume vs. the full JD, capturing meaning beyond exact keywords.
- **Recommendation** — Strong (≥75), Moderate (≥50), Weak (<50).

## Tech stack

| Layer           | Tools                                             |
|-----------------|---------------------------------------------------|
| Protocol        | MCP (`FastMCP`, stdio transport)                  |
| Embeddings      | `sentence-transformers/all-MiniLM-L6-v2`          |
| Parsing         | PyMuPDF (PDF), python-docx (DOCX)                  |
| Frontend        | Streamlit                                         |
| Data            | pandas                                            |

## Run it locally

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Start the Streamlit app (it launches the MCP server for you)
cd resume_scanner_ai
streamlit run app.py
```

In the app, point it at a resume folder (e.g. `data/resumes`) and a JD file
(e.g. `data/jds/sample_jd.txt`), then click **Analyze Candidates via MCP**.

## Project layout

```
resume_scanner_ai/
├── app.py               # Streamlit UI (MCP client front-end)
├── mcp_server.py        # FastMCP server exposing the tools
├── mcp_client.py        # stdio client that calls the server
├── file_reader.py       # PDF / DOCX / TXT readers
├── resume_parser.py     # name / email / phone / skills extraction
├── jd_parser.py         # JD skill + text extraction
├── semantic_matcher.py  # MiniLM cosine similarity
├── matcher.py           # hybrid keyword + semantic scoring
└── ranker.py            # rank a folder of resumes against a JD
```

## Roadmap

- [ ] LLM-based JD parsing + explanations (richer than keyword extraction)
- [ ] Google Drive MCP tool as a resume source
- [ ] Live deployment (Streamlit Community Cloud)
