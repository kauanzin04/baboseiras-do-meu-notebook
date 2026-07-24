import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Dashboard Pro",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- ESTILO ---
st.markdown("""
<style>
.main {
    background-color: #0e1117;
}
.block-container {
    padding-top: 1rem;
}
.metric-box {
    background: #1c1f26;
    padding: 20px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# --- SIDEBAR ---
st.sidebar.title("📊 Painel")
pagina = st.sidebar.radio("Navegação", ["Visão Geral", "Desempenho", "Dados"])

# --- DADOS ---
dados = {
    "Dia": ["Seg", "Ter", "Qua", "Qui", "Sex"],
    "Vendas": [100, 250, 180, 300, 400],
    "Usuários": [10, 30, 20, 50, 80]
}
df = pd.DataFrame(dados)

# --- VISÃO GERAL ---
if pagina == "Visão Geral":

    st.title("🚀 Dashboard Geral")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("💰 Receita", "R$ 8.500", "+12%")
    col2.metric("👥 Usuários", "350", "+25")
    col3.metric("📦 Pedidos", "128", "-5")
    col4.metric("📈 Crescimento", "18%", "+3%")

    st.divider()

    col5, col6 = st.columns(2)

    with col5:
        st.subheader("📊 Vendas")
        st.line_chart(df.set_index("Dia")["Vendas"])

    with col6:
        st.subheader("👥 Usuários")
        st.bar_chart(df.set_index("Dia")["Usuários"])

# --- DESEMPENHO ---
elif pagina == "Desempenho":

    st.title("📈 Desempenho")

    st.subheader("Meta do mês")

    progresso = 75
    st.progress(progresso / 100)
    st.write(f"{progresso}% da meta atingida")

    st.divider()

    col7, col8 = st.columns(2)

    with col7:
        st.subheader("Status do Sistema")
        st.success("Servidor Online")
        st.info("Banco conectado")
        st.warning("Latência moderada")

    with col8:
        st.subheader("Resumo")
        st.write("""
        - Receita subindo
        - Usuários ativos crescendo
        - Pedidos estáveis
        """)

# --- DADOS ---
elif pagina == "Dados":

    st.title("📂 Tabela de Dados")

    st.dataframe(df, use_container_width=True)

    st.download_button(
        "Baixar CSV",
        df.to_csv(index=False),
        file_name="dados.csv"
    )