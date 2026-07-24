import os
from openai import OpenAI
import streamlit as st

#设置页面
st.set_page_config(
    page_title="AI智能伴侣",
    page_icon="🤖",
    #布局
    layout="wide",
    #控制侧边栏状态
    initial_sidebar_state="expanded",
    menu_items={}
)

#标题
st.title("AI智能伴侣")

#初始化聊天信息
if "messages" not in st.session_state:
    st.session_state.messages = []

#将用户的昵称和角色设定添加到聊天信息中
if "nickname" not in st.session_state:
    st.session_state.nickname = "xiaoming"
if "character" not in st.session_state:
    st.session_state.character = "一位AI智能伴侣,能够陪伴用户聊天、解答问题、提供建议和娱乐。你应该以友好、耐心和有趣的方式与用户互动。"

#展示聊天信息
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])

#系统提示
system_prompt = f"你是{st.session_state.nickname},你的角色设定是:{st.session_state.character}"
#左侧侧边栏
with st.sidebar:
    #标题
    st.subheader("AI智能伴侣")
    #输入昵称
    nickname = st.text_input("昵称",value=st.session_state.nickname,placeholder="请输入你的昵称")
    if nickname:
        st.session_state.nickname = nickname
    #输入角色设定   
    character = st.text_area("角色设定", value=st.session_state.character, placeholder="请输入角色设定")
    if character:
        st.session_state.character = character

#创建与AI大模型交互的客户端
client = OpenAI(api_key=os.environ.get('DEEPSEEK_API_KEY'),base_url="https://api.deepseek.com")

#消息输入框
prompt = st.chat_input("请输入你的问题")
if prompt:
    st.chat_message("user").write(prompt)
    print("正在思考中...", prompt)
    #用户提示词
    st.session_state.messages.append({"role": "user", "content": prompt})

    #调用AI大模型接口
    response = client.chat.completions.create(
    model="deepseek-v4-pro",
        messages=[
            {"role": "system", "content": system_prompt},
            *st.session_state.messages
        ],
        stream=True,
        reasoning_effort="high",
        extra_body={"thinking": {"type": "enabled"}}
    )

    #输出结果（非流式）
    #print("AI大模型思考完成,正在输出结果...")
    #print(response.choices[0].message.content)
    
    #输出结果（流式）
    response_message = st.empty()
    full_response = ""
    for chunk in response:
        if chunk.choices[0].delta.content is not None:
            full_response += chunk.choices[0].delta.content
            response_message.chat_message("assistant").write(full_response)
    
    #将AI大模型的回答添加到聊天信息中
    st.session_state.messages.append({"role": "assistant", "content": full_response})
