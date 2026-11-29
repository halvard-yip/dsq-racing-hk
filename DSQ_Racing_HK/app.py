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
st.title('DSQ RACING HK')
st.caption('香港賽馬數據分析 · 2025/26 · V1.1')
page=st.radio('Navigation / 導覽',['Jockey','Trainer','Jockey × Trainer'],horizontal=True,label_visibility='collapsed')
st.divider()
if page != 'Trainer':
 j=st.selectbox('Select jockey 選擇騎師',sorted(JOCKEYS,key=lambda p:p[1]),format_func=lambda p:p[1]+' · '+p[0])
if page != 'Jockey':
 t=st.selectbox('Select trainer 選擇練馬師',sorted(TRAINERS,key=lambda p:p[1]),format_func=lambda p:p[1]+' · '+p[0])
sub=df.copy()
if page != 'Trainer': sub=sub[sub.jockey==j[0]]
if page != 'Jockey': sub=sub[sub.trainer==t[0]]
people=[('jockeys',j)] if page=='Jockey' else [('trainers',t)] if page=='Trainer' else [('jockeys',j),('trainers',t)]
cols=st.columns([1]*len(people)+[3])
for c,(folder,p) in zip(cols,people): c.image(str(BASE/'assets'/folder/p[2]),width=150)
with cols[-1]:
 st.header(' × '.join(p[1]+' · '+p[0] for _,p in people))
 st.caption('Historical profile / 歷史檔案')
st.subheader('Season summary 全季統計')
n=len(sub)
a,b=st.columns(2)
a.metric('Archived records 紀錄',f'{n:,}')
b.metric('Result field completeness 完整度',f'{100*(1-sub.missing.mean()):.1f}%' if n else 'N/A')
if page=='Trainer':
 st.metric('Reported season starts 全季出馬',t[3]); st.caption('Archive covers selected jockeys only; reported season total is separately supplied and not fully audited.')
st.subheader('Racecourse coverage 馬場紀錄')
rows=[]
for venue,label in [('沙田','Sha Tin 沙田'),('跑馬地','Happy Valley 跑馬地')]:
 count=int((sub.venue==venue).sum()); rows.append({'Racecourse 馬場':label,'Records 紀錄':count,'Share 比例':f'{100*count/n:.1f}%' if n else 'N/A'})
rows.append({'Racecourse 馬場':'Overall 總計','Records 紀錄':n,'Share 比例':'100.0%' if n else 'N/A'})
st.table(pd.DataFrame(rows).set_index('Racecourse 馬場'))
if not n: st.caption('No matching observations in the selected archive; this does not establish absence of historical participation.')
with st.expander('Data sources and limitations 數據來源與限制'):
 st.write('Historical records from ten supplied jockey files. Percentages describe archive coverage only. Trainer totals overlap with jockey records. Missing results are not imputed. Independent academic project; not affiliated with HKJC.')
st.divider(); st.caption('DSQ Racing HK · Independent Data Science Project · V1.1')
