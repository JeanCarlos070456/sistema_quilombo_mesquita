import streamlit as st
from services.documents import gerar_declaracao_residencia
from services.db import salvar_declaracao
from services.geo import validar_coords
from datetime import datetime

st.title('Barreiras de Acesso & Soluções')
barreira = st.selectbox('Selecione a barreira:', ['Sem CEP', 'Distância/Transporte', 'Discriminação/Racismo Institucional', 'Falta de informação'])

if barreira == 'Sem CEP':
    st.subheader('Gerar Declaração de Residência (Sem CEP)')
    st.write('Use esta declaração para comprovar residência quando não existir CEP formal.')
    with st.form('form_declaracao'):
        nome = st.text_input('Nome completo')
        comunidade = st.text_input('Comunidade', value='Quilombo Mesquita')
        referencia = st.text_area('Ponto de referência (descreva como chegar)')
        col1,col2 = st.columns(2)
        with col1:
            lat = st.number_input('Latitude (opcional)', value=None, placeholder='Ex.: -15.85', step=0.000001, format='%.6f')
        with col2:
            lon = st.number_input('Longitude (opcional)', value=None, placeholder='Ex.: -48.10', step=0.000001, format='%.6f')
        gerar = st.form_submit_button('📝 Gerar Declaração em PDF', type='primary')
    if gerar:
        coords = validar_coords(lat, lon)
        if not nome or not referencia:
            st.error('Preencha nome e ponto de referência.')
        else:
            path = gerar_declaracao_residencia(nome, comunidade, referencia, coords, datetime.now())
            with open(path, 'rb') as f:
                st.download_button('⬇️ Baixar Declaração', data=f, file_name=path.split('/')[-1])
            salvar_declaracao(nome, comunidade, referencia, coords[0] if coords else None, coords[1] if coords else None, path)
            st.success('Declaração gerada e registrada!')
elif barreira == 'Distância/Transporte':
    st.subheader('Solicitar Transporte Sanitário')
    st.info('Em breve: geração automática de ofício para a Secretaria Municipal/Estadual com protocolo.')
elif barreira == 'Discriminação/Racismo Institucional':
    st.subheader('Registrar denúncia')
    st.markdown('**Canais:** 136 (Ouvidoria do SUS), DPU e MPF.  \nGuarde datas, nomes e protocolos.')
    st.info('Em breve: formulário para gerar relato e enviar por e-mail/WhatsApp.')
else:
    st.subheader('Falta de informação')
    st.write('Solicite visita do Agente Comunitário de Saúde (ACS).')
    st.info('Em breve: formulário de solicitação para a equipe ESF.')
