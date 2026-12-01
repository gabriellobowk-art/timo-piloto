import streamlit as st
import pandas as pd
from ledger import FundLedger, D
from audit import GENESIS, chain_entry, verify_chain

st.set_page_config(page_title="TIMO | Auditoria Quantitativa", page_icon="🛡️", layout="wide")

# Cabeçalho estilo produto
st.title("🛡️ TIMO — Track Record Verificável (MVP)")
st.caption("Infraestrutura de auditoria para estratégias quantitativas na B3 · Contabilidade por Cotas (NAV) + SHA-256")

# Inicializa estado da carteira na sessão
if "carteira" not in st.session_state:
    c = FundLedger.start(10000)
    c.buy("PETR4", 100, "38.50", cost="1.50")
    ev1 = chain_entry(GENESIS, {"acao": "COMPRA", "ativo": "PETR4", "qtd": 100, "preco": "38.50"})
    st.session_state.carteira = c
    st.session_state.cadeia = [ev1]
    st.session_state.preco_petr4 = 40.00
    st.session_state.historico_cotas = [1.0000, float(c.share_value({"PETR4": D("40.00")}))]

carteira = st.session_state.carteira
precos_atuais = {"PETR4": D(str(st.session_state.preco_petr4))}
cota_atual = carteira.share_value(precos_atuais)
patrimonio = carteira.nav(precos_atuais)

# Barra lateral para simular eventos ao vivo na entrevista
st.sidebar.header("⚙️ Simulador de Eventos")
novo_preco = st.sidebar.slider("Cotação atual PETR4 (R$)", 30.0, 55.0, st.session_state.preco_petr4, 0.5)
if novo_preco != st.session_state.preco_petr4:
    st.session_state.preco_petr4 = novo_preco
    precos_atuais = {"PETR4": D(str(novo_preco))}
    cota_atual = carteira.share_value(precos_atuais)
    st.session_state.historico_cotas.append(float(cota_atual))

valor_aporte = st.sidebar.number_input("Simular novo aporte (R$)", min_value=500, max_value=50000, value=5000, step=500)
if st.sidebar.button("Registrar Aporte na Carteira"):
    carteira.deposit(valor_aporte, precos_atuais)
    cota_pos = carteira.share_value(precos_atuais)
    novo_ev = chain_entry(
        st.session_state.cadeia[-1]["hash"],
        {"acao": "APORTE", "valor": str(valor_aporte), "cota_preservada": str(cota_pos)}
    )
    st.session_state.cadeia.append(novo_ev)
    st.sidebar.success("Aporte convertido em cotas e selado com SHA-256!")

# Selo de Verificação e Métricas Principais
integra = verify_chain(st.session_state.cadeia)
if integra:
    st.success("✅ **SELO TIMO ATIVO:** Cadeia de hashes íntegra. Nenhuma alteração retroativa detectada.")
else:
    st.error("❌ **ALERTA:** Quebra de integridade detectada no ledger!")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Valor da Cota (NAV)", f"R$ {cota_atual:.6f}", f"{(float(cota_atual)-1)*100:.2f}%")
col2.metric("Patrimônio Total", f"R$ {patrimonio:,.2f}")
col3.metric("Cotas Emitidas", f"{carteira.shares:,.2f}")
col4.metric("Eventos Auditados", len(st.session_state.cadeia))

# Gráfico e Tabela do Ledger
st.subheader("📈 Evolução da Cota (Retorno Ponderado pelo Tempo)")
df_chart = pd.DataFrame({"Valor da Cota (R$)": st.session_state.historico_cotas})
st.line_chart(df_chart)

st.subheader("🔒 Ledger Append-Only (Histórico Imutável)")
tabela_eventos = [
    {"Seq": i + 1, "Timestamp (UTC)": ev["ts"], "Dados": str(ev["payload"]), "Hash SHA-256": ev["hash"]}
    for i, ev in enumerate(st.session_state.cadeia)
]
st.dataframe(pd.DataFrame(tabela_eventos), use_container_width=True)
