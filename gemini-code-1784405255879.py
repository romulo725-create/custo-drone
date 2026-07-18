import streamlit as st

# Configuração inicial da página do aplicativo
st.set_page_config(page_title="Calculadora de Custos", page_icon="📊", layout="centered")

st.title("📊 Calculadora de Custos")
st.markdown("Preencha as informações abaixo para obter o valor final.")
st.write("---")

# --- ENTRADA DE DADOS (Campos em azul) ---
st.subheader("🔹 Informações de Entrada")

# Campo: Distância
distancia = st.number_input("Distância (Ida e Volta):", min_value=0.0, value=50.0, step=1.0)

# Campo: Área
area = st.number_input("Área:", min_value=0.0, value=13.0, step=1.0)

# Campo: Nº de Serviço
n_servico = st.number_input("Número de Serviço:", min_value=0.0, value=1.0, step=1.0)

# Campo: Grau de Interferência (Tabela de consulta do seu Excel)
opcoes_interferencia = {
    "1 - Plano e sem obstáculos": 1.0,
    "2 - Plano, poucas árvores ou com rede elétrica": 1.2,
    "3 - Inclinado ou com bastante árvores ou redes elétricas": 1.4,
    "4 - Muito inclinado ou com muitas árvores ou várias redes elétricas passando": 2.0
}

grau_selecionado = st.selectbox("Grau de Interferência:", list(opcoes_interferencia.keys()))
fator_interferencia = opcoes_interferencia[grau_selecionado]

st.write("---")

# --- MEMÓRIA DE CÁLCULO (Valores fixos vindos da coluna D do seu Excel) ---
D2_fixo = 1.0    # multiplicador da distância
D3_fixo = 70.0   # multiplicador da área
D4_fixo = 500.0  # multiplicador do nº de serviço

# Realizando o cálculo base
calculo_base = ((distancia * D2_fixo) + (area * D3_fixo) + (n_servico * D4_fixo)) * fator_interferencia

# Aplicando a regra do SE (mínimo de 1500)
if calculo_base < 1500:
    valor_final = 1500.0
else:
    valor_final = calculo_base

# --- EXIBIÇÃO DO RESULTADO ---
st.subheader("💰 Valor Final")

st.metric(label="Custo Total Calculado", value=f"R$ {valor_final:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))

# Detalhamento opcional para o usuário entender o cálculo
with st.expander("Ver detalhes do cálculo"):
    st.write(f"• Parcela Distância: R$ {distancia * D2_fixo:,.2f}")
    st.write(f"• Parcela Área: R$ {area * D3_fixo:,.2f}")
    st.write(f"• Parcela Serviço: R$ {n_servico * D4_fixo:,.2f}")
    st.write(f"• Fator de Interferência aplicado: {fator_interferencia}")
    st.write(f"• Total Bruto: R$ {calculo_base:,.2f}")