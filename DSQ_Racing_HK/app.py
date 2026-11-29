from pathlib import Path
import pandas as pd
import streamlit as st
from profiles import JOCKEYS, TRAINERS
BASE=Path(__file__).resolve().parent
st.set_page_config(page_title='DSQ Racing HK',layout='wide')
st.markdown('''<style>.stApp{background:#0B1220;color:#F8FAFC} [data-testid="stSidebar"]{background:#101C30} h1,h2,h3{color:#F8FAFC!important} [data-testid="stMetric"]{background:#182631;border:1px solid #334155;border-radius:12px;padding:16px} [data-testid="stMetricValue"]{color:#34D399} .hero{background:linear-gradient(120deg,#153e35,#0B1220);padding:36px;border:1px solid #31564c;border-radius:16px;margin-bottom:24px}.hero h1{font-size:2.8rem;margin:8px 0}.eyebrow{color:#34D399;letter-spacing:2px;font-size:.8rem}</style>''',unsafe_allow_html=True)
@st.cache_data
def load(): return pd.read_csv(BASE/'data/coverage.csv',dtype={'race_id':str})
df=load()
st.sidebar.title('DSQ RACING HK')
st.sidebar.caption('香港賽馬數據分析 · V1.1')
page=st.sidebar.radio('Navigation / 導覽',['Overview','Jockeys','Trainers','Methodology'])
if page=='Overview':
 st.markdown('<div class="hero"><div class="eyebrow">2025/26 · HISTORICAL ARCHIVE</div><h1>Beyond the Racetrack</h1><p>Hong Kong racing through data science · 香港賽馬數據研究</p></div>',unsafe_allow_html=True)
 for c,(label,value) in zip(st.columns(4),[('Jockeys 騎師',len(JOCKEYS)),('Trainers 練馬師',len(TRAINERS)),('Ride records 紀錄',f'{len(df):,}'),('Racecourses 馬場',df.venue.nunique())]): c.metric(label,value)
 st.subheader('Explore the archive / 探索數據')
 a,b=st.columns(2)
 with a:
  st.image(str(BASE/'assets/jockeys/zac.png'),width=150); st.subheader('Jockey directory'); st.write('Historical participation and archive coverage.')
 with b:
  st.image(str(BASE/'assets/trainers/shum.png'),width=150); st.subheader('Trainer directory'); st.write('Season participation and individual profiles.')
 st.caption('Use the sidebar to explore. Independent academic project; not affiliated with HKJC.')
elif page=='Jockeys':
 st.title('Jockey Directory / 騎師檔案')
 people=sorted(JOCKEYS,key=lambda p:p[1]); p=st.selectbox('Profile / 檔案',people,format_func=lambda p:f'{p[1]} · {p[0]}'); sub=df[df.jockey==p[0]].copy()
 a,b=st.columns([1,3]); a.image(str(BASE/'assets/jockeys'/p[2]),width=170)
 with b:
  st.header(p[1]+' · '+p[0]); c,d=st.columns(2); c.metric('Recorded rides',len(sub)); d.metric('Missing result records',int(sub.missing.sum()))
 st.subheader('Archive coverage by month / 每月紀錄')
 sub['month']=pd.to_datetime(sub.date,dayfirst=True).dt.strftime('%Y-%m'); st.bar_chart(sub.groupby('month').size())
 st.caption('Counts describe archive participation, not ability or future results.')
elif page=='Trainers':
 st.title('Trainer Directory / 練馬師檔案'); p=st.selectbox('Profile / 檔案',sorted(TRAINERS,key=lambda p:p[1]),format_func=lambda p:f'{p[1]} · {p[0]}'); a,b=st.columns([1,3]); a.image(str(BASE/'assets/trainers'/p[2]),width=170)
 with b:
  st.header(p[1]+' · '+p[0]); st.metric('Reported season starts / 出馬次數',p[3]); st.caption('Previously supplied season summary; not independently reconciled against full trainer records.')
else:
 st.title('Research Methodology / 研究方法')
 st.write('Source: ten supplied historical jockey record files, 2025/26. Trainer totals are separately reported season summaries.')
 st.metric('Duplicate jockey/date/race keys',int(df.duplicated(['jockey','date','race_id']).sum())); st.metric('Blank result fields',int(df.missing.sum())); st.metric('Recorded observations',len(df))
 st.write('Only participation and archive coverage are retained. Blank results are not imputed. Selected participants are not the full racing population. Trainer and jockey totals overlap and must not be added. No odds, forecasts or selection tools are included.')
st.divider(); st.caption('DSQ Racing HK · Independent Data Science Project · V1.1')
