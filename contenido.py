import streamlit as st
import requests
     
# Configuración de la página
st.set_page_config(
    page_title="Conversor de Monedas",
    page_icon="💰"
)
 
st.title("💰 Conversor de Monedas")

API_URL = "https://api.frankfurter.dev"

# Lista de monedas fija
currency_list = [ 
    "USD",
    "EUR",
    "COP",
    "MXN",
    "GBP",
    "JPY",
    "BRL",
    "CAD",
    "AUD",
    "CHF"
]

# Interfaz
col1, col2 = st.columns(2)

with col1:
    from_currency = st.selectbox(
        "Moneda origen",
        currency_list,
        index=0
    )

with col2:
    to_currency = st.selectbox(
        "Moneda destino",
        currency_list,
        index=2
    )

amount = st.number_input(
    "Cantidad",
    min_value=0.0,
    value=1.0,
    step=1.0
)

# Conversión
if st.button("Convertir"):

    if from_currency == to_currency:
        st.warning("Selecciona dos monedas diferentes.")

    else:
        try:
            response = requests.get(
                f"{API_URL}/latest",
                params={
                    "amount": amount,
                    "from": from_currency,
                    "to": to_currency
                },
                timeout=10
            )

            response.raise_for_status()

            data = response.json()

            result = data["rates"][to_currency]

            st.success(
                f"{amount:.2f} {from_currency} = "
                f"{result:.2f} {to_currency}"
            )

            st.info(f"Fecha de la tasa: {data['date']}")

        except requests.exceptions.Timeout:
            st.error("La API tardó demasiado en responder.")

        except requests.exceptions.ConnectionError:
            st.error("No se pudo conectar con la API.")

        except Exception as e:
            st.error(f"Ocurrió un error: {e}")

st.markdown("---")
st.caption("Datos obtenidos desde Frankfurter.")