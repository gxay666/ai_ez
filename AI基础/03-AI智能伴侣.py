import os
from openai import OpenAI
import streamlit as st
import json
from datetime import datetime


#保存会话信息的函数
def save_session():
   if st.session_state.session_id:
               #保存数据
               session_data = {
                   "nickname": st.session_state.nickname,
                   "character": st.session_state.character,
                   "current_session_id": st.session_state.session_id,
                   "messages": st.session_state.messages
               }
   
               #创建保存聊天记录的文件夹
               if not os.path.exists("chat_records"):
                   os.makedirs("chat_records")
   
               with open(f"chat_records/{st.session_state.session_id}.json", "w", encoding="utf-8") as f:
                   json.dump(session_data, f, ensure_ascii=False, indent=4)

#显示历史会话记录
def load_history_sessions():
    session_list = []
    if os.path.exists("chat_records"):
        for filename in os.listdir("chat_records"):
            if filename.endswith(".json"):
                session_list.append(filename[:-5])  # 去掉.json后缀
        session_list.sort(reverse=True)  # 倒序排列，最新的会话在前面
    st.text("历史会话记录:")
    for session in session_list:
        col1, col2 = st.columns([4, 1])
        with col1:
            if st.button(session, icon="💬"):
                #加载历史会话记录
                with open(f"chat_records/{session}.json", "r", encoding="utf-8") as f:
                    session_data = json.load(f)
                    st.session_state.nickname = session_data["nickname"]
                    st.session_state.character = session_data["character"]
                    st.session_state.session_id = session_data["current_session_id"]
                    st.session_state.messages = session_data["messages"]
                #刷新页面以显示加载的会话
                st.rerun()
        with col2:
            if st.button("",icon="🗑️",key=f"delete_{session}"):
                os.remove(f"chat_records/{session}.json")
                st.rerun()

#生成会话标识
def generate_session_id():
    return datetime.now().strftime("%Y-%m-%d-%H-%M-%S")

#显示交互信息
def display_interaction_info():
    #展示历史聊天信息（先渲染旧消息）
    for message in st.session_state.messages:
        st.chat_message(message["role"]).write(message["content"])
#初始化页面
def page_init():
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

    #设置页面标题
    st.title("AI智能伴侣")
    #初始化聊天信息
    if "messages" not in st.session_state:
        st.session_state.messages = []
    #将用户的昵称和角色设定添加到聊天信息中
    if "nickname" not in st.session_state:
        st.session_state.nickname = "xiaoming"
    if "character" not in st.session_state:
        st.session_state.character = "一位AI智能伴侣,能够陪伴用户聊天、解答问题、提供建议和娱乐。你应该以友好、耐心和有趣的方式与用户互动。"
    #会话标识
    if "session_id" not in st.session_state:
        st.session_state.session_id = generate_session_id()
    #显示当前会话标识
    st.text("会话名称: " + st.session_state.session_id)

#侧边栏设置
def sidebar_settings():
     #左侧侧边栏
    with st.sidebar:
        #标题
        st.subheader("AI控制面板")
        #新建会话
        if st.button("新建会话", width = 300, icon="🆕"):
            #保存聊天记录到本地文件
            save_session()
            #非空则不创建新会话
            if st.session_state.messages:
                #创建新的会话
                st.session_state.messages = []
                st.session_state.session_id = generate_session_id()
        #显示历史会话
        load_history_sessions()

        #分割线
        st.divider()

        st.subheader("伴侣信息")
        #输入昵称
        nickname = st.text_input("昵称",value=st.session_state.nickname,placeholder="请输入你的昵称")
        if nickname:
            st.session_state.nickname = nickname
        #输入角色设定   
        character = st.text_area("角色设定", value=st.session_state.character, placeholder="请输入角色设定")
        if character:
            st.session_state.character = character

#LLM output
def LLM_output():
    #消息输入框
    prompt = st.chat_input("请输入你的问题")
    if prompt:
        st.chat_message("user").write(prompt)
        print("正在思考中...", prompt)
        #用户提示词
        st.session_state.messages.append({"role": "user", "content": prompt})

        #动态构建系统提示词（每次调用时读取最新的昵称和角色设定）
        system_prompt = f"你是{st.session_state.nickname}的AI智能伴侣,你的角色设定是:{st.session_state.character}"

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
#调用页面初始化函数
page_init()
#调用侧边栏设置函数
sidebar_settings()
#创建与AI大模型交互的客户端
client = OpenAI(api_key=os.environ.get('DEEPSEEK_API_KEY'),base_url="https://api.deepseek.com")

display_interaction_info()

#处理新消息输入（LLM_output 内部实时流式显示新消息）
LLM_output()

