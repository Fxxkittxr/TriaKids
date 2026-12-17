# 🦷 TriaKids - SB | Triagem Odontológica Escolar

O **TriaKids - SB** é um protótipo de aplicação web desenvolvido em **Python** com **Streamlit** para apoiar o fluxo de triagem odontológica em escolas. A interface foi pensada para facilitar o acompanhamento do progresso de visitas, gerenciamento de turmas e alunos, além do registro rápido da classificação de risco individual pelo dentista responsável.

---

## Fluxo do Sistema

O aplicativo segue uma hierarquia clara e intuitiva para o trabalho em campo:

```text
Login (CRO) → Escolas → Turmas → Alunos → Triagem Individual
```

---

## Funcionalidades

- **Tela Inicial (Splash):** Apresentação do aplicativo com acesso direto à área de login.
- **Acesso Profissional:** Tela de login simulada utilizando registro profissional (**CRO/UF**) e senha.
- **Painel de Escolas:** Listagem das unidades escolares com busca por nome ou bairro, status da visita, dentistas responsáveis e barra de progresso geral.
- **Gestão de Turmas:**
  - Visualização das turmas da escola selecionada com filtro por turno.
  - Aba dedicada com dados de localização, gestão e observações da escola.
  - Cadastro de novas turmas.
- **Gestão de Alunos:**
  - Listagem de alunos por turma com busca por nome/código e filtro por status (*Não avaliado*, *Em triagem*, *Avaliado*).
  - Cadastro simplificado de novos alunos.
- **Triagem Individual:**
  - Registro da classificação de risco odontológico:
    - **R1** — Prevenção
    - **R2** — Sinais clínicos de atenção
    - **R3** — Lesões avançadas de cárie
    - **TC** — Sem necessidade de intervenção
  - Navegação rápida entre os alunos da mesma turma com o botão *"Salvar e ir para o próximo"*.

---

## Tecnologias Utilizadas

- [Python 3](https://www.python.org/)
- [Streamlit](https://streamlit.io/)
- HTML/CSS customizado (injetado via `st.markdown` para estilização de badges, botões e layout)

---

## Como Executar Localmente

### 1. Clone o repositório
```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
cd seu-repositorio
```

### 2. Instale as dependências
```bash
pip install streamlit
```

### 3. Execute a aplicação
```bash
streamlit run app.py
```

A aplicação será aberta automaticamente no seu navegador (geralmente em `http://localhost:8501`).

---

## Observações Importantes

- **Dados em memória:** Este é um protótipo funcional. Os dados de escolas, turmas, alunos e o estado da sessão são fictícios e armazenados temporariamente via `st.session_state`. Ao recarregar a página, as alterações voltam ao estado inicial.
- **Sem autenticação real:** O login aceita qualquer CRO e senha para fins de demonstração.
- **Privacidade:** O cadastro de alunos foi desenhado para coletar apenas o necessário para identificação na triagem escolar.

---

## Licença

Este projeto é de uso livre para fins educacionais, de estudo e prototipação.
