import streamlit as st
from datetime import datetime, timedelta

# ページの設定
st.set_page_config(page_title="ふかのやる気スイッチ", page_icon="🔥")

st.title("🔥 ふかの『やる気スイッチメモ』世界公開版")
st.write("このURLを知ってる人は、誰でもふかのツールを体験できるで！")

# --- 入力フォーム ---
with st.form("yaruki_form"):
    task_name = st.text_input("何をしたん？", placeholder="例：プログラミング、読書")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        t_decide = st.time_input("決意", value=(datetime.now() - timedelta(hours=1)).time())
    with col2:
        t_start = st.time_input("着手", value=(datetime.now() - timedelta(minutes=30)).time())
    with col3:
        t_end = st.time_input("終了", value=datetime.now().time())
    
    excuse = st.text_area("着手までの言い訳")
    submitted = st.form_submit_button("判定する")

if submitted:
    dt_decide = datetime.combine(datetime.today(), t_decide)
    dt_start = datetime.combine(datetime.today(), t_start)
    dt_end = datetime.combine(datetime.today(), t_end)
    
    wait_min = max(0, (dt_start - dt_decide).total_seconds() / 60)
    work_min = max(0, (dt_end - dt_start).total_seconds() / 60)
    factor = round(work_min / wait_min, 2) if wait_min > 0 else work_min

    st.divider()
    st.subheader(f"判定結果：やる気係数 {factor}")
    
    if factor >= 5:
        st.balloons()
        st.success(f"【判定：神】ふか、最高やん！")
    elif factor >= 1:
        st.info(f"【判定：凡人】次は『{excuse}』を少し削ってみよか。")
    else:
        st.error(f"【判定：ズボラ】おいふか！次は即行動やぞ！")