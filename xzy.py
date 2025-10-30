import streamlit as st
import os
from openai import OpenAI
st.balloons()
st.title(':streamlit:聊天机器人:streamlit:')
st.header('不欢迎不欢迎，热烈不欢迎',divider='rainbow')
yf=st.sidebar.text_input('你的账号',type='password')
yr=st.sidebar.text_input('你的密码',type='password')
result=st.sidebar.button('提交',type='primary')
if result:
    st.sidebar.write('已提交')
else:
    st.sidebar.write('重新输入')
st.sidebar.link_button('导航','https://www.baidu.com/')
gy=st.sidebar.radio('帮助',['有用','有点用','没用'],captions=['继续用','嗯','哦'])
st.sidebar.write('你选择了',gy)
if 'messages' not in st.session_state:
    st.session_state.messages=[]
for message in st.session_state.messages:
    with st.chat_message(message['role']):
        st.write(message['content'])
wenti=st.chat_input('输入文本')
if wenti:
    with st.chat_message('user'):
        st.write(wenti)
    st.session_state.messages.append({'role':'user','content':wenti })
    client=OpenAI(
        api_key='sk-caa08ff7e9c64786b45e9b98ec281ee1',
        base_url='https://api.deepseek.com')
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": "You are a helpful assistant"},
            {"role": "user", "content": wenti},
        ],
        stream=False
    )
    st.markdown(response.choices[0].message.content)
    st.session_state.messages.append({'role':'assistant','content':response.choices[0].message.content})



































