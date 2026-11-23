
from pathlib import Path
import pandas as pd
import streamlit as st

BASE=Path(__file__).resolve().parent
st.set_page_config(page_title="DSQ Racing HK",page_icon="🏇",layout="wide")
st.markdown("""<style>
.stApp{background:#0B1220;color:#F8FAFC}
[data-testid="stSidebar"]{background:#101C30}
/* Explicit contrast for Streamlit sidebar and widget labels */
[data-testid="stSidebar"] *, [data-testid="stSidebar"] label,
[data-testid="stSidebar"] p, [data-testid="stSidebar"] span,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"]{color:#F1F5F9!important}
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p{color:#CBD5E1!important}
[data-testid="stSidebar"] [role="radiogroup"] label{color:#F1F5F9!important}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked){background:#1E3A42;border-radius:8px}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) p{color:#6EE7B7!important;font-weight:700}
/* Widget headings must remain legible on the dark main canvas */
[data-testid="stWidgetLabel"] p, [data-testid="stWidgetLabel"] label,
[data-testid="stSelectbox"] label p, [data-testid="stRadio"] label p,
[data-testid="stMarkdownContainer"] p{color:#F1F5F9}
[data-testid="stCaptionContainer"] p{color:#CBD5E1!important}
/* Keep select controls dark and their text bright */
[data-baseweb="select"]>div{background:#172336!important;border-color:#475569!important;color:#F8FAFC!important}
[data-baseweb="select"] input,[data-baseweb="select"] span{color:#F8FAFC!important}
[data-baseweb="popover"] [role="listbox"]{background:#172336!important}
[data-baseweb="popover"] [role="option"]{color:#F8FAFC!important;background:#172336!important}
[data-baseweb="popover"] [role="option"]:hover{background:#254B49!important}
[data-testid="stMetricLabel"] p{color:#CBD5E1!important}

[data-testid="stMetric"]{background:#172336;border:1px solid #26374B;border-radius:14px;padding:15px}
[data-testid="stMetricValue"]{color:#34D399}
h1,h2,h3{color:#F8FAFC!important}
div[data-testid="stDataFrame"]{border:1px solid #26374B;border-radius:10px}
</style>""",unsafe_allow_html=True)

@st.cache_data
def load():
    df=pd.read_csv(BASE/"data"/"rides_2025_26.csv",dtype={"race_id":str})
    df["finish"]=pd.to_numeric(df["finish"],errors="coerce")
    df["distance"]=pd.to_numeric(df["distance"],errors="coerce")
    return df
df=load()
JOCKEYS=[
("潘頓","Zac Purton","zac.png"),("布文","Hugh Bowman","bowman.png"),
("艾兆禮","Andrea Atzeni","atzeni.png"),("田泰安","Karis Teetan","teetan.png"),
("周俊樂","Jerry Chau","chau.png")]
TRAINERS=[
("方嘉柏","Caspar Fownes",575,69,44,48,"fownes.png"),
("沈集成","Danny Shum",530,65,41,41,"shum.png"),
("廖康銘","Mark Newnham",567,61,55,51,"newnham.png"),
("大衛希斯","David Hayes",672,56,50,44,"hayes.png"),
("呂健威","Francis Lui",549,56,50,69,"lui.png")]
DISTANCES=[1000,1200,1400,1600,1650,1800,2000,2200,2400]

def pct(num,den):
    return f"{100*num/den:.2f}%" if den else "N/A"

def portrait(folder,name,width=170):
    p=BASE/"assets"/folder/name
    if p.exists():st.image(str(p),width=width)

def outcomes(frame):
    n=len(frame)
    valid=frame["finish"].notna().sum()
    wins=int((frame["finish"]==1).sum())
    second=int((frame["finish"]==2).sum())
    third=int((frame["finish"]==3).sum())
    other=int((frame["finish"]>3).sum())
    missing=n-valid
    return n,wins,second,third,other,missing

def position_table(frame):
    n,w,s,t,o,m=outcomes(frame)
    # Percentages use all recorded rides; missing results are separately disclosed.
    return pd.DataFrame([
        {"Finish":"1st","Percentage":pct(w,n)},
        {"Finish":"2nd","Percentage":pct(s,n)},
        {"Finish":"3rd","Percentage":pct(t,n)},
        {"Finish":"Other","Percentage":pct(o,n)},
        {"Finish":"Missing result","Percentage":pct(m,n)}])

def distance_table(frame):
    rows=[]
    for d in DISTANCES:
        part=frame[frame["distance"]==d]
        n,w,s,t,o,m=outcomes(part)
        rows.append({"Distance":f"{d}m","Win %":pct(w,n),"2nd %":pct(s,n),
                     "3rd %":pct(t,n),"Other %":pct(o,n),
                     "Missing %":pct(m,n)})
    return pd.DataFrame(rows)

def metrics(items):
    cols=st.columns(len(items))
    for col,(label,value) in zip(cols,items):
        col.metric(label,value)

def label(x):
    return f"{x[0]} · {x[1]}"

st.sidebar.markdown("## DSQ :green[Racing] HK")
st.sidebar.caption("2025/26 · Historical sports analytics")
page=st.sidebar.radio("Navigate",["總覽 · Overview","騎師統計 · Jockey Statistics",
                                   "練馬師統計 · Trainer Statistics","騎練配搭 · Jockey × Trainer"])
st.sidebar.divider()
st.sidebar.caption("Historical records only · No forecasting")

if page.startswith("總覽"):
    st.title("DSQ Racing HK")
    st.subheader("Where Racing Meets Data Science.")
    metrics([("Jockey profiles","5"),("Trainer profiles","5"),
             ("Historical jockey rides",f"{len(df):,}"),("Season","2025/26")])
    st.divider()
    st.markdown("### Explore the database")
    st.markdown("**騎師統計 · Jockey Statistics** — Historical finishing percentages and distance records.")
    st.markdown("**練馬師統計 · Trainer Statistics** — Full-season trainer results.")
    st.markdown("**騎練配搭 · Jockey × Trainer** — Shared historical rides by distance.")
    st.info("The jockey archive covers five riders only. Trainer season totals cover all of each selected trainer's runners and are a separate dataset.")

elif page.startswith("騎師"):
    st.title("騎師統計 · Jockey Statistics")
    choice=st.selectbox("Search jockey · 選擇騎師",range(len(JOCKEYS)),format_func=lambda i:label(JOCKEYS[i]))
    zh,en,img=JOCKEYS[choice]
    left,right=st.columns([1,4])
    with left:portrait("jockeys",img)
    with right:
        st.header(f"{zh} · {en}")
        st.caption("2025/26 historical race archive")
    part=df[df["jockey_zh"]==zh]
    n,w,s,t,o,m=outcomes(part)
    metrics([("Rides",n),("Wins",w),("Win rate",pct(w,n)),("Top-three rate",pct(w+s+t,n))])
    st.subheader("名次分佈 · Finishing positions")
    st.dataframe(position_table(part),hide_index=True,use_container_width=True)
    st.subheader("途程表現 · Distance performance")
    st.dataframe(distance_table(part),hide_index=True,use_container_width=True)
    st.caption(f"Missing finishing positions: {m}. Denominator for each percentage is all rides in that category.")

elif page.startswith("練馬"):
    st.title("練馬師統計 · Trainer Statistics")
    choice=st.selectbox("Search trainer · 選擇練馬師",range(len(TRAINERS)),format_func=lambda i:label(TRAINERS[i]))
    zh,en,starts,w,s,t,img=TRAINERS[choice]
    left,right=st.columns([1,4])
    with left:portrait("trainers",img)
    with right:
        st.header(f"{zh} · {en}")
        st.caption("2025/26 full-season trainer summary")
    metrics([("Starts",starts),("Wins",w),("Win rate",pct(w,starts)),
             ("Top-three rate",pct(w+s+t,starts))])
    st.subheader("全季成績 · Season results")
    st.dataframe(pd.DataFrame([
        {"Finish":"1st","Percentage":pct(w,starts)},
        {"Finish":"2nd","Percentage":pct(s,starts)},
        {"Finish":"3rd","Percentage":pct(t,starts)},
        {"Finish":"Other","Percentage":pct(starts-w-s-t,starts)}]),
        hide_index=True,use_container_width=True)
    st.caption("Trainer totals are from the supplied full-season summary, not just rides by the five archived jockeys.")

else:
    st.title("騎練配搭 · Jockey × Trainer")
    jc=st.selectbox("Jockey · 騎師",range(len(JOCKEYS)),format_func=lambda i:label(JOCKEYS[i]))
    tc=st.selectbox("Trainer · 練馬師",range(len(TRAINERS)),format_func=lambda i:label(TRAINERS[i]))
    jzh,jen,jimg=JOCKEYS[jc]
    tzh,ten,_,_,_,_,timg=TRAINERS[tc]
    col1,col2,col3=st.columns([1,1,3])
    with col1:portrait("jockeys",jimg,120)
    with col2:portrait("trainers",timg,120)
    with col3:
        st.subheader(f"{jen} × {ten}")
        st.caption("2025/26 historical shared rides")
    part=df[(df["jockey_zh"]==jzh)&(df["trainer_zh"]==tzh)]
    n,w,s,t,o,m=outcomes(part)
    metrics([("Shared rides",n),("Win %",pct(w,n)),("2nd %",pct(s,n)),
             ("3rd %",pct(t,n))])
    st.subheader("歷史名次 · Finishing positions")
    st.dataframe(position_table(part),hide_index=True,use_container_width=True)
    st.subheader("途程分佈 · Distance breakdown")
    st.dataframe(distance_table(part),hide_index=True,use_container_width=True)
    st.caption("Percentages use the pair's rides at each distance. N/A means no rides. Missing results are shown separately; no simulated outcomes.")
