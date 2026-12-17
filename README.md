# ipt2-gradecalc

[![CI](https://github.com/lunarubi/ipt2-gradecalc01/actions/workflows/ci.yml/badge.svg)](https://github.com/lunarubi/ipt2-gradecalc01/actions/workflows/ci.yml)

A small grade calculator for IT 316 – Integrative Programming and Technologies 2.
It computes a final grade (30% prelim, 30% midterm, 40% finals) and a PASSED/FAILED remark.


## Team

Team description: We are IT 316 partners building a clean Python grade calculator with automated GitHub CI workflows.

| Role      | Name              | GitHub username |
|-----------|-------------------|-----------------|
| Partner A | Alona Rubi        | lunarubi        |
| Partner B | Kimberly Guimary  | kimcyy18        |

## How to run the tests

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate      macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -v --cov=grades --cov-report=term-missing
```
