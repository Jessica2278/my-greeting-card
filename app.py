import streamlit as st

st.set_page_config(
	page_title="毕业快乐",
	layout="centered")#设置网页的基本信息

if "page"not in st.session_state:
    st.session_state.page="welcome"

#——————————欢迎页面——————————
if st.session_state.page=="welcome":
    st.title("欢迎来到手搓的小贺卡")
    st.markdown("你好我的朋友\n准备好接受一份特别的礼物了吗?\n接下来，请你跟着提示一步步来哦")
if st.button("开启我的贺卡！！！！",type="primary"):
    st.session_state.page="input"
    st.rerun()
#——————————输入名字页面——————————
elif st.session_state.page=="input":
    st.title("请输入你的名字")
    st.markdown("我将为你写一段专属的祝福")
    name=st.text_input("请输入你的名字")
    if st.button("生成我的专属贺卡",type="primary"):
        if name.strip()!="":
            st.session_state.name=name
            st.session_state.page="card"
            st.rerun()
        else:
            st.session_state.warning="请输入你的名字呀"
#——————————贺卡展示页——————————
elif st.session_state.page=="card":
    st.title(f"给{st.session_state.name}的专属贺卡")
    st.markdown(
        f"""<div style="text-align:center;font-size:22px:color:#ff69b4;padding:20px;background-color:#fff0f5;border-radius:20px:margin:20px0:">
        亲爱的<strong>{st.session_state.name}<\strong><br><br>
                有你在我身边我真的很开心<br>
                人生的道路很长<br>
                有三两好友是很难得的事情<br>
                幸好遇见了你
                </div>""", unsafe_allow_html=True)
    st.balloons()
    st.markdown("---")
if st.button("重新制作一张贺卡",type="secondary"):
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.rerun()
    
    
    
