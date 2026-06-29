import streamlit as st

# Configuração da página
st.set_page_config(page_title="GLP-1 FitGuide Pro", page_icon="🏋️‍♂️", layout="wide")

# Estilo CSS Clínico, Moderno e Motivacional
st.markdown("""
<style>
    .main { background-color: #fafafa; }
    .stButton>button { width: 100%; background-color: #1e3a8a; color: white; border-radius: 8px; }
    .highlight-box { padding: 20px; background-color: #f0fdf4; border-radius: 10px; border-left: 5px solid #16a34a; margin-bottom: 20px; }
    .evidence-box { padding: 15px; background-color: #f8fafc; border-radius: 8px; border: 1px solid #cbd5e1; font-size: 0.9em; margin-bottom: 20px; }
    .day-card { padding: 20px; background-color: white; border-radius: 8px; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1); margin-bottom: 15px; border-top: 4px solid #3b82f6; }
    .motivation-banner { padding: 20px; background-color: #e0f2fe; border-radius: 10px; border-left: 5px solid #0284c7; margin-bottom: 25px; text-align: center; }
</style>
""", unsafe_allow_html=True)

st.title("🏋️‍♂️ GLP-1 FitGuide Pro")
st.subheader("Prescrição de Exercício & Monitorização de Saúde para Utilizadores de Mounjaro")

# 1. SIDEBAR - Perfil do Utilizador (Sem dados sensíveis)
st.sidebar.header("👤 Perfil")
nome_user = st.sidebar.text_input("Como gostaria de ser chamado(a)?", value="Campeão")
genero = st.sidebar.selectbox("Género Biológico", ["Feminino", "Masculino"])
idade = st.sidebar.number_input("Idade", min_value=18, max_value=90, value=45)
altura = st.sidebar.number_input("Altura (cm)", min_value=100, max_value=250, value=170)

st.sidebar.markdown("---")
st.sidebar.subheader("📅 Disponibilidade")
dias_treino = st.sidebar.slider("Quantos dias pretende treinar por semana?", min_value=2, max_value=5, value=3)

st.sidebar.markdown("---")
st.sidebar.subheader("Métricas de Peso")
peso_inicial = st.sidebar.number_input("Peso Inicial (kg)", min_value=40.0, value=100.0, step=0.1)
peso_atual = st.sidebar.number_input("Peso Atual (kg)", min_value=30.0, value=85.0, step=0.1)
peso_objetivo = st.sidebar.number_input("Objetivo (kg)", min_value=30.0, value=70.0, step=0.1)

st.sidebar.markdown("---")
st.sidebar.subheader("Histórico GLP-1")
tempo_toma = st.sidebar.number_input("Semanas de tratamento", min_value=1, value=16)
fase = st.sidebar.radio("Fase Clínica", ["Perda Ativa de Peso", "Manutenção de Peso"])

# --- Cálculos de Saúde e Motivação ---
altura_m = altura / 100.0
imc_inicial = peso_inicial / (altura_m ** 2)
imc_atual = peso_atual / (altura_m ** 2)

peso_perdido = peso_inicial - peso_atual
percentagem_perdida = (peso_perdido / peso_inicial) * 100
falta_perder = max(0.0, peso_atual - peso_objetivo)

# Mensagem Motivacional Personalizada
if peso_perdido > 0:
    st.markdown(f"""
    <div class='motivation-banner'>
        <h3 style='color: #0369a1; margin: 0;'>🎉 Incrível, {nome_user}! Já eliminou <strong>{peso_perdido:.1f} kg</strong> da sua jornada!</h3>
        <p style='color: #0c4a6e; margin: 5px 0 0 0;'>A sua saúde agradece cada passo. O plano de {dias_treino} dias de treino vai blindar o seu metabolismo!</p>
    </div>
    """, unsafe_allow_html=True)
else:
    st.markdown(f"""
    <div class='motivation-banner'>
        <h3 style='color: #0369a1; margin: 0;'>💪 Bem-vindo(a), {nome_user}! Vamos começar esta jornada?</h3>
        <p style='color: #0c4a6e; margin: 5px 0 0 0;'>Este plano foi desenhado para proteger os seus músculos enquanto a medicação atua.</p>
    </div>
    """, unsafe_allow_html=True)

# Painel de Métricas Principais
col1, col2, col3, col4 = st.columns(4)
col1.metric("Peso Já Eliminado", f"{peso_perdido:.1f} kg", f"-{percentagem_perdida:.1f}%")
col2.metric("Próximo Alvo", f"{peso_atual:.1f} kg", f"Falta: {falta_perder:.1f} kg")
col3.metric("Tempo de Caminho", f"{tempo_toma} Semanas")
col4.metric("Fase do Programa", "Preservação Muscular" if fase == "Perda Ativa de Peso" else "Otimização Metabólica")

st.markdown("---")

# 2. BLOCO DE EVOLUÇÃO DO IMC
st.header("📉 A Sua Evolução de Saúde (IMC)")
imc_col1, imc_col2, imc_col3 = st.columns(3)

def obter_classe_imc(imc):
    if imc < 18.5: return "Baixo Peso", "#7dd3fc"
    elif imc < 25: return "Peso Saudável", "#4ade80"
    elif imc < 30: return "Excesso de Peso", "#fde047"
    else: return "Obesidade", "#f87171"

classe_ini, cor_ini = obter_classe_imc(imc_inicial)
classe_atu, cor_atu = obter_classe_imc(imc_atual)

with imc_col1:
    st.markdown(f"""
    <div style='background-color: #f1f5f9; padding: 15px; border-radius: 8px; text-align: center;'>
        <span style='color: #64748b; font-size: 0.9em;'>IMC Antes do Mounjaro</span>
        <h2 style='margin: 5px 0;'>{imc_inicial:.1f}</h2>
        <span style='background-color: {cor_ini}; padding: 3px 8px; border-radius: 5px; font-size: 0.85em; color: #1e293b; font-weight: bold;'>{classe_ini}</span>
    </div>
    """, unsafe_allow_html=True)

with imc_col2:
    dif_imc = imc_inicial - imc_atual
    st.markdown(f"""
    <div style='padding: 15px; text-align: center; display: flex; flex-direction: column; justify-content: center; height: 100%;'>
        <h3 style='color: #16a34a; margin: 0;'>⬇️ Redução de IMC</h3>
        <h2 style='color: #16a34a; margin: 0;'>-{dif_imc:.1f} pts</h2>
    </div>
    """, unsafe_allow_html=True)

with imc_col3:
    st.markdown(f"""
    <div style='background-color: #f0fdf4; padding: 15px; border-radius: 8px; text-align: center; border: 1px solid #bbf7d0;'>
        <span style='color: #16a34a; font-size: 0.9em; font-weight: bold;'>O Seu IMC Atual</span>
        <h2 style='margin: 5px 0; color: #15803d;'>{imc_atual:.1f}</h2>
        <span style='background-color: {cor_atu}; padding: 3px 8px; border-radius: 5px; font-size: 0.85em; color: #1e293b; font-weight: bold;'>{classe_atu}</span>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# 3. FUNDAMENTAÇÃO CIENTÍFICA
st.header("🔬 Base Científica da Prescrição")
st.markdown("""
<div class='evidence-box'>
    <strong>Diretrizes Clínicas Aplicadas:</strong><br>
    • O estímulo de força é distribuído de forma a garantir que cada grupo muscular é estimulado pelo menos <strong>2 vezes por semana</strong> (frequência ideal na literatura para reter massa magra em défice calórico), adaptando-se ao número de dias que escolheu treinar.<br>
    • Dias sem treino estruturado atuam como recuperação metabólica e foco em hidratação (visto que o GLP-1 inibe o reflexo da sede).
</div>
""", unsafe_allow_html=True)

# 4. ALGORITMO DE PERSONALIZAÇÃO POR DISPONIBILIDADE (DIAS DE TREINO)
ajuste_impacto = "Baixo impacto articular (máquinas/elásticos)" if idade > 55 else "Impacto livre controlado (halteres/peso corporal)"

# Lógica de distribuição com base nos dias escolhidos (2, 3, 4 ou 5)
plano_semanal = {}

if fase == "Perda Ativa de Peso":
    st.success(f"🎯 **Diretriz de Pesquisa:** Plano focado em estímulo mecânico eficiente para reter massa muscular durante a perda de peso ativa.")
    
    if dias_treino == 2:
        plano_semanal = {
            "Segunda-feira": "🏋️‍♂️ **Treino de Força Full Body (A) - Corpo Inteiro**\n* Estímulo muscular global concentrado.\n* **Exercícios:** Agachamento taça 3x10 | Remo com halteres 3x12 | Press de peito sentado 3x10 | Prancha 3x30s.\n* *Abordagem:* Estímulo seguro.",
            "Terça-feira": "🚶 **Cardio Ligeiro Zona 2**\n* 30-40 minutos de caminhada rápida. Foco em manter o gasto diário ativo.",
            "Quarta-feira": "🔋 **Descanso Ativo & Hidratação**\n* Sem treino. Lembre-se de fracionar as refeições com boa quantidade de proteína.",
            "Quinta-feira": "🏋️‍♂️ **Treino de Força Full Body (B) - Corpo Inteiro**\n* Variação de estímulos mecânicos.\n* **Exercícios:** Prensa de pernas 3x12 | Puxada vertical elástico/máquina 3x12 | Flexões 3x10 | Pontes de glúteo 3x15.",
            "Sexta-feira": "🔋 **Recuperação**\n* Foco em repouso e bem-estar.",
            "Sábado": "🌳 **Caminhada ao Ar Livre**\n* 45 minutos em ritmo confortável para controlo de stress.",
            "Domingo": "🛌 **Repouso Absoluto**"
        }
    elif dias_treino == 3:
        plano_semanal = {
            "Segunda-feira": "🍗 **Força: Membros Inferiores (Foco Pernas e Glúteos)**\n* **Exercícios:** Agachamento taça 3x10 | Leg Press 3x12 | Pontes de glúteos 3x15.\n* *Segurança:* " + ajuste_impacto,
            "Terça-feira": "🚶 **Cardio Ligeiro Zona 2**\n* Caminhada rápida ou bicicleta: 35 minutos.",
            "Quarta-feira": "💪 **Força: Membros Superiores & Core**\n* **Exercícios:** Remo com halteres 3x10 | Press de peito sentado 3x12 | Prancha isométrica 3x35s.",
            "Quinta-feira": "🔋 **Descanso Clínico & Hidratação**\n* Dia para focar na ingestão de água.",
            "Sexta-feira": "🏋️‍♂️ **Full Body: Estímulo Geral de Resistência**\n* Circuito leve unindo pernas e tronco (3 voltas de 4 exercícios). Cargas moderadas.",
            "Sábado": "🌳 **Lazer Ativo**\n* 45 minutos de atividade leve de escolha livre.",
            "Domingo": "🛌 **Repouso Absoluto**"
        }
    elif dias_treino == 4:
        plano_semanal = {
            "Segunda-feira": "🍗 **Força: Membros Inferiores (Foco Quadríceps e Glúteos)**\n* Exercícios: Agachamento taça 3x10 | Lunge dinâmico 3x10 | Extensões de pernas 3x12.",
            "Terça-feira": "💪 **Força: Membros Superiores (Foco Costas e Bíceps)**\n* Exercícios: Remo com halteres 3x12 | Puxada na polia 3x10 | Prancha Abdominal 3x40s.",
            "Quarta-feira": "🚶 **Cardio Dinâmico Zona 2**\n* 40 minutos de passadeira ou bicicleta estática.",
            "Quinta-feira": "🍗 **Força: Membros Inferiores (Foco Cadeia Posterior)**\n* Exercícios: Peso morto com halteres 3x10 | Flexão de pernas deitado 3x12 | Elevação pélvica 3x15.",
            "Sexta-feira": "💪 **Força: Membros Superiores (Foco Peito, Ombros e Tríceps)**\n* Exercícios: Press de peito sentado 3x12 | Press de ombros 3x10 | Flexões de braços 3x8.",
            "Sábado": "🔋 **Descanso Ativo**\n* Caminhada livre e relaxante.",
            "Domingo": "🛌 **Repouso Absoluto**"
        }
    else: # 5 dias
        plano_semanal = {
            "Segunda-feira": "🍗 **Força: Pernas e Glúteos (Volume Moderado)**\n* Agachamento taça 3x10 | Prensa de pernas 3x12 | Pontes de glúteos 3x15.",
            "Terça-feira": "💪 **Força: Costas e Core**\n* Remo com halteres 3x10 | Puxada na polia 3x12 | Prancha isométrica 3x45s.",
            "Quarta-feira": "🏃 **Cardio focado na Saúde Cardiovascular**\n* 30-40 minutos de atividade cardiovascular moderada.",
            "Quinta-feira": "🍗 **Força: Ênfase em Cadeia Posterior de Pernas**\n* Peso morto com halteres 3x10 | Flexão de pernas 3x12 | Subidas para banco 3x10.",
            "Sexta-feira": "💪 **Força: Peito e Ombros**\n* Press de peito sentado 3x12 | Press de ombros 3x10 | Elevações laterais 3x12.",
            "Sábado": "🏋️‍♂️ **Full Body Metabólico Integrado**\n* Circuito dinâmico focado em resistência muscular geral (3 voltas).",
            "Domingo": "🛌 **Repouso Absoluto**"
        }

else: # Fase de Manutenção
    st.info("🔄 **Diretriz de Pesquisa:** Fase de Manutenção. Foco em aumentar o gasto energético e otimizar a massa muscular ganha ou preservada.")
    
    if dias_treino == 2:
        plano_semanal = {
            "Segunda-feira": "🏋️‍♂️ 🔥 **Full Body Power (A) - Intensidade Elevada**\n* Exercícios: Agachamento com halteres 4x8 | Remo com halteres 4x10 | Press de peito 3x10 | Abdominais 3x15.",
            "Terça-feira": "🏃 **Cardio HIIT**\n* 20 minutos total: alternar 1 minuto rápido com 1 minuto lento.",
            "Quarta-feira": "🚶 **Recuperação Ativa**\n* Foco em passos diários no dia a dia.",
            "Quinta-feira": "🏋️‍♂️ 🔥 **Full Body Power (B) - Carga Progressiva**\n* Exercícios: Leg Press pesada 4x10 | Puxada vertical 4x10 | Flexões completas 3xMax | Peso morto com halteres 3x10.",
            "Sexta-feira": "🏃 **Cardio Contínuo**\n* 40 minutos de corrida leve ou natação.",
            "Sábado": "🔋 **Descanso Ativo**\n* Dia para atividades ao ar livre em família.",
            "Domingo": "🛌 **Repouso Absoluto**"
        }
    elif dias_treino == 3:
        plano_semanal = {
            "Segunda-feira": "🍗 🔥 **Hipertrofia: Pernas e Glúteos (Carga Alta)**\n* Exercícios: Agachamento com barra/halteres 4x8 | Lunge dinâmico 3x10 por perna | Leg Curl 3x12.",
            "Terça-feira": "🏃 **Cardio Intervalado (Metabolic Conditioning)**\n* 25 minutos de treino intervalado na bicicleta ou passadeira.",
            "Quarta-feira": "💪 🔥 **Hipertrofia: Membros Superiores (Volume Aumentado)**\n* Exercícios: Press de ombros 3x10 | Puxada vertical 4x10 | Abdominais variados 4x15.",
            "Quinta-feira": "🚶 **Gasto Diário Ativo (NEAT)**\n* Meta do dia: 10.000 passos livres.",
            "Sexta-feira": "🏋️‍♂️💥 **Treino Funcional de Força Total**\n* Movimentos complexos: Peso morto 4x8 | Flexões com rotação 3x10 | Swing com Kettlebell 3x20.",
            "Sábado": "🚴 **Cardio de Endurance**\n* 60 minutos de ciclismo ou caminhada acelerada.",
            "Domingo": "🛌 **Repouso Absoluto**"
        }
    elif dias_treino == 4:
        plano_semanal = {
            "Segunda-feira": "🍗 🔥 **Hipertrofia: Quadríceps e Glúteos**\n* Agachamento com halteres 4x8 | Prensa 4x10 | Lunge 3x10.",
            "Terça-feira": "💪 🔥 **Hipertrofia: Costas e Bíceps**\n* Remo pesado 4x8 | Puxada na polia 4x10 | Curl de bíceps 3x12.",
            "Quarta-feira": "🏃 **HIIT Cardio Intenso**\n* 20 minutos de sprints intervalados em bicicleta.",
            "Quinta-feira": "🍗 🔥 **Hipertrofia: Posteriores e Panturrilhas**\n* Peso morto romeno 4x8 | Leg Curl deitado 4x12 | Elevação de gémeos 4x15.",
            "Sexta-feira": "💪 🔥 **Hipertrofia: Peito, Ombros e Tríceps**\n* Press de peito com halteres 4x10 | Press militar de ombros 3x10 | Extensão de tríceps 3x12.",
            "Sábado": "🚶 **Recuperação Ativa**\n* Caminhada em ritmo agradável.",
            "Domingo": "🛌 **Repouso Absoluto**"
        }
    else: # 5 dias
        plano_semanal = {
            "Segunda-feira": "🍗 **Pernas Completo (Foco Força Axial)**\n* Agachamento com barra ou halteres 4x8 | Leg Press 4x10.",
            "Terça-feira": "💪 **Costas, Tronco Superior e Core**\n* Remo com barra/halteres 4x10 | Puxada alta 4x10 | Prancha 3x50s.",
            "Quarta-feira": "🏃 **Cardio Metabólico HIIT**\n* 25 minutos de estímulos intervalados.",
            "Quinta-feira": "🍗 **Glúteos e Posteriores de Coxa**\n* Elevação pélvica com carga 4x12 | Peso morto romeno 3x10.",
            "Sexta-feira": "💪 **Peito, Ombros e Braços**\n* Press com halteres 4x10 | Elevações laterais 3x12 | Flexões 3xMax.",
            "Sábado": "🚴 **Cardio de Resistência Aeróbica**\n* 50 minutos de ciclismo ou corrida contínua.",
            "Domingo": "🛌 **Repouso Absoluto**"
        }

# 5. EXIBIÇÃO DO PLANEAMENTO SEMANAL
st.header("🗓️ O Teu Planeamento Semanal Personalizado")
for dia, treino in plano_semanal.items():
    st.markdown(f"""
    <div class='day-card'>
        <h4 style='color: #1e3a8a; margin-top: 0;'>{dia}</h4>
        {treino.replace('*', '<br>•').replace('\n', '')}
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# 6. ALERTAS AUTOMATIZADOS DE SEGURANÇA
st.sidebar.subheader("🚨 Alertas de Monitorização")
if peso_perdido > 0 and tempo_toma > 0:
    taxa_semanal = peso_perdido / tempo_toma
    if taxa_semanal > 1.0 and fase == "Perda Ativa de Peso":
        st.sidebar.error(f"⚠️ **Alerta Clínico para {nome_user}:** Perda de {taxa_semanal:.1f}kg/semana detetada. Evite flacidez extrema protegendo os seus músculos. Ganta a execução dos treinos de força recomendados!")
    else:
        st.sidebar.success(f"✅ Ritmo de perda saudável ({taxa_semanal:.1f}kg/semana). Excelente consistência, {nome_user}!")
