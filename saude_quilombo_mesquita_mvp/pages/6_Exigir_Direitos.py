import streamlit as st
from services.protocols import registrar_protocolo
st.title('Como Exigir Seus Direitos')
st.markdown('**Fluxo recomendado:**  \n1. Procurar a **UBS** ou **Secretaria Municipal de Saúde**.  \n2. Denunciar negativa ao **Disque 136 (Ouvidoria do SUS)**.  \n3. Levar ao **Conselho Municipal/Estadual de Saúde**.  \n4. Acionar **DPU** ou **MPF** em caso de discriminação.')
st.subheader('Registrar protocolo')
with st.form('form_protocolo'):
    tipo = st.selectbox('Tipo de protocolo', ['136 Ouvidoria SUS','Conselho de Saúde','DPU','MPF'])
    numero = st.text_input('Número do protocolo')
    unidade = st.text_input('Unidade/Órgão')
    data = st.date_input('Data')
    usuario = st.text_input('Seu nome (opcional)')
    detalhes = st.text_area('Resumo do ocorrido')
    enviar = st.form_submit_button('💾 Salvar protocolo', type='primary')
if enviar:
    if not numero:
        st.error('Informe o número do protocolo.')
    else:
        registrar_protocolo(tipo, numero, unidade, str(data), usuario, detalhes)
        st.success('Protocolo registrado com sucesso!')
