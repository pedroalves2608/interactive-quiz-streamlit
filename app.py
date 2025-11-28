import streamlit as st
st.title(' Quiz Interativo de Conhecimentos Gerais')
st.write(' Teste seus conhecimentos')
# Lista de perguntas
perguntas = [
    {
        "pergunta": "Qual é a capital da França?",
        "opcoes": ["Londres", "Berlim", "Paris", "Roma"],
        "resposta": "Paris"
    },
    {
        "pergunta": "Quem escreveu 'Hamlet'?",
        "opcoes": ["Charles Dickens", "William Shakespeare", "Mark Twain", "Leo Tolstoy"],
        "resposta": "William Shakespeare"
    },
    {
        "pergunta": "Qual é o elemento químico representado pelo símbolo 'O'?",
        "opcoes": ["Ouro", "Oxigênio", "Prata", "Ferro"],
        "resposta": "Oxigênio"
    },
    # Adicione mais perguntas conforme desejar
]



#Iniciar session_state para armazenar a resposta 
if 'resposta_usuario' not in st.session_state:
    st.session_state['resposta_usuario'] = "" 

#Exibir primeira pergunta 

st.write('###Pergunta 1')
st.write(perguntas[0]['pergunta'])

for i in range(4):
    st.write(f'{i+1}. {perguntas[0]["opcoes"][i]}')

st.write(perguntas[0]['resposta'])

#st.write (pergunta[0]['resposta'])

#capturar a resposta na caixa de texto 
st.session_state['resposta_usuario'] = st.text_input("Digite a resposta:")

st.write(st.session_state)

#Verificar resposta ao pressionar enter 
if st.session_state['resposta_usuario']:
    if st.session_state['resposta_usuario'].strip().lower() == perguntas[0]['resposta'].lower():
        st.write("Resposta Correta!")
    else:
        st.write("Resposta Incorreta")
        
