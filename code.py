import streamlit as st
st.title("Mon mini chatbot IA")
st.write("Pose-mpoi une question simple, par exemple:Bonjour, comment tu vas, comment tu t'appelle, quel temps fait-il?")
responses={
    "bonjour":"Salut!",
    "salut": "Salut! Comment ça va?",
    "comment ca va":"Je vais bien merci et toi?",
    "comment tu t'appelles":"Je m'appelle Sorelle",
    "quel temps fait-il": "Je ne sais pas regarde la méteo",
    "au revoir":"A bientôt!"
}
user_input= st.text_input("Tape ta question ici:")
if user_input:
    response= responses.get(
        user_input.lower(), 
        "Desolée je n'ai pas compris"
    )
    st.write("Bot:", response)