"""
📱 ENCUESTA WEB RESPONSIVE
Versión web que funciona en cualquier dispositivo
Ejecutar con: streamlit run encuesta_web.py
"""

import streamlit as st
import pandas as pd
from datetime import datetime
import os

# Configuración de la página
st.set_page_config(
    page_title="Encuesta de Satisfacción",
    page_icon="📊",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# CSS personalizado para que se vea profesional
st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    .stButton>button {
        width: 100%;
        background-color: #667eea;
        color: white;
        font-weight: bold;
        border-radius: 10px;
        padding: 15px;
        font-size: 18px;
    }
    .stButton>button:hover {
        background-color: #5568d3;
        border-color: #5568d3;
    }
    .success-box {
        padding: 20px;
        border-radius: 10px;
        background-color: #d4edda;
        border: 2px solid #28a745;
        margin: 20px 0;
    }
    div[data-testid="stMarkdownContainer"] h1 {
        color: white;
        text-align: center;
    }
    div[data-testid="stMarkdownContainer"] h3 {
        color: white;
    }
    </style>
""", unsafe_allow_html=True)

# Nombre del archivo Excel
ARCHIVO_EXCEL = "encuestas_web_resultados.xlsx"

def guardar_respuestas(datos):
    """Guarda las respuestas en Excel"""
    try:
        # Verificar si existe el archivo
        if os.path.exists(ARCHIVO_EXCEL):
            df_existente = pd.read_excel(ARCHIVO_EXCEL)
            df_nuevo = pd.DataFrame([datos])
            df_final = pd.concat([df_existente, df_nuevo], ignore_index=True)
        else:
            df_final = pd.DataFrame([datos])
        
        # Guardar
        df_final.to_excel(ARCHIVO_EXCEL, index=False)
        return True, len(df_final)
    except Exception as e:
        return False, str(e)

def obtener_estadisticas():
    """Obtiene estadísticas de las encuestas"""
    if not os.path.exists(ARCHIVO_EXCEL):
        return None
    
    df = pd.read_excel(ARCHIVO_EXCEL)
    
    stats = {
        'total': len(df),
        'edad_promedio': df['Edad'].mean() if 'Edad' in df.columns else 0,
        'satisfaccion': df['Satisfacción'].value_counts().to_dict() if 'Satisfacción' in df.columns else {},
        'recomendacion': df['Recomendarías'].value_counts().to_dict() if 'Recomendarías' in df.columns else {}
    }
    
    return stats

# Inicializar estado de sesión
if 'enviado' not in st.session_state:
    st.session_state.enviado = False

# Header
st.markdown("# 📊 Encuesta de Satisfacción 2026")
st.markdown("### ✨ Tu opinión nos importa")

# Si ya se envió, mostrar mensaje de éxito
if st.session_state.enviado:
    st.markdown("""
        <div class="success-box">
            <h2 style="color: #28a745; text-align: center;">✅ ¡Encuesta enviada con éxito!</h2>
            <p style="text-align: center; color: #155724; font-size: 18px;">
                Gracias por tu tiempo. Tus respuestas han sido guardadas.
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    # Mostrar estadísticas
    stats = obtener_estadisticas()
    if stats:
        st.markdown("---")
        st.markdown("### 📈 Estadísticas Generales")
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("📋 Total de encuestas", stats['total'])
        with col2:
            st.metric("👥 Edad promedio", f"{stats['edad_promedio']:.1f} años")
        
        if stats['satisfaccion']:
            st.markdown("#### Niveles de Satisfacción")
            for nivel, cantidad in stats['satisfaccion'].items():
                st.write(f"• {nivel}: **{cantidad}**")
        
        if stats['recomendacion']:
            st.markdown("#### ¿Recomendarían el servicio?")
            for respuesta, cantidad in stats['recomendacion'].items():
                st.write(f"• {respuesta}: **{cantidad}**")
    
    # Botón para nueva encuesta
    if st.button("🔄 Realizar otra encuesta"):
        st.session_state.enviado = False
        st.rerun()

else:
    # Formulario de encuesta
    with st.form("encuesta_form"):
        st.markdown("---")
        
        # Pregunta 1: Nombre
        nombre = st.text_input(
            "1️⃣ ¿Cuál es tu nombre? *",
            placeholder="Escribe tu nombre aquí..."
        )
        
        # Pregunta 2: Edad
        edad = st.number_input(
            "2️⃣ ¿Cuántos años tienes? *",
            min_value=1,
            max_value=120,
            value=25,
            step=1
        )
        
        # Pregunta 3: Ciudad
        ciudad = st.text_input(
            "3️⃣ ¿De qué ciudad eres? *",
            placeholder="Tu ciudad..."
        )
        
        # Pregunta 4: Satisfacción
        satisfaccion = st.select_slider(
            "4️⃣ ¿Qué tan satisfecho estás con nuestro servicio? *",
            options=[
                "😡 Muy insatisfecho",
                "😕 Insatisfecho",
                "😐 Neutral",
                "😊 Satisfecho",
                "😍 Muy satisfecho"
            ],
            value="😐 Neutral"
        )
        
        # Pregunta 5: Recomendación
        recomendacion = st.radio(
            "5️⃣ ¿Recomendarías nuestro servicio a un amigo? *",
            ["Sí", "No", "Tal vez"],
            horizontal=True
        )
        
        # Pregunta 6: Comentarios
        comentarios = st.text_area(
            "6️⃣ Cuéntanos más sobre tu experiencia (opcional)",
            placeholder="Tus comentarios aquí...",
            height=100
        )
        
        st.markdown("---")
        
        # Botón de envío
        submitted = st.form_submit_button("📤 Enviar Encuesta", use_container_width=True)
        
        if submitted:
            # Validar campos obligatorios
            if not nombre or not ciudad:
                st.error("❌ Por favor completa todos los campos obligatorios (*)")
            else:
                # Preparar datos
                respuestas = {
                    'Nombre': nombre,
                    'Edad': edad,
                    'Ciudad': ciudad,
                    'Satisfacción': satisfaccion,
                    'Recomendarías': recomendacion,
                    'Comentarios': comentarios if comentarios else "Sin comentarios",
                    'Fecha': datetime.now().strftime("%Y-%m-%d"),
                    'Hora': datetime.now().strftime("%H:%M:%S")
                }
                
                # Guardar
                exito, resultado = guardar_respuestas(respuestas)
                
                if exito:
                    st.session_state.enviado = True
                    st.rerun()
                else:
                    st.error(f"❌ Error al guardar: {resultado}")

# Footer
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: white; opacity: 0.7;'>Powered by Streamlit | 2026</p>",
    unsafe_allow_html=True
)
