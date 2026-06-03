import streamlit as st
import requests

st.set_page_config(
    page_title="Conversor de Monedas",
    page_icon="💰"
)

st.title("💰 Conversor de Monedas")

monedas = {
    "Dólar estadounidense (USD)": "USD",
    "Euro (EUR)": "EUR",
    "Peso colombiano (COP)": "COP",
    "Peso mexicano (MXN)": "MXN",
    "Libra esterlina (GBP)": "GBP",
    "Yen japonés (JPY)": "JPY",
    "Real brasileño (BRL)": "BRL"
}

# Tasas de respaldo (offline)
tasas_respaldo = {
    "USD": {"COP": 4000, "EUR": 0.85, "MXN": 19.0, "GBP": 0.74, "JPY": 145, "BRL": 5.4},
    "COP": {"USD": 0.00025, "EUR": 0.00021, "MXN": 0.0048, "GBP": 0.00018, "JPY": 0.036, "BRL": 0.0013},
    "EUR": {"USD": 1.17, "COP": 4700, "MXN": 22.3, "GBP": 0.87, "JPY": 170, "BRL": 6.3},
    "MXN": {"USD": 0.053, "COP": 210, "EUR": 0.045, "GBP": 0.039, "JPY": 7.7, "BRL": 0.29},
    "GBP": {"USD": 1.35, "COP": 5400, "EUR": 1.15, "MXN": 25.5, "JPY": 195, "BRL": 7.2},
    "JPY": {"USD": 0.0069, "COP": 28, "EUR": 0.0059, "MXN": 0.13, "GBP": 0.0051, "BRL": 0.037},
    "BRL": {"USD": 0.185, "COP": 740, "EUR": 0.16, "MXN": 3.45, "GBP": 0.14, "JPY": 27}
}

origen_nombre = st.selectbox(
    "Moneda origen",
    list(monedas.keys())
)

destino_nombre = st.selectbox(
    "Moneda destino",
    list(monedas.keys()),
    index=2
)

cantidad = st.number_input(
    "Cantidad",
    min_value=0.01,
    value=1.00,
    step=0.01
)

if st.button("Convertir"):

    origen = monedas[origen_nombre]
    destino = monedas[destino_nombre]

    # Si son iguales
    if origen == destino:
        st.success(f"{cantidad:.2f} {origen} = {cantidad:.2f} {destino}")

    else:
        try:
            # API principal
            url = f"https://api.frankfurter.app/latest?amount={cantidad}&from={origen}&to={destino}"

            respuesta = requests.get(url, timeout=5)
            respuesta.raise_for_status()

            datos = respuesta.json()

            resultado = datos["rates"][destino]

            st.success(
                f"{cantidad:.2f} {origen} = "
                f"{resultado:.2f} {destino}"
            )

            st.info(f"Fecha de actualización: {datos['date']}")

        except Exception:
            # Respaldo offline
            tasa = tasas_respaldo.get(origen, {}).get(destino)

            if tasa:
                resultado = cantidad * tasa

                st.warning(
                    "⚠️ No fue posible conectarse a la API. "
                    "Se están usando tasas de respaldo."
                )

                st.success(
                    f"{cantidad:.2f} {origen} = "
                    f"{resultado:.2f} {destino}"
                )
            else:
                st.error("No existe una tasa de conversión disponible.")

st.markdown("---")
st.caption("Conversor de monedas con API y modo de respaldo.")