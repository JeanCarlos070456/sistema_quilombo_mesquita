# Saúde Quilombo Mesquita — MVP (Streamlit)

MVP para apoiar o acesso a direitos de saúde no Quilombo Mesquita.
Inclui abas de conteúdo e o fluxo **“Sem CEP → Declaração de Residência (PDF)”** com registro em banco SQLite.

## Como rodar
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Estrutura
- `app.py`: Home e navegação.
- `pages/`: 9 abas do conteúdo.
- `services/`: banco de dados, geração de PDF, utilidades.
- `data/`: banco SQLite e PDFs gerados.
- `styles/style.css`: tema.
- `assets/logo.png`: logo.
