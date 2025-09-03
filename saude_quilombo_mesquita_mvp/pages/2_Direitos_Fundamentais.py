import streamlit as st
st.title('Direitos Fundamentais à Saúde')
st.markdown('- **Constituição Federal:** saúde como direito de todos e dever do Estado.  \n- **Lei Orgânica da Saúde (8.080/1990):** define a organização do SUS.  \n- **PNSIPN (2009):** atenção integral à população negra.  \n- **Direito à informação:** materiais em linguagem simples (cartilhas, apps, rádios).')
col1, col2 = st.columns(2)
with col1:
    st.download_button('📥 Baixar cartilha (modelo)', data=b'Cartilha exemplo', file_name='cartilha_exemplo.txt')
with col2:
    st.button('🔊 Ouvir áudio (em breve)', disabled=True)
