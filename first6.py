import streamlit as st
import random

st.set_page_config(page_title='网站视频',page_icon='📺')

st.title('我的动画片📺')
st.header('奶龙世界🐣')
video_url=[{
    'url':'video/nailong1.mp4',
    'title':'奶龙1',
    'episode':'1'
    },{
    'url':'video/nailong2.mp4',
    'title':'奶龙2',
    'episode':'2'
    },{
     'url':'video/nailong3.mp4',
    'title':'奶龙3',
     'episode':'3'
}]

if'ind' not in st.session_state:
    st.session_state['ind']=0


st.title(video_url[st.session_state['ind']]['title']+'-第'+video_url[st.session_state['ind']]['episode']+'集')
st.video(video_url[st.session_state['ind']]['url'])

c1,c2,c3,c4=st.columns(4)

def play(arg):
    st.session_state['ind']=int(arg)-1

def random_video():
    # 用for循环筛选，实现随机播放
    current_ind = st.session_state["ind"]
    available_inds = [i for i in range(len(video_url)) if i != current_ind]
    st.session_state["ind"] = random.choice(available_inds)

with c1:
    st.button('第1集',use_container_width=True,on_click=play,args=([1]))

with c2:
    st.button('第2集',use_container_width=True,on_click=play,args=([2]))
with c3:
    st.button('第3集',use_container_width=True,on_click=play,args=([3]))
with c4:
    st.button("🔀随机播放", on_click= random_video)
