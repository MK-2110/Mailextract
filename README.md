<div align="center">

# 📥 ICEGATE PDF Downloader

**Download ICEGATE PDF attachments from Gmail for any date range**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white) ![Gmail API](https://img.shields.io/badge/Gmail_API-EA4335?logo=gmail&logoColor=white)

</div>

## ✨ Features
- Read-only Gmail access
- Pick a date range
- Bulk PDF download

## 🔄 How it works
```mermaid
flowchart LR
  A[Pick dates] --> B[Sign in with Google] --> C[Search Gmail] --> D[Download PDFs]
```

## 📁 Project layout
```
app.py                      Streamlit app
auth_test.py                sign-in check
get_secrets_from_token.py   prepare deployment secrets
requirements.txt
```

## 🚀 Run it
```bash
pip install -r requirements.txt
# add your own OAuth credentials.json (never commit it)
streamlit run app.py
```

---
<div align="center"><sub>Made by <a href="https://github.com/MK-2110">Mithun Kumar N</a></sub></div>
