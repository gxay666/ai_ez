import streamlit as st

st.title("Streamlit入门")
st.header("这是一个标题")
st.subheader("这是一个副标题")

st.write("这是一个段落。")
st.write("你可以使用`st.write()`来显示文本、数据框、图表等。")
st.write("例如，你可以显示一个图片：")
st.image("./resource/宋课表.jpg")
#logo
st.logo("https://streamlit.io/images/brand/streamlit-mark-color.png", width=100)
#按键
st.button("点击我", on_click=lambda: st.write("按钮被点击了！"))
#视频
st.video("https://www.youtube.com/watch?v=JwSS70SZdyM")
#音频
st.audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3")
#列表
st.table({
    "姓名": ["张三", "李四", "王五"],
    "年龄": [25, 30, 35]
})

