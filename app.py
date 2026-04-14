import streamlit as st
# Título
st.title("Calculadora de Promedio")

# Inputs (como input pero visual)
nombre = st.text_input("Ingresa tu nombre:")
nota1 = st.number_input("Nota 1:", min_value=0.0, max_value=20.0)
nota2 = st.number_input("Nota 2:", min_value=0.0, max_value=20.0)
nota3 = st.number_input("Nota 3:", min_value=0.0, max_value=20.0)

# Botón
if st.button("Calcular promedio"):
    
    promedio = (nota1 + nota2 + nota3) / 3
    
    st.write(f"Hola {nombre}")
    st.write(f"Tu promedio es: {promedio:.2f}")
    
    # Condicionales
    if promedio >= 18:
        st.success("Excelente 🔥")
    elif promedio >= 11:
        st.warning("Aprobado 👍")
    else:
        st.error("Desaprobado 💀")