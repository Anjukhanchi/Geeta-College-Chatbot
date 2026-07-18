import streamlit as st
st.set_page_config(page_title="Geeta college information chatbot")
st.title("Geeta College Information Chatbot")
st.write("Ask me anything about geeta college!")
user_input=st.text_input("Enter your question: ")
def chatbot_response(question):
    question=question.lower()
    if "course" in question or "courses"in question:
        return'''
        We offer the following courses:

            - Btech
            - Bca
            - Mca
            - Ba
            - Ma'''
    elif "fee" in question or "fees" in question:
        return''' 
        Approximate fees:
           B.Tech: 45,000 per year 
            BCA: 35,000 per year
            MCA: 50,000 per year
            BA: 30,000 per year
            MA: 40,000 per year'''
    elif "timing" in question or "college timing" in question:
        return "Geeta college timing is from 9:00 am to 2.30 pm."
    elif "admission" in question:
        return "Admission are open from may to august every year."
    elif "library" in question:
        return "Library timing is from 9:00 to 4:00 pm."
    elif "hostel" in question:
        return "Separate hostel facilities are available for boys and girls"
    elif "contact" in question:
        return "You can contact geeta college at 9416567350."
    elif "placement" in question:
        return "Our placement cell provides internship and placement opportunities."
    elif "hello" in question or "hey" in question:
        return "Hello welcome to geeta college and how can i help you today?"
    else:
        return "Sorry i dont have information about that."
if st.button("ask"):
    if user_input:
        response=chatbot_response(user_input)
        st.success(response)


