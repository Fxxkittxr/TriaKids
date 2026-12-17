import streamlit as st

# ==========================================
# CONFIGURAÇÃO DA PÁGINA E ESTILOS (CSS)
# ==========================================
st.set_page_config(
    page_title="TriaKids - SB | Triagem Odontológica Escolar",
    page_icon="🦷",
    layout="centered",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
    .stApp {
        background-color: #F4F6F6;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    div.stButton > button[kind="primary"] {
        background-color: #186666 !important;
        border-color: #186666 !important;
        color: white !important;
        border-radius: 8px !important;
        font-weight: 500 !important;
        padding: 0.5rem 1.2rem !important;
    }
    div.stButton > button[kind="primary"]:hover {
        background-color: #124E4E !important;
        border-color: #124E4E !important;
    }

    div.stButton > button[kind="secondary"] {
        background-color: #FFFFFF !important;
        border: 1px solid #D5DBDB !important;
        color: #186666 !important;
        border-radius: 8px !important;
        font-weight: 500 !important;
    }

    .badge-verde {
        background-color: #E6F4F1;
        color: #186666;
        padding: 4px 10px;
        border-radius: 12px;
        font-size: 12px;
        font-weight: 600;
        display: inline-block;
    }
    .badge-vermelho {
        background-color: #FDEDEC;
        color: #C0392B;
        padding: 4px 10px;
        border-radius: 12px;
        font-size: 12px;
        font-weight: 600;
        display: inline-block;
    }
    .badge-amarelo {
        background-color: #FEF9E7;
        color: #B7950B;
        padding: 4px 10px;
        border-radius: 12px;
        font-size: 12px;
        font-weight: 600;
        display: inline-block;
    }
    .badge-cinza {
        background-color: #F2F4F4;
        color: #566573;
        padding: 4px 10px;
        border-radius: 12px;
        font-size: 12px;
        font-weight: 600;
        display: inline-block;
    }

    .info-banner {
        background-color: #E6F4F1;
        border: 1px solid #BFE3DC;
        color: #186666;
        padding: 12px 16px;
        border-radius: 8px;
        font-size: 13px;
        margin-top: 16px;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# INICIALIZAÇÃO DOS DADOS (SESSION STATE)
# ==========================================
if "page" not in st.session_state:
    st.session_state.page = "splash"

if "dentista" not in st.session_state:
    st.session_state.dentista = {"nome": "Marina Lima", "sigla": "ML", "cro": "12345 / SC"}

if "escola_selecionada" not in st.session_state:
    st.session_state.escola_selecionada = "CEI Professora Salete Konecki"

if "turma_selecionada" not in st.session_state:
    st.session_state.turma_selecionada = "5º ano A"

if "aluno_selecionado" not in st.session_state:
    st.session_state.aluno_selecionado = "A001"

if "escolas" not in st.session_state:
    st.session_state.escolas = [
        {
            "nome": "CEI Professora Salete Konecki",
            "bairro": "Vila Nova",
            "endereco": "R. Laércio Beninca, 295-481 - Vila Nova",
            "cidade": "Joinville / SC",
            "cep": "89237-328",
            "telefone": "(47) 3433-5487",
            "diretor": "Luciana da Silva",
            "coordenador": "Amanda Ribeiro",
            "turnos": "Matutino / Vespertino",
            "obs": "CEI Professora Salete Konecki – SED.UEI.CEISK é um estabelecimento educacional público da Secretaria de Educação – SED, do Município de Joinville (SC), responsável por oferecer atendimento no âmbito da Educação Infantil.",
            "dentistas": "Marina Lima · Rafael Costa",
            "status": "Em visita",
            "alunos_total": 180,
            "turmas_total": 9,
            "avaliados": 112
        },
        {
            "nome": "E.M. Anaburgo",
            "bairro": "Vila Nova",
            "endereco": "Rua Anaburgo, s/nº - Vila Nova",
            "cidade": "Joinville / SC",
            "cep": "89237-000",
            "telefone": "(47) 3433-1122",
            "diretor": "Carlos Mendes",
            "coordenador": "Fernanda Souza",
            "turnos": "Matutino / Vespertino",
            "obs": "Unidade escolar da rede municipal de Joinville.",
            "dentistas": "Marina Lima",
            "status": "Concluída",
            "alunos_total": 350,
            "turmas_total": 14,
            "avaliados": 350
        },
        {
            "nome": "E.E.M. Bailarina Liselott Trinks",
            "bairro": "Vila Nova",
            "endereco": "Rua Principal, 100 - Vila Nova",
            "cidade": "Joinville / SC",
            "cep": "89237-100",
            "telefone": "(47) 3433-3344",
            "diretor": "Roberto Alves",
            "coordenador": "Juliana Dias",
            "turnos": "Matutino / Vespertino",
            "obs": "Escola Estadual de Ensino Médio.",
            "dentistas": "Rafael Costa",
            "status": "Visita realizada",
            "alunos_total": 750,
            "turmas_total": 22,
            "avaliados": 540
        },
        {
            "nome": "E.M. Professora Lacy Luiza da Cruz Flores",
            "bairro": "Vila Nova",
            "endereco": "Rua das Flores, 250 - Vila Nova",
            "cidade": "Joinville / SC",
            "cep": "89237-200",
            "telefone": "(47) 3433-5566",
            "diretor": "Patrícia Gomes",
            "coordenador": "Marcos Silva",
            "turnos": "Matutino / Vespertino",
            "obs": "Unidade escolar municipal.",
            "dentistas": "Rafael Costa",
            "status": "Em visita",
            "alunos_total": 640,
            "turmas_total": 18,
            "avaliados": 240
        },
        {
            "nome": "E.M. Professor Bernardo Tank",
            "bairro": "Vila Nova",
            "endereco": "Rua Bernardo Tank, 500 - Vila Nova",
            "cidade": "Joinville / SC",
            "cep": "89237-300",
            "telefone": "(47) 3433-7788",
            "diretor": "Sônia Regina",
            "coordenador": "André Luiz",
            "turnos": "Matutino / Vespertino",
            "obs": "Unidade escolar municipal.",
            "dentistas": "Marina Lima",
            "status": "Visita realizada",
            "alunos_total": 1100,
            "turmas_total": 18,
            "avaliados": 365
        },
        {
            "nome": "E.M. Valentim João da Rocha",
            "bairro": "Vila Nova",
            "endereco": "Rua Valentim, 800 - Vila Nova",
            "cidade": "Joinville / SC",
            "cep": "89237-400",
            "telefone": "(47) 3433-9900",
            "diretor": "Cláudio Ferreira",
            "coordenador": "Beatriz Lima",
            "turnos": "Matutino / Vespertino",
            "obs": "Unidade escolar municipal.",
            "dentistas": "Sem profissional em triagem",
            "status": "Não iniciada",
            "alunos_total": 980,
            "turmas_total": 20,
            "avaliados": 0
        }
    ]

if "turmas" not in st.session_state:
    st.session_state.turmas = [
        {"nome": "5º ano A", "escola": "CEI Professora Salete Konecki", "etapa": "Ensino fundamental", "turno": "Manhã", "alunos_previstos": 24, "dentistas": "Marina Lima · Rafael Costa"},
        {"nome": "5º ano B", "escola": "CEI Professora Salete Konecki", "etapa": "Ensino fundamental", "turno": "Tarde", "alunos_previstos": 20, "dentistas": "Rafael Costa"},
        {"nome": "6º ano", "escola": "CEI Professora Salete Konecki", "etapa": "Ensino fundamental", "turno": "Manhã", "alunos_previstos": 19, "dentistas": "Marina Lima"},
        {"nome": "7º ano A", "escola": "CEI Professora Salete Konecki", "etapa": "Ensino fundamental", "turno": "Manhã", "alunos_previstos": 20, "dentistas": "Marina Lima"},
        {"nome": "7º ano B", "escola": "CEI Professora Salete Konecki", "etapa": "Ensino fundamental", "turno": "Tarde", "alunos_previstos": 18, "dentistas": "Marina Lima"},
        {"nome": "8º ano A", "escola": "CEI Professora Salete Konecki", "etapa": "Ensino fundamental", "turno": "Manhã", "alunos_previstos": 24, "dentistas": "Marina Lima"},
        {"nome": "8º ano B", "escola": "CEI Professora Salete Konecki", "etapa": "Ensino fundamental", "turno": "Tarde", "alunos_previstos": 21, "dentistas": "Marina Lima"},
        {"nome": "9º ano A", "escola": "CEI Professora Salete Konecki", "etapa": "Ensino fundamental", "turno": "Manhã", "alunos_previstos": 20, "dentistas": "Marina Lima"},
        {"nome": "9º ano B", "escola": "CEI Professora Salete Konecki", "etapa": "Ensino fundamental", "turno": "Tarde", "alunos_previstos": 21, "dentistas": "Marina Lima"},
    ]

if "alunos" not in st.session_state:
    st.session_state.alunos = [
        # 5º ano A
        {"codigo": "A001", "nome": "Ana Clara Martins", "idade": "10 anos", "mae": "Maria Aparecida Gomes", "cpf": "098.672.238-89", "turma": "5º ano A", "status": "Em triagem", "classificacao": "—", "dentista": "Marina Lima"},
        {"codigo": "A002", "nome": "Bruno Henrique Silva", "idade": "11 anos", "mae": "Joana Silva", "cpf": "111.222.333-44", "turma": "5º ano A", "status": "Não avaliado", "classificacao": "—", "dentista": "—"},
        {"codigo": "A003", "nome": "Clara Sofia Oliveira", "idade": "10 anos", "mae": "Lucia Oliveira", "cpf": "222.333.444-55", "turma": "5º ano A", "status": "Não avaliado", "classificacao": "—", "dentista": "—"},
        {"codigo": "A004", "nome": "Diego Alves", "idade": "10 anos", "mae": "Fernanda Alves", "cpf": "333.444.555-66", "turma": "5º ano A", "status": "Avaliado", "classificacao": "TC", "dentista": "Marina Lima"},
        {"codigo": "A005", "nome": "Elisa Martins", "idade": "11 anos", "mae": "Paula Martins", "cpf": "444.555.666-77", "turma": "5º ano A", "status": "Avaliado", "classificacao": "R1", "dentista": "Rafael Costa"},
        {"codigo": "A006", "nome": "Felipe Rocha", "idade": "10 anos", "mae": "Sandra Rocha", "cpf": "555.666.777-88", "turma": "5º ano A", "status": "Avaliado", "classificacao": "R3", "dentista": "Marina Lima"},
        {"codigo": "A007", "nome": "Gabriela Melo", "idade": "10 anos", "mae": "Cristina Melo", "cpf": "666.777.888-99", "turma": "5º ano A", "status": "Avaliado", "classificacao": "R2", "dentista": "Marina Lima"},
        {"codigo": "A008", "nome": "Hugo Pereira", "idade": "11 anos", "mae": "Renata Pereira", "cpf": "777.888.999-00", "turma": "5º ano A", "status": "Avaliado", "classificacao": "R1", "dentista": "Rafael Costa"},
        
        # 5º ano B
        {"codigo": "B001", "nome": "Isabela Santos", "idade": "10 anos", "mae": "Carla Santos", "cpf": "888.111.222-33", "turma": "5º ano B", "status": "Avaliado", "classificacao": "R1", "dentista": "Rafael Costa"},
        {"codigo": "B002", "nome": "João Pedro Costa", "idade": "11 anos", "mae": "Mariana Costa", "cpf": "999.222.333-44", "turma": "5º ano B", "status": "Não avaliado", "classificacao": "—", "dentista": "—"},
        {"codigo": "B003", "nome": "Larissa Nunes", "idade": "10 anos", "mae": "Helena Nunes", "cpf": "123.456.789-01", "turma": "5º ano B", "status": "Não avaliado", "classificacao": "—", "dentista": "—"},

        # 6º ano
        {"codigo": "C001", "nome": "Lucas Mendes", "idade": "11 anos", "mae": "Patrícia Mendes", "cpf": "234.567.890-12", "turma": "6º ano", "status": "Avaliado", "classificacao": "TC", "dentista": "Marina Lima"},
        {"codigo": "C002", "nome": "Mariana Lima Junior", "idade": "12 anos", "mae": "Cláudia Lima", "cpf": "345.678.901-23", "turma": "6º ano", "status": "Em triagem", "classificacao": "—", "dentista": "Marina Lima"},
        {"codigo": "C003", "nome": "Nicolas Ferreira", "idade": "11 anos", "mae": "Adriana Ferreira", "cpf": "456.789.012-34", "turma": "6º ano", "status": "Não avaliado", "classificacao": "—", "dentista": "—"},

        # 7º ano A
        {"codigo": "D001", "nome": "Olívia Castro", "idade": "12 anos", "mae": "Simone Castro", "cpf": "567.890.123-45", "turma": "7º ano A", "status": "Avaliado", "classificacao": "R2", "dentista": "Marina Lima"},
        {"codigo": "D002", "nome": "Pedro Henrique Dias", "idade": "13 anos", "mae": "Tatiana Dias", "cpf": "678.901.234-56", "turma": "7º ano A", "status": "Não avaliado", "classificacao": "—", "dentista": "—"},
    ]

# ==========================================
# COMPONENTES DE CABEÇALHO E NAVEGAÇÃO
# ==========================================

def render_header(breadcrumb=""):
    st.markdown("""
    <style>
        /* Força o contêiner do botão a ocupar 100% da coluna e encosta o botão na extremidade direita */
        .st-key-btn_header_escolas,
        .st-key-btn_header_escolas > div[data-testid="stButton"] {
            width: 100% !important;
            display: flex !important;
            justify-content: flex-end !important;
        }
        .st-key-btn_header_escolas button {
            margin-left: auto !important;
            margin-right: 0 !important;
            background-color: #E6F4F1 !important;
            color: #186666 !important;
            border: 1px solid #C8E6DF !important;
            border-radius: 8px !important;
            padding: 6px 16px !important;
            font-size: 13px !important;
            font-weight: 600 !important;
            width: auto !important;
            min-height: 36px !important;
            white-space: nowrap !important;
        }
        .st-key-btn_header_escolas button:hover {
            background-color: #D2ECE6 !important;
            border-color: #186666 !important;
        }
    </style>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown(
            """
            <div style="display:flex; align-items:center; gap:10px;">
                <div style="background-color:#186666; color:white; width:36px; height:36px; border-radius:8px; display:flex; align-items:center; justify-content:center; font-size:20px;">🦷</div>
                <div>
                    <div style="font-weight:700; font-size:16px; color:#1C2833; line-height:1.1;">TriaKids - SB</div>
                    <div style="font-size:10px; color:#7F8C8D; letter-spacing:0.5px;">TRIAGEM ODONTOLÓGICA ESCOLAR</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
    with col2:
        if st.button("Escolas", key="btn_header_escolas"):
            st.session_state.page = "escolas"
            st.rerun()

    st.markdown("---")
    c_sub1, c_sub2 = st.columns([2, 1])
    with c_sub1:
        st.caption(f"🎓 **Triagem odontológica** / Semestre 2026.2 {breadcrumb}")
    with c_sub2:
        st.markdown(
            f"""
            <div style="display:flex; align-items:center; justify-content:flex-end; gap:10px;">
                <div style="
                    background-color: #186666;
                    color: #FFFFFF;
                    width: 34px;
                    height: 34px;
                    border-radius: 50%;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    font-weight: 700;
                    font-size: 12px;
                    flex-shrink: 0;
                ">
                    {st.session_state.dentista['sigla']}
                </div>
                <div style="text-align:left; line-height:1.2;">
                    <div style="font-weight:700; font-size:12px; color:#1C2833;">{st.session_state.dentista['nome']}</div>
                    <div style="color:#7F8C8D; font-size:11px;">Dentista responsável</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )
    st.markdown("<br>", unsafe_allow_html=True)

def get_badge_html(status):
    if status in ["Em visita", "Concluída", "Avaliado"]:
        return f'<span class="badge-verde">{status}</span>'
    elif status in ["Não avaliado"]:
        return f'<span class="badge-vermelho">{status}</span>'
    elif status in ["Em triagem"]:
        return f'<span class="badge-amarelo">{status}</span>'
    else:
        return f'<span class="badge-cinza">{status}</span>'

# ==========================================
# TELAS DO SISTEMA
# ==========================================

# 1. TELA INICIAL (SPLASH) - CORRIGIDA VIA DEVTOOLS
def page_splash():
    st.markdown("""
    <style>
        header[data-testid="stHeader"] {
            display: none !important;
        }
        .stApp {
            background-color: #0E3838 !important;
        }
        /* Força o contêiner exato do botão a ocupar 100% da largura e centrar o conteúdo */
        .st-key-btn_acessar_splash {
            width: 100% !important;
            display: flex !important;
            justify-content: center !important;
            margin-top: -155px !important;
            position: relative !important;
            z-index: 10 !important;
        }
        .st-key-btn_acessar_splash div.stButton {
            width: auto !important;
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;
        }
        .st-key-btn_acessar_splash button {
            background-color: #E5E9E9 !important;
            color: #1C2833 !important;
            border: none !important;
            border-radius: 6px !important;
            width: 190px !important;
            height: 40px !important;
            font-weight: 600 !important;
            font-size: 13px !important;
            box-shadow: 0 2px 6px rgba(0,0,0,0.15) !important;
            transition: all 0.2s ease;
        }
        .st-key-btn_acessar_splash button:hover {
            background-color: #FFFFFF !important;
            transform: translateY(-1px);
        }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("<br><br>", unsafe_allow_html=True)

    # Cartão principal verde-petróleo
    st.markdown(
        """
        <div style="
            background-color: #155D5D;
            width: 380px;
            height: 450px;
            border-radius: 10px;
            margin: 0 auto;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            padding-bottom: 55px;
            box-shadow: 0 12px 30px rgba(0,0,0,0.35);
        ">
            <div style="
                background-color: rgba(14, 56, 56, 0.35);
                width: 72px;
                height: 72px;
                border-radius: 10px;
                display: flex;
                align-items: center;
                justify-content: center;
                margin-bottom: 18px;
            ">
                <svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M12 5.5c-1.5-1.5-4-1.5-5.5 0-1.5 1.5-1.5 4.5-.5 7.5.8 2.4 1.2 5.5 2.5 5.5 1 0 1.5-2.5 3.5-2.5s2.5 2.5 3.5 2.5c1.3 0 1.7-3.1 2.5-5.5 1-3 1-6-.5-7.5-1.5-1.5-4-1.5-5.5 0Z"/>
                    <path d="m9.5 11 1.8 1.8 3.5-3.8"/>
                </svg>
            </div>
            <div style="
                color: #FFFFFF;
                font-size: 15px;
                font-weight: 600;
                letter-spacing: 0.3px;
            ">
                TriaKids - SB
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Botão direto (sem colunas), alinhado pela classe .st-key-btn_acessar_splash
    if st.button("Acessar", key="btn_acessar_splash"):
        st.session_state.page = "login"
        st.rerun()

# 2. TELA DE LOGIN PROFISSIONAL
def page_login():
    st.markdown(
        """
        <div style="display:flex; align-items:center; gap:10px; margin-bottom:20px;">
            <div style="background-color:#186666; color:white; width:36px; height:36px; border-radius:8px; display:flex; align-items:center; justify-content:center; font-size:20px;">🦷</div>
            <div>
                <div style="font-weight:700; font-size:16px; color:#1C2833;">TriaKids - SB</div>
                <div style="font-size:10px; color:#7F8C8D;">TRIAGEM ODONTOLÓGICA ESCOLAR</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    with st.container(border=True):
        st.subheader("Acesso profissional")
        st.caption("Use seu CRO e senha para entrar no controle de triagem escolar.")

        cro = st.text_input("CRO", placeholder="123456 / SP", help="Ex.: 123456 / SP - use o formato CRO/UF para identificar seu registro.")
        senha = st.text_input("Senha", type="password", placeholder="••••••••")
        st.caption("A senha é pessoal e deve ser usada apenas pelo dentista responsável.")

        if st.button("Entrar", type="primary", use_container_width=True):
            if cro.strip():
                st.session_state.dentista["cro"] = cro
            st.session_state.page = "escolas"
            st.rerun()

        st.caption("Acesso restrito a dentistas autorizados. Após entrar, selecione a escola para consultar turmas e alunos.")

    st.markdown(
        '<div class="info-banner">ℹ️ Acesso restrito a dentistas autorizados. Após entrar, selecione a escola para consultar turmas e alunos.</div>',
        unsafe_allow_html=True
    )
    st.caption("TriaKids - SB · 2026")

# 3. TELA DE ESCOLAS
def page_escolas():
    render_header()

    col_t1, col_t2 = st.columns([3, 1])
    with col_t1:
        st.caption("REDE DE CUIDADO / ESCOLAS")
        st.markdown("## Escolas")
        st.caption("Acompanhe as turmas, os dentistas responsáveis e o andamento da triagem por escola.")
    with col_t2:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(f'<div style="text-align:right;"><span class="badge-verde">{len(st.session_state.escolas)} escolas · Joinville</span></div>', unsafe_allow_html=True)

    busca = st.text_input("Buscar escola", placeholder="🔍 Buscar por nome ou bairro", label_visibility="collapsed")

    escolas_filtradas = [
        e for e in st.session_state.escolas
        if busca.lower() in e["nome"].lower() or busca.lower() in e["bairro"].lower()
    ]

    with st.container(border=True):
        st.markdown(f"**Escolas cadastradas** <span style='float:right; color:#7F8C8D; font-size:13px;'>{len(escolas_filtradas)} resultados</span>", unsafe_allow_html=True)
        st.markdown("---")

        for idx, esc in enumerate(escolas_filtradas):
            c1, c2, c3, c4 = st.columns([3.5, 1.2, 2, 0.8])
            with c1:
                st.markdown(f"**{esc['nome']}**")
                st.markdown(f"<span style='font-size:12px; color:#7F8C8D;'>{esc['bairro']} · {esc['dentistas']}</span> {get_badge_html(esc['status'])}", unsafe_allow_html=True)
            with c2:
                st.markdown(f"**{esc['alunos_total']}**")
                st.caption(f"{esc['turmas_total']} turmas")
            with c3:
                prog = esc['avaliados'] / esc['alunos_total'] if esc['alunos_total'] > 0 else 0
                st.caption(f"{esc['avaliados']} de {esc['alunos_total']}")
                st.progress(prog)
            with c4:
                if st.button("›", key=f"esc_{idx}", use_container_width=True):
                    st.session_state.escola_selecionada = esc["nome"]
                    st.session_state.page = "escola_detalhe"
                    st.rerun()
            if idx < len(escolas_filtradas) - 1:
                st.markdown("<hr style='margin:8px 0; border-color:#F2F4F4;'>", unsafe_allow_html=True)

    st.markdown(
        '<div class="info-banner">⇄ Escola → Turmas → Alunos → Triagem individual. Cada dentista atua por escola, turma e aluno.</div>',
        unsafe_allow_html=True
    )

# 4. DETALHES DA ESCOLA (TURMAS E DADOS DA ESCOLA)
def page_escola_detalhe():
    esc = next((e for e in st.session_state.escolas if e["nome"] == st.session_state.escola_selecionada), st.session_state.escolas[0])
    render_header(f"/ {esc['nome']}")

    st.caption(f"Escolas / {esc['nome']}")
    col_h1, col_h2, col_h3 = st.columns([3.5, 1, 1])
    with col_h1:
        st.markdown(f"## {esc['nome']}")
        st.caption(f"{esc['endereco']} · {esc['cidade']}")
    with col_h2:
        if st.button("+ Turma", use_container_width=True):
            st.session_state.page = "cadastrar_turma"
            st.rerun()
    with col_h3:
        pct = int((esc["avaliados"] / esc["alunos_total"]) * 100) if esc["alunos_total"] > 0 else 0
        if st.button("📄 Relatório", disabled=(pct < 100), use_container_width=True):
            st.toast("Gerando relatório PDF consolidado...")

    # Card Resumo
    with st.container(border=True):
        c1, c2, c3 = st.columns([1.5, 1, 1])
        with c1:
            st.caption("EM VISITA · TRIAGEM INICIADA")
            st.markdown(get_badge_html(esc["status"]), unsafe_allow_html=True)
        with c2:
            st.metric("Turmas", f"{len(st.session_state.turmas)} turmas", "Ensino fundamental")
        with c3:
            st.metric("Alunos", f"{esc['alunos_total']} alunos")

        st.markdown("---")
        c_prog, c_rel = st.columns([1.5, 1])
        with c_prog:
            pct = int((esc["avaliados"] / esc["alunos_total"]) * 100) if esc["alunos_total"] > 0 else 0
            st.markdown(f"**{esc['avaliados']} de {esc['alunos_total']} avaliados** <span style='float:right; color:#186666; font-weight:bold;'>{pct}%</span>", unsafe_allow_html=True)
            st.progress(pct / 100)
            st.caption(f"{esc['alunos_total'] - esc['avaliados']} alunos ainda não avaliados")
        with c_rel:
            st.markdown("**Relatório em PDF** <span class='badge-cinza' style='float:right;'>Bloqueado</span>", unsafe_allow_html=True)
            st.caption("Disponível quando 100% das triagens forem concluídas.")

    # Abas: Turmas vs Dados da Escola
    tab1, tab2 = st.tabs([f"Turmas ({len(st.session_state.turmas)})", "Dados da escola"])

    with tab1:
        col_f1, col_f2 = st.columns([2, 1.2])
        with col_f1:
            st.markdown("#### Turmas da escola")
        with col_f2:
            filtro_turno = st.selectbox("Turno", ["Turno Vespertino/Matutino", "Manhã", "Tarde"], label_visibility="collapsed")

        for idx, t in enumerate(st.session_state.turmas):
            if filtro_turno != "Turno Vespertino/Matutino" and t["turno"] != filtro_turno:
                continue
            
            # Calcula progresso dinâmico da turma com base nos alunos cadastrados nela
            alunos_da_turma = [a for a in st.session_state.alunos if a["turma"] == t["nome"]]
            qtd_cadastrados = len(alunos_da_turma)
            qtd_avaliados = len([a for a in alunos_da_turma if a["status"] == "Avaliado"])
            total_base = max(qtd_cadastrados, t["alunos_previstos"])
            
            with st.container(border=True):
                ct1, ct2, ct3 = st.columns([2.5, 2, 1.2])
                with ct1:
                    st.markdown(f"**{t['nome']}**")
                    st.caption(f"{t['turno']} · {qtd_cadastrados} cadastrados ({t['alunos_previstos']} previstos) · {t['dentistas']}")
                with ct2:
                    st.caption(f"**{qtd_avaliados} de {total_base} avaliados**")
                    st.progress(qtd_avaliados / total_base if total_base > 0 else 0)
                    st.caption(f"{total_base - qtd_avaliados} não avaliados")
                with ct3:
                    btn_type = "primary" if idx == 0 else "secondary"
                    if st.button("→ Abrir turma", key=f"turma_{idx}", type=btn_type, use_container_width=True):
                        st.session_state.turma_selecionada = t["nome"]
                        st.session_state.page = "turma_detalhe"
                        st.rerun()

    with tab2:
        st.markdown("#### Dados da escola")
        with st.container(border=True):
            st.markdown("**Localização**")
            cl1, cl2, cl3, cl4 = st.columns([2.5, 1.2, 1, 1.3])
            cl1.caption("Endereço")
            cl1.write(esc["endereco"])
            cl2.caption("Cidade / UF")
            cl2.write(esc["cidade"])
            cl3.caption("CEP")
            cl3.write(esc["cep"])
            cl4.caption("Telefone")
            cl4.write(esc["telefone"])

            st.markdown("---")
            st.markdown("**Gestão e Equipe**")
            cg1, cg2, cg3 = st.columns(3)
            cg1.caption("Diretor(a)")
            cg1.write(esc["diretor"])
            cg2.caption("Coordenador(a) Pedagógico(a)")
            cg2.write(esc["coordenador"])
            cg3.caption("Turnos")
            cg3.write(esc["turnos"])

            st.markdown("---")
            st.markdown("**Observações**")
            st.caption(esc["obs"])

# 5. CADASTRAR TURMA
def page_cadastrar_turma():
    esc_nome = st.session_state.escola_selecionada
    render_header(f"/ {esc_nome}")

    st.caption(f"Escolas / {esc_nome}")
    st.markdown(f"## {esc_nome}")

    with st.container(border=True):
        st.subheader("Cadastrar turma")
        st.markdown('<span class="badge-cinza">CADASTRO · TURMA</span>', unsafe_allow_html=True)
        st.caption(f"Nova turma em {esc_nome}. Campos com * são obrigatórios.")

        nome_turma = st.text_input("Nome da turma *", placeholder="Ex.: 6º ano B")
        etapa = st.selectbox("Etapa de ensino *", ["Ensino fundamental", "Educação infantil", "Ensino médio"])
        turno = st.selectbox("Turno *", ["Selecione o turno", "Manhã", "Tarde", "Integral"])
        alunos_previstos = st.number_input("Alunos previstos *", min_value=1, max_value=60, value=24)

        if st.button("✓ Salvar turma", type="primary", use_container_width=True):
            if nome_turma and turno != "Selecione o turno":
                st.session_state.turmas.append({
                    "nome": nome_turma,
                    "escola": esc_nome,
                    "etapa": etapa,
                    "turno": turno,
                    "alunos_previstos": int(alunos_previstos),
                    "dentistas": st.session_state.dentista["nome"]
                })
                st.success("Turma cadastrada com sucesso!")
                st.session_state.page = "escola_detalhe"
                st.rerun()
            else:
                st.error("Preencha o nome da turma e selecione o turno.")

        if st.button("✕ Cancelar", type="secondary", use_container_width=True):
            st.session_state.page = "escola_detalhe"
            st.rerun()

        st.caption("ℹ️ Após o cadastro, abra a turma para incluir os alunos. A triagem vem depois.")

# 6. DETALHES DA TURMA (DADOS E LISTA DE ALUNOS DA TURMA SELECIONADA)
def page_turma_detalhe():
    esc_nome = st.session_state.escola_selecionada
    turma_nome = st.session_state.turma_selecionada
    
    # Busca os dados exatos da turma selecionada
    turma_info = next((t for t in st.session_state.turmas if t["nome"] == turma_nome), st.session_state.turmas[0])
    alunos_turma = [a for a in st.session_state.alunos if a["turma"] == turma_nome]

    render_header(f"/ {esc_nome}")

    st.caption(f"Escolas / {esc_nome} / {turma_nome}")
    col_t1, col_t2, col_t3 = st.columns([2.5, 1.2, 1.3])
    with col_t1:
        st.markdown(f"## {turma_nome}")
        st.caption(f"{esc_nome} · {turma_info['etapa']} · Turno da {turma_info['turno'].lower()}")
    with col_t2:
        if st.button("← Voltar às turmas", use_container_width=True):
            st.session_state.page = "escola_detalhe"
            st.rerun()
    with col_t3:
        # Só habilita "Continuar triagem" se houver alunos cadastrados na turma
        if st.button("Continuar triagem →", type="primary", disabled=(len(alunos_turma) == 0), use_container_width=True):
            # Pega o primeiro aluno não avaliado ou em triagem; se todos avaliados, pega o primeiro
            pendente = next((a for a in alunos_turma if a["status"] != "Avaliado"), alunos_turma[0])
            st.session_state.aluno_selecionado = pendente["codigo"]
            st.session_state.page = "triagem_individual"
            st.rerun()

    # Resumo dinâmico da turma
    total_cadastrados = len(alunos_turma)
    previstos = turma_info["alunos_previstos"]
    avaliados = len([a for a in alunos_turma if a["status"] == "Avaliado"])
    em_triagem = len([a for a in alunos_turma if a["status"] == "Em triagem"])
    nao_avaliados = len([a for a in alunos_turma if a["status"] == "Não avaliado"])
    
    pct = int((avaliados / total_cadastrados) * 100) if total_cadastrados > 0 else 0
    status_turma = "Concluída" if (total_cadastrados > 0 and avaliados == total_cadastrados) else ("Visita em andamento" if (avaliados > 0 or em_triagem > 0) else "Não iniciada")

    with st.container(border=True):
        c1, c2, c3 = st.columns([1.2, 1.2, 2])
        with c1:
            st.caption("CADASTRO")
            st.markdown(f"### {total_cadastrados} alunos")
            st.caption(f"{previstos} previstos na turma")
        with c2:
            st.caption("TRIAGEM")
            st.markdown(f"### {avaliados} avaliados")
            st.caption(f"{nao_avaliados} sem avaliação · {em_triagem} em triagem")
        with c3:
            st.markdown(f"**Progresso da turma** <span style='float:right; color:#186666; font-weight:bold;'>{pct}%</span>", unsafe_allow_html=True)
            st.progress(pct / 100)
            st.markdown(f'<span class="badge-verde">{status_turma}</span>', unsafe_allow_html=True)
        
        st.markdown("---")
        st.caption(f"👥 Dentistas atuantes: **{turma_info['dentistas']}**")

    # Filtros e Cadastro de Aluno
    cf1, cf2, cf3 = st.columns([2.5, 1.5, 1.2])
    with cf1:
        busca_aluno = st.text_input("Buscar aluno", placeholder="🔍 Buscar por nome ou código do aluno", label_visibility="collapsed")
    with cf2:
        filtro_status = st.selectbox("Status", ["Todos", "Não avaliado", "Em triagem", "Avaliado"], label_visibility="collapsed")
    with cf3:
        if st.button("+ Cadastrar aluno", use_container_width=True):
            st.session_state.page = "cadastrar_aluno"
            st.rerun()

    # Lista de Alunos da Turma
    with st.container(border=True):
        if len(alunos_turma) == 0:
            st.info(f"Nenhum aluno cadastrado ainda na turma **{turma_nome}**. Clique em **+ Cadastrar aluno** para adicionar.")
        else:
            h1, h2, h3, h4, h5 = st.columns([2.2, 1.2, 1, 1.2, 1.3])
            h1.caption("**ALUNO**")
            h2.caption("**TRIAGEM**")
            h3.caption("**CLASSIF.**")
            h4.caption("**AÇÃO**")
            h5.caption("**DENTISTA**")
            st.markdown("<hr style='margin:6px 0;'>", unsafe_allow_html=True)

            alunos_filtrados = [
                a for a in alunos_turma
                if (not busca_aluno or busca_aluno.lower() in a["nome"].lower() or busca_aluno.lower() in a["codigo"].lower())
                and (filtro_status == "Todos" or a["status"] == filtro_status)
            ]

            if not alunos_filtrados:
                st.caption("Nenhum aluno encontrado com os filtros aplicados.")

            for idx, aluno in enumerate(alunos_filtrados):
                c1, c2, c3, c4, c5 = st.columns([2.2, 1.2, 1, 1.2, 1.3])
                with c1:
                    st.markdown(f"**{aluno['nome']}**")
                    st.caption(f"{aluno['codigo']} · {aluno['idade']}")
                with c2:
                    st.markdown(get_badge_html(aluno["status"]), unsafe_allow_html=True)
                with c3:
                    cor_class = "#C0392B" if aluno["classificacao"] == "R3" else "#1C2833"
                    st.markdown(f"<strong style='color:{cor_class};'>{aluno['classificacao']}</strong>", unsafe_allow_html=True)
                with c4:
                    label_btn = "Continuar" if aluno["status"] == "Em triagem" else ("Avaliar →" if aluno["status"] == "Não avaliado" else "Revisar")
                    if st.button(label_btn, key=f"btn_al_{aluno['codigo']}", use_container_width=True):
                        st.session_state.aluno_selecionado = aluno["codigo"]
                        st.session_state.page = "triagem_individual"
                        st.rerun()
                with c5:
                    st.caption(aluno["dentista"])

                if idx < len(alunos_filtrados) - 1:
                    st.markdown("<hr style='margin:6px 0; border-color:#F2F4F4;'>", unsafe_allow_html=True)

# 7. CADASTRAR ALUNO
def page_cadastrar_aluno():
    esc_nome = st.session_state.escola_selecionada
    turma_nome = st.session_state.turma_selecionada
    turma_info = next((t for t in st.session_state.turmas if t["nome"] == turma_nome), st.session_state.turmas[0])
    
    render_header(f"/ {esc_nome}")

    st.caption(f"Escolas / {esc_nome} / {turma_nome}")
    st.markdown(f"## {turma_nome}")

    with st.container(border=True):
        st.subheader("Cadastrar aluno")
        st.markdown('<span class="badge-cinza">CADASTRO · ALUNO</span>', unsafe_allow_html=True)
        st.caption(f"O aluno será incluído no **{turma_nome}**, da {esc_nome}.")

        nome_aluno = st.text_input("Nome do aluno *", placeholder="Nome para identificação")
        codigo_aluno = st.text_input("Código na escola - opcional", placeholder="Ex.: A025")
        st.selectbox("Turma *", [f"{turma_nome} · {turma_info['turno']}"], disabled=True)

        st.info("🛡️ Somente o necessário para identificar o aluno. Não inclua CPF, endereço ou dados de saúde no cadastro.")

        if st.button("✓ Salvar cadastro", type="primary", use_container_width=True):
            if nome_aluno.strip():
                cod = codigo_aluno.strip() if codigo_aluno.strip() else f"AL{len(st.session_state.alunos)+1:03d}"
                st.session_state.alunos.append({
                    "codigo": cod,
                    "nome": nome_aluno,
                    "idade": "10 anos",
                    "mae": "Não informado",
                    "cpf": "—",
                    "turma": turma_nome,
                    "status": "Não avaliado",
                    "classificacao": "—",
                    "dentista": "—"
                })
                st.success("Aluno cadastrado com sucesso!")
                st.session_state.page = "turma_detalhe"
                st.rerun()
            else:
                st.error("Informe o nome do aluno.")

        if st.button("Cancelar", use_container_width=True):
            st.session_state.page = "turma_detalhe"
            st.rerun()

# 8. TRIAGEM INDIVIDUAL (NAVEGA APENAS ENTRE OS ALUNOS DA TURMA ATUAL)
def page_triagem_individual():
    esc_nome = st.session_state.escola_selecionada
    turma_nome = st.session_state.turma_selecionada
    turma_info = next((t for t in st.session_state.turmas if t["nome"] == turma_nome), st.session_state.turmas[0])
    
    # Filtra apenas os alunos da turma atual
    alunos_turma = [a for a in st.session_state.alunos if a["turma"] == turma_nome]
    idx_na_turma = next((i for i, a in enumerate(alunos_turma) if a["codigo"] == st.session_state.aluno_selecionado), 0)
    aluno = alunos_turma[idx_na_turma]

    # Índice global na lista st.session_state.alunos para salvar as alterações
    idx_global = next((i for i, a in enumerate(st.session_state.alunos) if a["codigo"] == aluno["codigo"]), 0)

    c_top1, c_top2 = st.columns([4, 1])
    with c_top1:
        st.markdown("#### 🦷 TriaKids - SB")
    with c_top2:
        if st.button("← Turma", use_container_width=True):
            st.session_state.page = "turma_detalhe"
            st.rerun()

    st.markdown("### Triagem individual")
    st.caption("Semestre 2026.2 · Visita iniciada automaticamente quando o profissional entra na triagem")

    # Card do Aluno
    with st.container(border=True):
        ca1, ca2 = st.columns([3, 1])
        with ca1:
            st.caption(f"🏫 **{esc_nome}** · {turma_nome} · {turma_info['turno']} · Joinville / SC")
            st.markdown(f"### {aluno['nome']}")
            st.caption(f"Nome da Mãe: {aluno['mae']}  \n{aluno['codigo']} · {aluno['cpf']}")
        with ca2:
            st.markdown(f"<div style='text-align:right;'>{get_badge_html(aluno['status'])}</div>", unsafe_allow_html=True)

    # Card do Profissional
    with st.container(border=True):
        cp1, cp2 = st.columns([3, 1])
        with cp1:
            st.caption("Profissional em atendimento")
            st.markdown(f"**{st.session_state.dentista['nome']}**")
            st.caption(f"Dentista · responsável pela triagem de {aluno['nome']}")
        with cp2:
            st.markdown('<div style="text-align:right;"><span class="badge-verde">Em visita</span></div>', unsafe_allow_html=True)

    # Classificação de Risco
    st.markdown("#### Classificação de Risco *")
    opcoes_risco = [
        "R1 — Prevenção",
        "R2 — Sinais clínicos de atenção",
        "R3 — Lesões avançadas de cárie",
        "TC — Sem necessidade de intervenção"
    ]

    index_padrao = 2
    if aluno["classificacao"] in ["R1", "R2", "R3", "TC"]:
        mapa = {"R1": 0, "R2": 1, "R3": 2, "TC": 3}
        index_padrao = mapa[aluno["classificacao"]]

    escolha = st.radio(
        "Selecione uma opção:",
        opcoes_risco,
        index=index_padrao,
        label_visibility="collapsed"
    )
    codigo_risco = escolha.split(" — ")[0]

    # Próximo aluno DA MESMA TURMA
    prox_idx_turma = (idx_na_turma + 1) % len(alunos_turma)
    prox_aluno = alunos_turma[prox_idx_turma]

    st.markdown("<br>", unsafe_allow_html=True)
    st.caption(f"Próximo aluno ({turma_nome}): **{prox_aluno['nome']} · {prox_aluno['codigo']}**")

    if st.button("→ Salvar e ir para o próximo", type="primary", use_container_width=True):
        st.session_state.alunos[idx_global]["status"] = "Avaliado"
        st.session_state.alunos[idx_global]["classificacao"] = codigo_risco
        st.session_state.alunos[idx_global]["dentista"] = st.session_state.dentista["nome"]
        st.session_state.aluno_selecionado = prox_aluno["codigo"]
        st.rerun()

    if st.button("Salvar e voltar à turma", type="secondary", use_container_width=True):
        st.session_state.alunos[idx_global]["status"] = "Avaliado"
        st.session_state.alunos[idx_global]["classificacao"] = codigo_risco
        st.session_state.alunos[idx_global]["dentista"] = st.session_state.dentista["nome"]
        st.session_state.page = "turma_detalhe"
        st.rerun()

# ==========================================
# ROTEADOR DE PÁGINAS
# ==========================================
paginas = {
    "splash": page_splash,
    "login": page_login,
    "escolas": page_escolas,
    "escola_detalhe": page_escola_detalhe,
    "cadastrar_turma": page_cadastrar_turma,
    "turma_detalhe": page_turma_detalhe,
    "cadastrar_aluno": page_cadastrar_aluno,
    "triagem_individual": page_triagem_individual,
}

paginas[st.session_state.page]()