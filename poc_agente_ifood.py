"""
POC - Agente de Reembolsos iFood
Demonstração de RAG com base de conhecimento real
"""

import streamlit as st
import pandas as pd
from typing import List, Dict
import os

# Configuração da página
st.set_page_config(
    page_title="Agente iFood - Reembolsos",
    page_icon="ifood-logo.png",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS customizado com cores do iFood
st.markdown("""
<style>
    /* Cores do iFood */
    :root {
        --ifood-red: #EA1D2C;
        --ifood-dark-red: #C41E24;
        --ifood-light-gray: #F6F6F6;
    }

    /* Header principal */
    .main-header {
        background: linear-gradient(135deg, #EA1D2C 0%, #C41E24 100%);
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }

    .main-header h1 {
        color: white !important;
        margin: 0;
        font-size: 2.5rem;
        font-weight: bold;
    }

    .main-header p {
        color: rgba(255,255,255,0.9);
        margin: 0.5rem 0 0 0;
        font-size: 1.1rem;
    }

    /* Botões customizados */
    .stButton>button {
        background-color: #EA1D2C;
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
    }

    .stButton>button:hover {
        background-color: #C41E24;
        box-shadow: 0 4px 12px rgba(234, 29, 44, 0.3);
        transform: translateY(-2px);
    }

    /* Cards de resposta */
    .response-card {
        background: white;
        border-left: 4px solid #EA1D2C;
        padding: 1.5rem;
        border-radius: 8px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        margin: 1rem 0;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #F6F6F6;
    }

    [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
        color: #EA1D2C;
    }

    /* Métricas */
    [data-testid="stMetricValue"] {
        color: #EA1D2C;
        font-weight: bold;
    }

    /* Text area */
    .stTextArea textarea {
        border: 2px solid #E0E0E0;
        border-radius: 8px;
        font-size: 1rem;
    }

    .stTextArea textarea:focus {
        border-color: #EA1D2C;
        box-shadow: 0 0 0 2px rgba(234, 29, 44, 0.1);
    }

    /* Exemplo cards */
    .example-card {
        background: #F6F6F6;
        padding: 1rem;
        border-radius: 8px;
        border-left: 3px solid #EA1D2C;
        margin: 0.5rem 0;
    }

    /* Confidence badges */
    .confidence-high {
        color: #00A868;
        font-weight: bold;
    }

    .confidence-medium {
        color: #FF9500;
        font-weight: bold;
    }

    .confidence-low {
        color: #EA1D2C;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Função para carregar a base de conhecimento
@st.cache_data
def load_knowledge_base():
    """Carrega o CSV com as políticas"""
    df = pd.read_csv('base_conhecimento_ifood_genai-exemplo.csv')
    return df

# Função de busca semântica simples (pode ser melhorada com embeddings)
def search_knowledge(query: str, df: pd.DataFrame, top_k: int = 3) -> List[Dict]:
    """
    Busca simples por palavras-chave na base
    Em produção: usar embeddings + vector DB
    """
    query_lower = query.lower()
    
    # Score baseado em keywords
    df['score'] = df['pergunta'].str.lower().apply(
        lambda x: sum(word in x for word in query_lower.split())
    )
    
    # Pega top k resultados
    results = df.nlargest(top_k, 'score')
    
    return results.to_dict('records')

# Função para calcular confiança
def calculate_confidence(results: List[Dict]) -> float:
    """Calcula nível de confiança baseado nos resultados"""
    if not results:
        return 0.0
    
    max_score = results[0]['score']
    
    if max_score >= 3:
        return 0.9  # Alta confiança
    elif max_score >= 2:
        return 0.7  # Média confiança
    elif max_score >= 1:
        return 0.5  # Baixa confiança
    else:
        return 0.2  # Muito baixa

# Função para gerar resposta
def generate_response(query: str, results: List[Dict], confidence: float) -> str:
    """Gera resposta baseada nos resultados e confiança"""

    if confidence < 0.5:
        return """<div style="background: #FFF3CD; padding: 1.5rem; border-left: 5px solid #FFC107; border-radius: 8px;"><div style="font-size: 1.1rem; color: #856404; font-weight: bold; margin-bottom: 1rem;">⚠️ CONFIANÇA BAIXA - FALLBACK ATIVADO</div><p style="color: #856404; margin-bottom: 1rem;">Não encontrei informações suficientes na base de políticas para responder com segurança.</p><div style="background: white; padding: 1rem; border-radius: 4px; margin-top: 1rem;"><strong style="color: #856404;">Próximos passos sugeridos:</strong><ol style="margin: 0.5rem 0 0 1.2rem; color: #666;"><li>Abrir ticket interno para validação manual</li><li>Consultar a política oficial atualizada</li><li>Encaminhar para supervisor se valor alto</li></ol></div></div>"""

    # Monta resposta com as políticas encontradas
    status_text = "✓ ALTA CONFIANÇA" if confidence >= 0.8 else "! MÉDIA CONFIANÇA"
    status_color = "#00A868" if confidence >= 0.8 else "#FF9500"
    bg_color = "#E8F5E9" if confidence >= 0.8 else "#FFF3E0"

    response = f'<div style="background: {bg_color}; padding: 1.2rem; border-left: 5px solid {status_color}; border-radius: 8px; margin-bottom: 1.5rem;"><div style="font-size: 1.1rem; color: {status_color}; font-weight: bold;">{status_text} ({confidence*100:.0f}%)</div><p style="color: #666; margin: 0.5rem 0 0 0; font-size: 0.95rem;">Resposta baseada nas políticas oficiais do sistema</p></div>'

    # Processa os resultados encontrados
    for i, result in enumerate(results[:2], 1):
        if result['score'] > 0:
            response += f'<div style="background: white; border: 2px solid #E0E0E0; border-radius: 8px; padding: 1.5rem; margin-bottom: 1rem;"><div style="background: #EA1D2C; color: white; display: inline-block; padding: 0.3rem 0.8rem; border-radius: 4px; font-weight: bold; margin-bottom: 1rem;">{result["categoria"].upper()}</div><div style="margin-bottom: 1rem;"><strong style="color: #333;">Pergunta relacionada:</strong><p style="color: #666; margin: 0.3rem 0 0 0; font-style: italic;">"{result["pergunta"]}"</p></div><div style="background: #F8F9FA; padding: 1rem; border-radius: 6px; border-left: 3px solid #EA1D2C;"><strong style="color: #EA1D2C;">RESPOSTA:</strong><p style="color: #333; margin: 0.5rem 0 0 0; line-height: 1.6;">{result["resposta"]}</p></div><div style="margin-top: 0.8rem; padding-top: 0.8rem; border-top: 1px solid #E0E0E0;"><small style="color: #999;"><strong>Fonte:</strong> {result["fonte"]}</small></div></div>'

    if confidence < 0.8:
        response += '<div style="background: #FFF9E6; padding: 1rem; border-left: 4px solid #FFB300; border-radius: 6px; margin-top: 1rem;"><strong style="color: #F57C00;">⚠️ ATENÇÃO:</strong><span style="color: #666;"> Recomendo validação adicional antes de tomar ação definitiva.</span></div>'

    return response

# Interface principal
def main():
    # Header customizado com logo do iFood
    col1, col2 = st.columns([1, 5])
    with col1:
        # Logo do iFood oficial
        try:
            st.image("ifood-logo-png_seeklogo-463141.png", width=150)
        except:
            st.markdown("""
            <div style="background: #EA1D2C; padding: 1.5rem; border-radius: 12px; text-align: center;">
                <span style="color: white; font-size: 2rem; font-weight: bold; font-style: italic;">ifood</span>
            </div>
            """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div style="padding-top: 1.5rem;">
            <h1 style="color: #EA1D2C; margin: 0; font-size: 2.2rem;">Agente de Reembolsos</h1>
            <p style="color: #666; margin: 0.5rem 0 0 0; font-size: 1rem;">
                Assistente Inteligente para Decisões de Reembolso e Cancelamento
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<hr style='margin: 2rem 0 1.5rem 0; border: none; border-top: 2px solid #EA1D2C;'>", unsafe_allow_html=True)
    
    # Carrega base
    df = load_knowledge_base()
    
    # Sidebar com informações
    with st.sidebar:
        st.header("Base de Conhecimento")
        st.metric("Total de Políticas", len(df))
        st.metric("Categorias", df['categoria'].nunique())

        st.markdown("---")
        st.subheader("Categorias disponíveis:")
        for cat in df['categoria'].unique():
            count = len(df[df['categoria'] == cat])
            st.write(f"• {cat.title()}: {count}")

        st.markdown("---")
        st.info("**Dica:** Faça perguntas sobre reembolsos, cancelamentos, fraudes, etc.")
    
    # Área de input com design melhorado
    st.markdown("### Faça sua Pergunta")

    user_query = st.text_area(
        "Digite sua pergunta sobre políticas de reembolso/cancelamento:",
        placeholder="Ex: O cliente pode pedir reembolso após o pedido sair para entrega?",
        height=120,
        label_visibility="collapsed"
    )

    col1, col2, col3 = st.columns([2, 2, 8])
    with col1:
        search_button = st.button("Consultar", type="primary", use_container_width=True)
    with col2:
        if st.button("Limpar", use_container_width=True):
            st.rerun()
    
    # Processamento
    if search_button and user_query:
        with st.spinner("Consultando base de conhecimento e analisando políticas..."):
            # Busca
            results = search_knowledge(user_query, df)
            
            # Calcula confiança
            confidence = calculate_confidence(results)
            
            # Gera resposta
            response = generate_response(user_query, results, confidence)
            
            # Mostra resultado
            st.markdown("---")
            st.markdown("### Resposta do Agente")
            st.markdown(response, unsafe_allow_html=True)

            # Debug info (expansível)
            with st.expander("Detalhes técnicos (Debug)"):
                st.write("**Nível de confiança:**", f"{confidence*100:.1f}%")
                st.write("**Resultados encontrados:**", len([r for r in results if r['score'] > 0]))
                st.write("**Dados recuperados:**")
                st.dataframe(pd.DataFrame(results)[['categoria', 'pergunta', 'score']])
    
    # Exemplos de uso
    st.markdown("---")
    st.markdown("### Exemplos de Perguntas")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="example-card">
            <strong style="color: #EA1D2C;">Casos Comuns</strong><br><br>
            • "Quando o cliente tem direito a reembolso total?"<br>
            • "O restaurante cancelou por falta de ingrediente, e agora?"<br>
            • "Cliente foi cobrado duas vezes, o que fazer?"
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="example-card">
            <strong style="color: #EA1D2C;">Casos de Exceção</strong><br><br>
            • "Pedido saiu para entrega mas cliente desistiu"<br>
            • "Suspeita de fraude no pagamento"<br>
            • "Pedido não chegou mas consta como entregue"
        </div>
        """, unsafe_allow_html=True)
    
    # Footer estilizado
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; padding: 1rem; color: #666;">
        <p style="margin: 0;"><strong>Base de conhecimento simulada para fins educacionais</strong></p>
        <p style="margin: 0.5rem 0 0 0; font-size: 0.9rem;">
            Desenvolvido para desafio iFood GenAI | POC de RAG com Streamlit
        </p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
