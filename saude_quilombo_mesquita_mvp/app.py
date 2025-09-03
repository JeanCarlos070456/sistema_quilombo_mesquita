import os
import base64
import streamlit as st
from services.db import init_db, listar_declaracoes, listar_protocolos

# Configuração inicial
st.set_page_config(page_title='Saúde Quilombo Mesquita', layout='wide')

# ---- Fundo com imagem (assets/fundo.png) ----
def set_bg(png_file: str):
    if not os.path.exists(png_file):
        return
    with open(png_file, "rb") as f:
        encoded = base64.b64encode(f.read()).decode()
    st.markdown(
        f"""
        <style>
        [data-testid="stAppViewContainer"] {{
            background: url("data:image/png;base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}
        /* Sidebar e cards levemente translúcidos para legibilidade */
        [data-testid="stSidebar"] {{
            background-color: rgba(255, 255, 255, 0.88);
        }}
        .card {{
            background-color: rgba(255, 255, 255, 0.85);
            border-radius: 18px;
            padding: 1rem;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# Tenta aplicar o fundo (não quebra se o arquivo não existir)
set_bg("assets/fundo.png")

# ---- CSS do projeto ----
def local_css(file_name: str):
    if os.path.exists(file_name):
        with open(file_name, 'r', encoding='utf-8') as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

local_css('styles/style.css')

# ---- Banco de dados ----
init_db()

# ---- Sidebar / Navegação ----
with st.sidebar:
    st.image('assets/logo.png', width=180)
    st.page_link('app.py', label='🏠 Início', icon='🏠')
    st.page_link('pages/1_Introducao.py', label='1) Introdução')
    st.page_link('pages/2_Direitos_Fundamentais.py', label='2) Direitos Fundamentais')
    st.page_link('pages/3_Principios_SUS.py', label='3) Princípios do SUS')
    st.page_link('pages/4_Diretrizes_Quilombolas.py', label='4) Diretrizes Quilombolas')
    st.page_link('pages/5_Barreiras_Solucoes.py', label='5) Barreiras & Soluções')
    st.page_link('pages/6_Exigir_Direitos.py', label='6) Exigir Direitos')
    st.page_link('pages/7_Politicas_Programas.py', label='7) Políticas & Programas')
    st.page_link('pages/8_Educacao_Cultura.py', label='8) Educação & Cultura')
    st.page_link('pages/9_Passo_a_Passo_Negativa.py', label='9) Passo a Passo (Negativa)')

# ---- Conteúdo Home ----
st.title('Saúde Quilombo Mesquita')

st.markdown(
    '<div class="card"><h3>Bem-vindo!</h3><p>Este aplicativo apoia a comunidade do Quilombo Mesquita a acessar '
    '<b>direitos à saúde</b>, superar <b>barreiras de acesso</b> e gerar <b>documentos úteis</b> '
    '(ex.: declaração de residência sem CEP).</p></div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)
with col1:
    st.markdown(
        '<div class="card"><h4>📚 Conteúdos</h4><p>Veja os fundamentos legais, princípios do SUS e '
        'diretrizes específicas para comunidades quilombolas.</p></div>',
        unsafe_allow_html=True
    )
with col2:
    st.markdown(
        '<div class="card"><h4>🧰 Ferramentas</h4><p>Gere documentos, registre protocolos e acompanhe '
        'solicitações.</p></div>',
        unsafe_allow_html=True
    )

st.subheader('Registros recentes')
tabs = st.tabs(['📄 Declarações geradas', '🧾 Protocolos'])

with tabs[0]:
    decls = listar_declaracoes(limit=10)
    if not decls:
        st.info('Nenhuma declaração gerada ainda.')
    else:
        st.dataframe(decls)

with tabs[1]:
    protos = listar_protocolos(limit=10)
    if not protos:
        st.info('Nenhum protocolo registrado ainda.')
    else:
        st.dataframe(protos)

st.caption('Use o menu lateral para navegar entre as abas do conteúdo.')
