import streamlit as st
from leia.cliente_ollama import consultar_model
from leia.interface.style import STYLE
from leia.prompts import gerar_prompt_sistema

<<<<<<< HEAD

MODELO = "gpt-oss:20b"


=======
>>>>>>> b60fde4e0336fcdcd501ec3ff746c9e84b6fefdc
def aplicar_estilo_figma():
    st.markdown(
        STYLE,
        unsafe_allow_html=True,
    )

def processar_pergunta(pergunta_usuario: str, modelo_ia: str):
    pergunta_usuario = pergunta_usuario.strip()
    if not pergunta_usuario:
        st.warning("Digite uma pergunta antes de enviar.")
        return

    mensagens = list(st.session_state.get("mensagens", []))
    mensagens.append({"role": "user", "content": pergunta_usuario})

    with st.chat_message("user"):
        st.markdown(pergunta_usuario)

    with st.chat_message("assistant"):
        try:
            trechos = consultar_model(modelo=modelo_ia, mensagens=mensagens)

            texto_resposta = st.write_stream(
                trecho.message.content
                for trecho in trechos
                if trecho.message.content
            )
        except Exception as erro:
            st.error(f"Erro ao gerar a resposta: {erro}")
            return

        if not texto_resposta or not texto_resposta.strip():
            st.warning("O modelo retornou uma resposta sem texto.")
            return

        st.session_state.mensagens.append({"role": "user", "content": pergunta_usuario})
        st.session_state.mensagens.append({"role": "assistant", "content": texto_resposta})


def iniciar_interface():
    st.set_page_config(
        page_title="LeIA - Lecionador Inteligente e Adaptativo",
        page_icon="🤖",
        layout="wide"
    )

    aplicar_estilo_figma()

    # -------------------------------------------------------------
    # BARRA LATERAL (Painel de Mapeamento Cognitivo e Pedagógico)
    # -------------------------------------------------------------
    st.sidebar.markdown("## ⚙️ Painel do Aluno")
    st.sidebar.caption("Personalize sua experiência de tutoria em APC.")
    st.sidebar.divider()

    modelo_ia_selectbox = st.sidebar.selectbox(
        "Modelo de IA",
        ["GPT-OSS", "QWEN3.5", "QWEN2.5-CODER"]
    )

    MODELO = modelo_ia_selectbox

    nivel_aluno = st.sidebar.selectbox(
        "Nível atual em programação",
        ["Iniciante Absoluto", "Iniciante", "Intermediário"]
    )

    # Menu de Estilo de Aprendizagem idêntico ao Figma com todas as opções solicitadas
    estilo_escolhido = st.sidebar.radio(
        "Como você prefere aprender?",
        [
            "💡 Analogias Práticas (Exemplos do dia a dia)",
            "📐 Passo a Passo Lógico (Estrutura mental e matemática)",
            "🧱 Blocos Estruturados (Sintaxe e lógica direta)",
            "🛠️ Depuração de Código (Investigue o erro antes da correção)",
            "❓ Revisão por Perguntas (Perguntas curtas com retorno imediato)",
            "✏️ Outros (Escreva o modelo que deseja usar)"
        ]
    )

    # Se o aluno escolher "Outros", exibe campo de texto personalizado na barra lateral
    outro_estilo = ""
    estilo_final = estilo_escolhido
    if "Outros" in estilo_escolhido:
        outro_estilo = st.sidebar.text_input(
            "Descreva seu modelo personalizado:",
            placeholder="Ex: Foco em analogias com música..."
        )
        outro_estilo_limpo = outro_estilo.strip()
        estilo_final = (
            f"Outros: {outro_estilo_limpo}"
            if outro_estilo_limpo
            else "Outros: modelo personalizado não informado"
        )

    topico_estudo = st.sidebar.selectbox(
        "Tópico de estudo atual",
        [
            "Laços de Repetição (for/while)",
            "Variáveis e Tipos de Dados",
            "Estruturas Condicionais (if/else)",
            "Funções em Python",
            "Listas e Dicionários"
        ]
    )

    objetivo_aluno = st.sidebar.text_area(
        "O que você quer alcançar?",
        placeholder="Quero aprender Python de forma construtiva, passo a passo, até chegar à resposta...",
        height=85
    )

    botao_aplicar = st.sidebar.button("✨ Aplicar Preferências")

    # -------------------------------------------------------------
    # GERENCIAMENTO DE ESTADO E PROMPT SOCRÁTICO
    # -------------------------------------------------------------
    if "mensagens" not in st.session_state or botao_aplicar:
        prompt_sistema = gerar_prompt_sistema(
            nivel_aluno=nivel_aluno,
            estilo_escolhido=estilo_escolhido,
            topico_estudo=topico_estudo,
            objetivo_aluno=objetivo_aluno,
            estilo_personalizado=outro_estilo
        )

        st.session_state.mensagens = [
            {"role": "system", "content": prompt_sistema},
            {
                "role": "assistant",
                "content": (
                    f"Olá! Vi que você quer estudar **{topico_estudo}** usando **{estilo_final}**. "
                    f"Vamos lá: pense no processo de forma construtiva. "
                    f"Qual é o seu primeiro passo ou desafio com código hoje?"
                )
            }
        ]

    # -------------------------------------------------------------
    # ÁREA PRINCIPAL (Cabeçalho, Sugestões Rápidas e Chat)
    # -------------------------------------------------------------
    st.markdown('<div class="titulo-leia">🤖 LeIA: Lecionador Inteligente e Adaptativo</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="subtitulo-leia">Sua plataforma inteligente e adaptativa para o aprendizado de Algoritmos e Programação de Computadores (APC).</div>',
        unsafe_allow_html=True
    )

    st.caption("💡 Sugestões rápidas para começar:")
    col1, col2, col3 = st.columns(3)
    sugestao_clicada = None

    with col1:
        if st.button("O que range(5) faz?"):
            sugestao_clicada = "O que range(5) faz no Python?"
    with col2:
        if st.button("Como repetir até uma condição?"):
            sugestao_clicada = "Como repetir até uma condição em Python?"
    with col3:
        if st.button("Quero um exercício prático"):
            sugestao_clicada = "Me dê um exercício prático guiado"

    st.divider()

    # Renderização do histórico do chat
    for msg in st.session_state.mensagens:
        if msg["role"] != "system":
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])

    # Dispara pergunta se o aluno clicou em uma sugestão rápida
    if sugestao_clicada:
        processar_pergunta(sugestao_clicada, MODELO)
        st.rerun()

    if pergunta := st.chat_input("Digite sua dúvida ou cole um trecho de código Python..."):
        if pergunta == "/balloons":
            st.balloons()
        else:
            processar_pergunta(pergunta, MODELO)