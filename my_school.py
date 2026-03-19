import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# 1. 화면 기본 설정
st.set_page_config(page_title="병점고 입시 데이터", layout="wide")
st.title("🏫 병점고 맞춤 입시 대시보드 (수시+정시 통합)")
st.info("💡 안내: 수시(내신) 등급은 1에 가까울수록 좋고, 정시(수능) 백분위는 100에 가까울수록 좋습니다.")

# 2. 왼쪽 사이드바 리모컨 (필터)
st.sidebar.header("🔍 수시 연도 필터")
st.sidebar.markdown("원하는 연도를 선택하면 수시 그래프가 깔끔해집니다.")
selected_year = st.sidebar.radio("📅 연도 선택", ["모두 보기", "2025", "2026"])

# 3. 수시 데이터를 필터링하고 예쁘게 가공하는 함수
def filter_and_format(df, year):
    if year != "모두 보기":
        df = df[df['년도'] == year].copy()
    else:
        df = df.copy()
    df = df.sort_values(by='등급', ascending=True)
    df['대학_학과'] = df['대학명'] + '<br><span style="font-size:14px; color:gray;">' + df['모집단위'] + '</span>'
    return df

# 4. 구간을 3등분하여 '상/중/하'를 판별하는 함수
def get_grade_detail(percentile):
    if percentile >= 96.0: g, l, u = 1, 96.0, 100.0
    elif percentile >= 89.0: g, l, u = 2, 89.0, 96.0
    elif percentile >= 77.0: g, l, u = 3, 77.0, 89.0
    elif percentile >= 60.0: g, l, u = 4, 60.0, 77.0
    elif percentile >= 40.0: g, l, u = 5, 40.0, 60.0
    elif percentile >= 23.0: g, l, u = 6, 23.0, 40.0
    elif percentile >= 11.0: g, l, u = 7, 11.0, 23.0
    elif percentile >= 4.0: g, l, u = 8, 4.0, 11.0
    else: g, l, u = 9, 0.0, 4.0
    
    step = (u - l) / 3
    if percentile >= u - step: sub = "상"
    elif percentile >= l + step: sub = "중"
    else: sub = "하"
        
    return f"{g}등급 {sub}"

# 5. 전형별 탭 만들기
tab1, tab2, tab3, tab4, tab5 = st.tabs(["📚 교과 전형", "🧑‍🏫 종합 전형", "✍️ 논술 전형", "💯 정시 상세 사례", "📈 정시 대학별 평균"])

# ----------------- 교과 전형 -----------------
with tab1:
    st.subheader("교과 전형 합격 사례")
    data_gyogwa = pd.DataFrame([
        ['고려대', '신소재공학부', 1.52, '2025'], ['덕성여대', '유아교육과', 2.45, '2025'],
        ['가천대', '유아교육학과', 3.06, '2025'], ['경기대', '휴먼서비스학부', 3.29, '2025'],
        ['신한대', '치기공학과', 3.60, '2025'], ['한국해양대', '기관시스템공학부', 3.75, '2025'],
        ['경동대', '치기공학과', 4.89, '2025'], ['백석대', '자유전공학부', 5.44, '2025'],
        ['호서대', '전기공학과', 5.83, '2025'], ['청주대', '전기제어공학과', 5.88, '2025'],
        ['동국대(WISE)', '글로컬인재학부', 6.04, '2025'], ['원광대', '전기공학과', 6.12, '2025'],
        ['남서울대', '전자공학과', 6.30, '2025'], ['우송대', '물류시스템학과', 6.75, '2025'],
        ['강원대', '기계공학과', 6.78, '2025'], ['한경국립대', '한국수어교육전공', 7.53, '2025'],
        ['중앙대', '약학부', 1.08, '2026'], ['경희대', '한의예과', 1.10, '2026'],
        ['상명대', '생명화학공학부', 2.76, '2026'], ['한신대', '인문융합계열', 3.50, '2026'],
        ['건양대', '인공지능학과', 4.00, '2026'], ['경남대', '인공지능학과', 4.13, '2026'],
        ['전주대', '인공지능학과', 5.12, '2026'], ['상지대', '유아교육학과', 5.49, '2026'],
        ['서울한영대', '아동보육학과', 6.02, '2026'], ['원광대', '공학3계열', 6.81, '2026'],
        ['우석대', '유아특수교육과', 6.84, '2026'], ['유원대', 'AI소프트웨어학과', 6.89, '2026'],
        ['한경국립대', '한국수어교육전공', 8.03, '2026']
    ], columns=['대학명', '모집단위', '등급', '년도'])
    
    view_gyogwa = filter_and_format(data_gyogwa, selected_year)
    st.dataframe(view_gyogwa[['대학명', '모집단위', '등급', '년도']], use_container_width=True, height=200)
    fig1 = px.bar(view_gyogwa, x='대학_학과', y='등급', color='년도', text='등급')
    fig1.update_yaxes(autorange="reversed")
    fig1.update_traces(textfont_size=16, texttemplate='%{text:.2f}', textposition='inside') 
    fig1.update_layout(height=400, xaxis_title="") 
    fig1.update_xaxes(tickfont_size=14)
    st.plotly_chart(fig1, use_container_width=True)

# ----------------- 종합 전형 -----------------
with tab2:
    st.subheader("종합 전형 합격 사례")
    data_jonghap = pd.DataFrame([
        ['서울대', '물리·천문학부', 1.46, '2025'], ['연세대', '신소재공학부', 1.52, '2025'],
        ['한양대', '신소재공학부', 1.52, '2025'], ['성균관대', '약학과', 1.54, '2025'],
        ['고려대', '경영대학', 1.85, '2025'], ['서울대', '경영대학', 1.85, '2025'],
        ['고려대', '자유전공학부', 1.91, '2025'], ['성균관대', '자유전공계열', 1.91, '2025'],
        ['성균관대', '소프트웨어학과', 1.91, '2025'], ['연세대', '첨단컴퓨팅학부', 1.91, '2025'],
        ['고려대', '생명과학부', 2.21, '2025'], ['고려대', '물리학과', 2.21, '2025'],
        ['포항공대', '단일계열', 2.21, '2025'], ['한양대', '한양인터칼리지학부', 2.21, '2025'],
        ['성균관대', '자유전공계열', 2.29, '2025'], ['성균관대', '공학계열', 2.48, '2025'],
        ['성균관대', '자연과학계열', 2.51, '2025'], ['이화여대', '스크랜튼학부', 2.57, '2025'],
        ['경북대', '에너지공학부', 3.25, '2025'], ['동덕여대', '아동학전공', 3.26, '2025'],
        ['육군사관학교', '학교장추천', 4.85, '2025'], ['단국대', '식량생명공학전공', 4.89, '2025'],
        ['서울대', '국어교육과', 1.12, '2026'], ['한양대', '의예과', 1.12, '2026'],
        ['서울대', '약학계열', 1.46, '2026'], ['성균관대', '약학과', 1.46, '2026'],
        ['고려대', '전기전자공학부', 1.58, '2026'], ['연세대', '전기전자공학부', 1.58, '2026'],
        ['포스텍', '단일계열', 1.58, '2026'], ['성균관대', '반도체시스템공학과', 1.58, '2026'],
        ['고려대', '컴퓨터학과', 1.70, '2026'], ['한양대', '컴퓨터소프트웨어학부', 1.70, '2026'],
        ['서울대', '언어학과', 1.79, '2026'], ['고려대', '자유전공학부', 1.79, '2026'],
        ['연세대', '융합인문사회과학부', 1.79, '2026'], ['서울대', '첨단융합학부', 1.80, '2026'],
        ['성균관대', '자유전공계열', 1.94, '2026'], ['고려대', '경제학과', 2.02, '2026'],
        ['성균관대', '에너지학과', 2.21, '2026'], ['연세대', '응용통계학과', 2.40, '2026'],
        ['성균관대', '공학계열', 2.60, '2026'], ['성균관대', '수학교육과', 2.65, '2026'],
        ['단국대', '문예창작과', 4.85, '2026']
    ], columns=['대학명', '모집단위', '등급', '년도'])

    view_jonghap = filter_and_format(data_jonghap, selected_year)
    st.dataframe(view_jonghap[['대학명', '모집단위', '등급', '년도']], use_container_width=True, height=200)
    fig2 = px.bar(view_jonghap, x='대학_학과', y='등급', color='년도', text='등급')
    fig2.update_yaxes(autorange="reversed")
    fig2.update_traces(textfont_size=16, texttemplate='%{text:.2f}', textposition='inside')
    fig2.update_layout(height=400, xaxis_title="")
    fig2.update_xaxes(tickfont_size=14)
    st.plotly_chart(fig2, use_container_width=True)

# ----------------- 논술 전형 -----------------
with tab3:
    st.subheader("논술 전형 합격 사례")
    data_nonsul = pd.DataFrame([
        ['중앙대', '영어교육과', 1.80, '2025'], ['중앙대', '동물생명공학전공', 2.20, '2025'],
        ['한국외대', '자유전공학부', 3.47, '2025'], ['홍익대', '신소재 화공시스템공학부', 3.48, '2025'],
        ['아주대', '전자공학과', 3.57, '2025'], ['동국대', '교육학과', 3.70, '2025'],
        ['경희대', '경영학과', 4.25, '2025'], ['인하대', '간호학과', 4.30, '2025'],
        ['가천대', '간호학과', 4.35, '2025'], ['성신여대', '화학·에너지융합학부', 4.63, '2025'],
        ['건국대', 'KU자유전공학부', 4.65, '2025'], ['덕성여대', '과학기술대학', 4.78, '2025'],
        ['이화여대', '미디어학부', 4.83, '2025'], ['홍익대', '경영학부', 4.84, '2025'],
        ['단국대', '공학계열광역', 4.92, '2025'], ['아주대', '경영학과', 5.18, '2025'],
        ['세종대', '행정학과', 5.30, '2025'], ['단국대', '공학계열광역', 5.68, '2025'],
        ['덕성여대', '인문사회', 5.83, '2025'],
        ['한국외대', 'AI융합학부', 2.20, '2026'], ['경희대', '약학과', 2.26, '2026'],
        ['한국외대', '자유전공학부', 2.93, '2026'], ['연세대', '화학과', 3.00, '2026'],
        ['성균관대', '자유전공계열', 3.14, '2026'], ['고려대', '화학과', 3.22, '2026'],
        ['성균관대', '인문과학계열', 3.98, '2026'], ['인하대', '간호학과', 4.08, '2026'],
        ['가천대', '반도체물리학과', 4.15, '2026'], ['한국항공대', '공과대학', 4.15, '2026'],
        ['건국대', '부동산학과', 4.32, '2026'], ['한신대', '금융공학', 5.77, '2026']
    ], columns=['대학명', '모집단위', '등급', '년도'])

    view_nonsul = filter_and_format(data_nonsul, selected_year)
    st.dataframe(view_nonsul[['대학명', '모집단위', '등급', '년도']], use_container_width=True, height=200)
    fig3 = px.bar(view_nonsul, x='대학_학과', y='등급', color='년도', text='등급')
    fig3.update_yaxes(autorange="reversed")
    fig3.update_traces(textfont_size=16, texttemplate='%{text:.2f}', textposition='inside')
    fig3.update_layout(height=400, xaxis_title="")
    fig3.update_xaxes(tickfont_size=14)
    st.plotly_chart(fig3, use_container_width=True)

# ----------------- 정시 상세 사례 -----------------
with tab4:
    st.subheader("💯 정시(수능) 합격 사례 총망라")
    st.markdown("의예과부터 주요 대학까지 PDF에 수록된 모든 상세 수능 성적(백분위)입니다.")
    
    data_jeongsi_full = pd.DataFrame([
        ['가톨릭대', '의예과', 99, 100, '2등급', 99, 98], ['경희대', '의예과', 100, 100, '1등급', 97, 99],
        ['고려대', '의과대학', 100, 99, '1등급', 99, 97], ['순천향대', '의예과', 100, 99, '1등급', 99, 99],
        ['인하대', '의예과', 100, 99, '1등급', 99, 97], ['중앙대', '의학부', 100, 99, '1등급', 99, 97],
        ['한양대', '의예과', 99, 100, '2등급', 99, 99], ['경희대', '약학과', 84, 99, '1등급', 99, 99],
        ['동국대(WISE)', '한의예과', 99, 99, '1등급', 97, 90], ['연세대', '치의예과', 100, 99, '1등급', 99, 99],
        ['서울대', '수의예과', 100, 99, '1등급', 99, 99], ['서울대', '건축학과', 95, 100, '2등급', 97, 86],
        ['서울대', '기계공학부', 99, 99, '1등급', 97, 63], ['서울대', '식물생산과학부', 98, 96, '2등급', 99, 99],
        ['서울대', '응용생물화학부', 100, 97, '2등급', 93, 63], ['서울대', '수리과학부', 99, 100, '2등급', 96, 58],
        ['서울대', '공과대학 광역', 98, 98, '1등급', 99, 98], ['고려대', '지구환경과학과', 88, 98, '2등급', 95, 99],
        ['고려대', '융합에너지공학과', 97, 96, '2등급', 93, 99], ['고려대', '전기전자공학부', 95, 100, '2등급', 97, 86],
        ['고려대', '생명공학부', 99, 95, '2등급', 95, 87], ['고려대', '기계공학부', 96, 97, '2등급', 98, 95],
        ['성균관대', '건설환경공학부', 92, 95, '2등급', 99, 90], ['성균관대', '반도체융합공학과', 95, 100, '2등급', 97, 86],
        ['성균관대', '자연과학계열', 91, 97, '2등급', 97, 87], ['성균관대', '공학계열', 91, 97, '2등급', 97, 87],
        ['성균관대', '에너지학과', 95, 99, '3등급', 90, 86], ['성균관대', '반도체시스템공학과', 99, 99, '2등급', 96, 74],
        ['성균관대', '소프트웨어학과', 91, 99, '2등급', 99, 91]
    ], columns=['대학명', '모집단위', '국어', '수학', '영어', '탐구1', '탐구2'])
    
    view_full = data_jeongsi_full.copy()
    for col in ['국어', '수학', '탐구1', '탐구2']:
        view_full[col] = view_full[col].astype(str) + ' %'
    st.dataframe(view_full, use_container_width=True, height=250)
    
    df_melt_full = data_jeongsi_full.melt(id_vars=['대학명', '모집단위'], value_vars=['국어', '수학'], var_name='과목', value_name='백분위')
    df_melt_full['대학_학과'] = df_melt_full['대학명'] + '<br><span style="font-size:12px; color:gray;">' + df_melt_full['모집단위'] + '</span>'

    fig4 = px.bar(df_melt_full, x='대학_학과', y='백분위', color='과목', barmode='group', title="합격자 국어/수학 백분위 비교")
    fig4.update_yaxes(range=[80, 105], title="수능 백분위(%)") 
    fig4.update_layout(height=450, xaxis_title="")
    fig4.update_xaxes(tickfont_size=12)
    st.plotly_chart(fig4, use_container_width=True)

# ----------------- 정시 대학별 평균 (그래프 복구 완료!) -----------------
with tab5:
    st.subheader("📈 정시 대입 백분위 인문/자연 평균")
    
    data_avg = pd.DataFrame([
        ['서울대', 95.8, 94.2], ['고려대', 93.0, 94.1], ['서강대', 93.1, 90.95],
        ['성균관대', 92.2, 92.42], ['한양대', 91.5, 92.47], ['이화여대', 89.8, 90.22],
        ['중앙대', 88.6, 90.9], ['경희대', 88.0, 88.4], ['시립대', 87.9, 87.9],
        ['건국대', 87.1, 87.3], ['동국대', 87.7, 86.9], ['홍익대', 85.0, 86.5],
        ['숙명여대', 86.8, 87.4], ['광운대', 80.4, 82.5], ['세종대', 81.3, 82.3],
        ['서울과기대', 83.2, 83.7], ['상명대', 78.4, 79.4], ['명지대', 78.9, 78.9],
        ['가천대', 87.1, 84.9], ['단국대', 83.82, 84.6], ['아주대', 82.3, 80.7],
        ['인하대', 81.1, 78.6]
    ], columns=['대학명', '인문평균(%)', '자연평균(%)'])
    
    st.markdown("### 📊 대학별 평균 백분위 표 (환산 등급 포함)")
    st.markdown("점수 옆의 괄호 안 글자는 수능 백분위를 기준으로 환산한 **예상 등급(상/중/하)**입니다.")
    
    col_left, col_center, col_right = st.columns([1, 2, 1])
    
    with col_center:
        for i in range(0, len(data_avg), 5):
            chunk = data_avg.iloc[i:i+5]
            
            html_table = "<table style='width:100%; text-align:center; margin-bottom:30px; border-collapse: collapse; font-family: sans-serif;'>"
            html_table += "<tr style='background-color:#f0f2f6; border-bottom: 2px solid #ddd;'>"
            html_table += "<th style='padding:10px; font-size:16px;'>대학명</th>"
            html_table += "<th style='padding:10px; font-size:16px;'>인문평균(%)</th>"
            html_table += "<th style='padding:10px; font-size:16px;'>자연평균(%)</th>"
            html_table += "</tr>"
            
            for _, row in chunk.iterrows():
                hum_percentile = row['인문평균(%)']
                sci_percentile = row['자연평균(%)']
                hum_grade = get_grade_detail(hum_percentile)
                sci_grade = get_grade_detail(sci_percentile)
                
                html_table += "<tr style='border-bottom: 1px solid #eee;'>"
                html_table += f"<td style='padding:12px; font-size:20px; font-weight:900; color:#1f77b4;'>{row['대학명']}</td>"
                html_table += f"<td style='padding:12px; font-size:18px;'>{hum_percentile:.1f}% <span style='font-size:14px; color:#888;'>({hum_grade})</span></td>"
                html_table += f"<td style='padding:12px; font-size:18px;'>{sci_percentile:.1f}% <span style='font-size:14px; color:#888;'>({sci_grade})</span></td>"
                html_table += "</tr>"
                
            html_table += "</table>"
            st.markdown(html_table, unsafe_allow_html=True)

    st.divider()

    # --- 2. 그래프를 2 파트로 쪼개기 (상위권 / 중위권) ---
    st.markdown("### 📈 전체 흐름 꺾은선 그래프 (두 파트로 나누어 보기)")
    
    data_top = data_avg.iloc[:13] # 서울대 ~ 숙명여대
    data_mid = data_avg.iloc[13:] # 광운대 ~ 인하대
    
    # ★ 컴퓨터가 절대 헷갈리지 않는 '안전한 글자 넣기' 방식으로 수정했습니다! ★
    # 첫 번째 파트: 상위권 대학
    st.markdown("#### ① 상위권 대학 (서울대 ~ 숙명여대)")
    fig_top = go.Figure()
    
    # 인문계열 
    fig_top.add_trace(go.Scatter(
        x=data_top['대학명'], 
        y=data_top['인문평균(%)'], 
        mode='lines+markers+text', 
        name='인문 계열',
        text=[f"{v:.1f}" for v in data_top['인문평균(%)']], # 안전한 방식
        textposition="top center", 
        textfont=dict(size=15, color='red'), 
        line=dict(color='red', width=3)
    ))
    
    # 자연계열
    fig_top.add_trace(go.Scatter(
        x=data_top['대학명'], 
        y=data_top['자연평균(%)'], 
        mode='lines+markers+text', 
        name='자연 계열',
        text=[f"{v:.1f}" for v in data_top['자연평균(%)']], # 안전한 방식
        textposition="bottom center", 
        textfont=dict(size=15, color='blue'), 
        line=dict(color='blue', width=3)
    ))
    fig_top.update_layout(height=450, hovermode="x unified", font=dict(size=15))
    fig_top.update_yaxes(range=[82, 98], title="백분위 평균(%)")
    st.plotly_chart(fig_top, use_container_width=True)
    
    # 두 번째 파트: 중위권/수도권 대학
    st.markdown("#### ② 주요/수도권 대학 (광운대 ~ 인하대)")
    fig_mid = go.Figure()
    
    # 인문계열
    fig_mid.add_trace(go.Scatter(
        x=data_mid['대학명'], 
        y=data_mid['인문평균(%)'], 
        mode='lines+markers+text', 
        name='인문 계열',
        text=[f"{v:.1f}" for v in data_mid['인문평균(%)']], # 안전한 방식
        textposition="top center", 
        textfont=dict(size=15, color='red'), 
        line=dict(color='red', width=3)
    ))
    
    # 자연계열
    fig_mid.add_trace(go.Scatter(
        x=data_mid['대학명'], 
        y=data_mid['자연평균(%)'], 
        mode='lines+markers+text', 
        name='자연 계열',
        text=[f"{v:.1f}" for v in data_mid['자연평균(%)']], # 안전한 방식
        textposition="bottom center", 
        textfont=dict(size=15, color='blue'), 
        line=dict(color='blue', width=3)
    ))
    fig_mid.update_layout(height=450, hovermode="x unified", font=dict(size=15))
    fig_mid.update_yaxes(range=[75, 90], title="백분위 평균(%)")
    st.plotly_chart(fig_mid, use_container_width=True)
