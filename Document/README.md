# Phoenix Assurance — Documentation

## Contents

| File | Description |
|------|-------------|
| **`Technical_Approach_Documentation.md`** | Full technical approach (Markdown) |
| **`Technical_Approach_Documentation.tex`** | **Standalone LaTeX** — compile to PDF |
| `chapters/technical_approach_body.tex` | Shared LaTeX body (used by main.tex + standalone) |
| `main.tex` | LaTeX master document (compile to PDF) |
| `chapters/01–06` | Use case, architecture, platforms, comparison, approach, **technical implementation** |
| `main.pdf` | Compiled report (after `pdflatex`) |

## Quick links

| Topic | Document |
|-------|----------|
| Business strategy | `../Plan/Phoenix_AI_Motor_Underwriting_Approach.md` |
| Vendor research | `../Research/` |
| Backend API | `../Backend/README.md` |
| Frontend UI | `../Frontend/README.md` |

## Compile LaTeX PDF

**Standalone technical approach:**
```powershell
cd Document
pdflatex Technical_Approach_Documentation.tex
pdflatex Technical_Approach_Documentation.tex
```
Output: `Technical_Approach_Documentation.pdf`

**Full consolidated report:**
```powershell
cd Document
pdflatex main.tex
pdflatex main.tex
```
Output: `main.pdf`

Or upload `main.tex`, `preamble.tex`, and `chapters/` to [Overleaf](https://www.overleaf.com/).
