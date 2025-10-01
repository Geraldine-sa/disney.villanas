import streamlit as st

st.set_page_config(page_title="Villanas de Disney Quiz", page_icon="🧙‍♀️")

st.title("🧙‍♀️ Villanas de Disney Quiz")
st.write("Responde correctamente las 5 preguntas para desbloquear una lluvia de 🍕 ¡suerte!")

# Lista de preguntas
quiz = [
    {
        "pregunta": "¿Quién es la villana de 'La Sirenita'?",
        "opciones": ["Úrsula", "Cruella", "Maléfica", "Gothel"],
        "respuesta": "Úrsula"
    },
    {
        "pregunta": "¿Qué villana maldijo a Aurora en 'La Bella Durmiente'?",
        "opciones": ["Lady Tremaine", "Maléfica", "Yzma", "Madame Medusa"],
        "respuesta": "Maléfica"
    },
    {
        "pregunta": "¿Cuál es el nombre de la villana que encierra a Rapunzel en 'Enredados'?",
        "opciones": ["Gothel", "Cruella", "Grimhilde", "Úrsula"],
        "respuesta": "Gothel"
    },
    {
        "pregunta": "¿Quién es la villana de '101 Dálmatas'?",
        "opciones": ["Grimhilde", "Yzma", "Cruella de Vil", "Gothel"],
        "respuesta": "Cruella de Vil"
    },
    {
        "pregunta": "¿Qué villana es la madrastra de Cenicienta?",
        "opciones": ["Lady Tremaine", "Madre Gothel", "Úrsula", "Maléfica"],
        "respuesta": "Lady Tremaine"
    }
]

respuestas_usuario = []
correctas = 0

with st.form("quiz_form"):
    for i, item in enumerate(quiz):
        seleccion = st.radio(f"{i+1}. {item['pregunta']}", item["opciones"], key=f"q{i}")
        respuestas_usuario.append((seleccion, item["respuesta"]))
    enviado = st.form_submit_button("Enviar respuestas")

if enviado:
    for seleccion, correcta in respuestas_usuario:
        if seleccion == correcta:
            correctas += 1

    st.subheader(f"✅ Obtuviste {correctas} de 5 respuestas correctas")

    if correctas == 5:
        st.success("¡Felicidades! Has respondido todo correctamente 🍕")
        with open("pizza_rain.html", "r", encoding="utf-8") as file:
            animacion = file.read()
        st.components.v1.html(animacion, height=500)
    else:
        st.info("¡Casi! Intenta de nuevo para ver la lluvia de pizzas 🍕")
