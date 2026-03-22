import streamlit as st

st.title('Sample Calculator')
st.header('Calculate Simple Interest')

st.write('You can calculate interest in loan amount')

name=st.text_input('Enter your name: ')

col_1, col_2, col_3, col_4=st.columns(4)

principle=col_1.number_input('enter your principle amount', step=50, min_value=1000)
print(principle)

rate=col_2.number_input('enter your interest rate', step=0.1)
print(rate)

time=col_3.number_input('enter the time in years (y)', step=1)
print(time)

agreed=st.checkbox('I agree to terms and conditions')

if agreed:
    button=st.button('calculate interest')
    if button:
        interest_amount=(principle*rate*time)/100
        st.write(f'''G'day {name}, your interest amount is {interest_amount:.2f} as the total''')
        user_dob=st.date_input('Choose your DOB:', min_value='1990-01-29')
        st.write(user_dob)

        feed_back=st.feedback('stars')
        print(feed_back)

# feedback=st.text_input('Please give us feedbacks if you have any: ')
# print(feedback)



