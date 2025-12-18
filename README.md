## Implementação de Regressão Linear (Mínimos Quadrados)

Este projeto é uma aplicação web interativa desenvolvida em Python para realizar o ajuste de curvas através do Método dos Mínimos Quadrados (MMQ). A ferramenta foi aplicada especificamente para modelar a dilatação térmica de uma barra metálica, calculando o coeficiente de determinação $R^2$ e comparando os resultados com modelos teóricos.

### 🛠️ Tecnologias Utilizadas

* **Frontend:** Streamlit
* **Motor Matemático:** SymPy & NumPy
* **Processamento de Dados:** Pandas
* **Gráficos:** Matplotlib

### 📊 Problema Aplicado

O sistema resolve o problema de dilatação térmica linear definido por:
* **Dados:** Comprimento da barra em função da temperatura (20°C a 80°C).
* **Objetivo:** Ajustar a reta $y = ax + b$ e validar o modelo teórico $L(T) = 0.03T + 999.4$.

### 📦 Como Executar

Certifique-se de ter o Python instalado. Siga os passos abaixo no terminal:

#### Crie e ative o ambiente virtual para isolar as dependências:

```bash
py -m venv venv
source venv/Scripts/activate
```

#### Instale as dependências:

```bash
pip install -r requirements.txt
```

#### Execute o programa:

```bash
streamlit run src/app.py
```