import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from linear_regression import least_squares_fit

st.set_page_config(page_title="Regressão Linear - Dilatação Térmica", layout="wide")

st.title("📈 Regressão Linear: Mínimos Quadrados")
st.subheader("Problema: Dilatação Térmica de uma Barra Metálica")

# Dados fornecidos no roteiro 
data = {
    "Temperatura (C)": [20, 30, 40, 50, 60, 70, 80],
    "Comprimento (mm)": [1000.0, 1000.3, 1000.6, 1000.9, 1001.2, 1001.5, 1001.8]
}
df = pd.DataFrame(data)

col1, col2 = st.columns([1, 2])

with col1:
    st.markdown("### 📊 Dados Experimentais")
    st.table(df)
    
    if st.button("🚀 Executar Ajuste", type="primary"):
        x = df["Temperatura (C)"].values
        y = df["Comprimento (mm)"].values
        
        results = least_squares_fit(x, y)
        
        st.success("Ajuste Realizado!")
        st.metric("Coeficiente R²", f"{results['r_squared']:.4f}")
        st.latex(rf"L(T)_{{calc}} = {results['a']:.4f}T + {results['b']:.4f}")
        
        # Comparação teórica 
        st.markdown("---")
        st.info("**Modelo Teórico:** $L(T) = 0.03T + 999.4$")

with col2:
    if 'results' in locals():
        st.markdown("### 📈 Visualização do Ajuste")
        
        fig, ax = plt.subplots()
        ax.scatter(x, y, color='red', label='Dados Experimentais')
        ax.plot(x, results['y_pred'], label='Ajuste Linear (MMQ)', linestyle='--')
        
        # Linha teórica para comparação
        y_teorico = 0.03 * x + 999.4
        ax.plot(x, y_teorico, label='Modelo Teórico', alpha=0.5)
        
        ax.set_xlabel("Temperatura (°C)")
        ax.set_ylabel("Comprimento (mm)")
        ax.legend()
        ax.grid(True, alpha=0.3)
        
        st.pyplot(fig)
        
        # Tabela comparativa de erros
        st.markdown("### Análise de Resíduos")
        df_comp = df.copy()
        df_comp["Predito (mm)"] = results["y_pred"]
        df_comp["Resíduo"] = df_comp["Comprimento (mm)"] - df_comp["Predito (mm)"]
        st.dataframe(df_comp.style.format("{:.4f}"))