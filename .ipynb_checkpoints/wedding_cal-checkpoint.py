import streamlit as st
import requests
import plotly.graph_objects as go
from supabase import create_client

st.set_page_config(page_title="Wedding Cost Calculator", layout="wide", page_icon="💍")

st.markdown("""
<style>
:root {
    --bg:       #000000;
    --surface:  #111111;
    --surface2: #1c1c1c;
    --border:   #2a2a2a;
    --pink:     #e8547a;
    --green:    #3ecf8e;
    --text:     #ffffff;
    --muted:    #ffffff;
    --radius:   14px;
}

html, body, [class*="css"], .stApp, .main, .block-container {
    font-family: 'Gill Sans', 'Gill Sans MT', Calibri, sans-serif !important;
    background-color: #000000 !important;
    color: #ffffff !important;
    font-weight: 400 !important;
    font-size: 20px !important;
}

#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 2rem 3rem !important; max-width: 1400px; }

/* 모든 텍스트 흰색 */
h1, h2, h3, h4, p, span, label, div, li, a {
    color: #ffffff !important;
    font-weight: 400 !important;
}

h1 {
    font-size: 3.0rem !important;
    font-weight: 800 !important;
    letter-spacing: -0.01em;
    margin-bottom: 0 !important;
}

/* 위젯 라벨 */
div[data-testid="stWidgetLabel"] label,
div[data-testid="stWidgetLabel"] p {
    color: #ffffff !important;
    font-size: 1.3rem !important;
    font-weight: 700 !important;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}

/* 입력창 */
div[data-testid="stNumberInput"] input,
div[data-testid="stTextInput"] input,
div[data-testid="stTextArea"] textarea {
    background: #1c1c1c !important;
    border: 1px solid #2a2a2a !important;
    border-radius: 8px !important;
    color: #ffffff !important;
    font-weight: 300 !important;
    font-family: 'Gill Sans', 'Gill Sans MT', Calibri, sans-serif !important;
}
div[data-testid="stNumberInput"] input:focus,
div[data-testid="stTextInput"] input:focus {
    border-color: #e8547a !important;
    box-shadow: 0 0 0 2px rgba(232,84,122,0.15) !important;
}

/* 셀렉트박스 */
div[data-testid="stSelectbox"] > div > div,
div[data-baseweb="select"] span,
div[data-baseweb="select"] div {
    background: #1c1c1c !important;
    border-radius: 8px !important;
    color: #ffffff !important;
    font-weight: 300 !important;
    font-size: 0.85rem !important;
}
div[data-baseweb="popover"] ul { background: #1c1c1c !important; }
div[data-baseweb="popover"] li { color: #ffffff !important; font-weight: 300 !important; }
div[data-baseweb="popover"] li:hover { background: #2a2a2a !important; }

/* 버튼 */
.stButton > button {
    background: transparent !important;
    color: #ffffff !important;
    border: 0.5px solid #2a2a2a !important;
    border-radius: 8px !important;
    font-weight: 500 !important;
    font-family: 'Gill Sans', 'Gill Sans MT', Calibri, sans-serif !important;
    transition: opacity 0.2s !important;
    font-size: 0.7rem !important;
}
.stButton > button:hover { opacity: 0.82 !important; }
.stButton > button p { font-weight: 400 !important; }

/* 메트릭 */
div[data-testid="stMetric"] {
    background: #111111 !important;
    border: 1px solid #2a2a2a !important;
    border-radius: 14px !important;
    padding: 1.2rem 1.5rem !important;
}
div[data-testid="stMetricLabel"] p {
    color: #ffffff !important;
    font-size: 1.0rem !important;
    font-weight: 300 !important;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}
div[data-testid="stMetricValue"] {
    color: #ffffff !important;
    font-size: 1.7rem !important;
    font-weight: 400 !important;
}
div[data-testid="stMetricDelta"] { display: none; }

/* 프로그레스바 */
div[data-testid="stProgressBar"] > div { background: #1c1c1c !important; border-radius: 99px !important; }
div[data-testid="stProgressBar"] > div > div { background: linear-gradient(90deg, #e8547a, #f4a261) !important; border-radius: 99px !important; }

/* 익스팬더 */
div[data-testid="stExpander"] {
    background: #111111 !important;
    border: 1px solid #2a2a2a !important;
    border-radius: 12px !important;
}
div[data-testid="stExpander"] summary p { color: #ffffff !important; font-weight: 300 !important; }

hr { border-color: #2a2a2a !important; }

div[data-testid="stCaptionContainer"] p {
    color: #ffffff !important;
    font-size: 0.78rem !important;
    font-weight: 300 !important;
}
div[data-testid="stTextInput"] input::placeholder {
    color: #eeeeee !important;
}
div[data-baseweb="input"] {
    border: 1px solid #2a2a2a !important;
    box-shadow: none !important;
    background: #1c1c1c !important;
}

div[data-testid="stExpander"] summary {
    background: #111111 !important;
    color: #ffffff !important;
}

div[data-testid="stNumberInput"] > div > div:last-child {
    border-left: none !important;
}
div[data-testid="stNumberInput"] button {
    border-left: none !important;
    border-top: none !important;
    border-bottom: none !important;
}
button[data-testid="stNumberInputStepUp"],
button[data-testid="stNumberInputStepDown"] {
    display: none !important;
}

/* 커스텀 */
.section-title {
    font-size: 1.3rem;
    font-weight: 400;
    color: #ffffff;
    margin-bottom: 0.8rem;
    padding-bottom: 0.5rem;
    border-bottom: 1px solid #2a2a2a;
    font-family: 'Gill Sans', 'Gill Sans MT', Calibri, sans-serif;
}
.item-label {
    color: #ffffff;
    font-size: 1.0rem;
    font-weight: 400;
    margin-bottom: 2px;
    font-family: 'Gill Sans', 'Gill Sans MT', Calibri, sans-serif;
}
.converted-amount {
    color: #ffffff;
    font-size: 1.0rem;
    font-weight: 300;
    padding: 4px 8px;
    background: #1c1c1c;
    border-radius: 6px;
    margin-top: 3px;
    margin-bottom: 3px;
    font-family: 'Gill Sans', 'Gill Sans MT', Calibri, sans-serif;
}
.note-display {
    color: #ffffff;
    font-size: 1.0rem;
    font-weight: 300;
    border-left: 2px solid #e8547a;
    padding: 3px 8px;
    margin-top: 3px;
    font-family: 'Gill Sans', 'Gill Sans MT', Calibri, sans-serif;
    font-style: italic;
}
.note-btn button {
    background: none !important;
    background-color: transparent !important;
    border: none !important;
    box-shadow: none !important;
    padding: 0 !important;
    margin: 0 !important;
    min-height: 0 !important;
    height: auto !important;
    width: auto !important;
    font-size: 1rem !important;
    line-height: 1 !important;
}
.note-btn button:hover {
    background: none !important;
    background-color: transparent !important;
    border: none !important;
    box-shadow: none !important;
    opacity: 0.6 !important;
}
.note-btn button:focus, .note-btn button:active {
    background: none !important;
    background-color: transparent !important;
    box-shadow: none !important;
    outline: none !important;
}
button[key*="del_"] {
    font-size: 0.5rem !important;
    width: 0.5rem !important;
    height: 0.5rem !important;
    padding: 0 !important;
}
/* 삭제 버튼과 레이블의 수직 정렬을 맞추기 */
div[data-testid="column"]:has(button[key*="del_"]) {
    display: flex;
    align-items: center;
    justify-content: flex-end;
    margin-top: 1px; /* 레이블 텍스트 높이에 맞춰 미세 조정 */
}

/* 휴지통 버튼 자체의 스타일링 */
button[key*="del_"] {
    background: none !important;
    border: none !important;
    padding: 0 !important;
    font-size: 0.5rem !important;
    line-height: 0 !important;
}
/* 모바일 최적화 */
@media (max-width: 768px) {
  .block-container { padding: 1rem 1rem !important; }
  html, body, [class*="css"], .stApp, .main, .block-container {
    font-size: 16px !important;
  }

  /* Streamlit columns가 모바일에서 wrap(세로쌓임) 되는 걸 방지 */
  div[data-testid="stHorizontalBlock"] {
    flex-wrap: nowrap !important;
    gap: 0.5rem !important;
  }

  /* column이 너무 좁아지며 깨지는 것 방지 */
  div[data-testid="column"] {
    min-width: 0 !important;
  }

  /* 삭제 버튼 터치 영역/가독성 */
  button[key*="del_"] {
    font-size: 0.9rem !important;
    width: 2.0rem !important;
    height: 2.0rem !important;
    line-height: 1 !important;
  }
}

</style>
""", unsafe_allow_html=True)


# 
# 환율
# 
CURRENCY_SYMBOLS = {
    "USD": "$", "EUR": "€", "GBP": "£", "JPY": "¥",
    "CNY": "¥", "AUD": "A$", "CAD": "C$", "SGD": "S$",
    "HKD": "HK$", "THB": "฿", "VND": "₫", "KRW": "₩",
}
FALLBACK = {
    "USD": 0.000745, "EUR": 0.000685, "GBP": 0.000590, "JPY": 0.1120,
    "CNY": 0.005410, "AUD": 0.001150, "CAD": 0.001010, "SGD": 0.001005,
    "HKD": 0.005820, "THB": 0.026800, "VND": 18.9, "KRW": 1.0,
}

@st.cache_data(ttl=3600)
def get_rate(currency: str) -> float:
    if currency == "KRW":
        return 1.0
    try:
        r = requests.get("https://api.exchangerate-api.com/v4/latest/KRW", timeout=5)
        return r.json()["rates"].get(currency, FALLBACK.get(currency, 0.001))
    except:
        return FALLBACK.get(currency, 0.001)
    supabase = create_client(
    st.secrets["SUPABASE_URL"],
    st.secrets["SUPABASE_KEY"]
)


# 
# 세션 초기화
# 
def default_items():
    return {
        "pre_wedding": [
            {"label": "Invitations",             "krw": 415_000,   "note": "", "input_cur": "KRW"},
            {"label": "Wedding Dress / Attire",  "krw": 1_050_000, "note": "", "input_cur": "KRW"},
            {"label": "Wedding / Event Planner", "krw": 0,         "note": "", "input_cur": "KRW"},
            {"label": "Rehearsal Dinner",        "krw": 280_000,   "note": "", "input_cur": "KRW"},
            {"label": "Engagement Ring",         "krw": 0,         "note": "", "input_cur": "KRW"},
            {"label": "Bridal Shower",           "krw": 0,         "note": "", "input_cur": "KRW"},
        ],
        "wedding_day": [
            {"label": "Photographer",            "krw": 940_000,   "note": "", "input_cur": "KRW"},
            {"label": "Videographer",            "krw": 0,         "note": "", "input_cur": "KRW"},
            {"label": "Hair & Makeup",           "krw": 400_000,   "note": "", "input_cur": "KRW"},
            {"label": "Reception DJ",            "krw": 800_000,   "note": "", "input_cur": "KRW"},
            {"label": "Catering (per person)",   "krw": 80_000,    "note": "", "input_cur": "KRW"},
            {"label": "Favors",                  "krw": 2_150_000, "note": "", "input_cur": "KRW"},
            {"label": "Florist",                 "krw": 1_210_000, "note": "", "input_cur": "KRW"},
            {"label": "Transportation",          "krw": 0,         "note": "", "input_cur": "KRW"},
            {"label": "Venue",                   "krw": 1_480_000, "note": "", "input_cur": "KRW"},
            {"label": "Reception Band",          "krw": 0,         "note": "", "input_cur": "KRW"},
            {"label": "Wedding Cake",            "krw": 400_000,   "note": "", "input_cur": "KRW"},
            {"label": "Other",                   "krw": 800_000,   "note": "", "input_cur": "KRW"},
        ],
    }

if "budget_data"   not in st.session_state: st.session_state.budget_data   = default_items()
if "target_krw"    not in st.session_state: st.session_state.target_krw    = 18_800_000
if "guests"        not in st.session_state: st.session_state.guests         = 80
if "currency"      not in st.session_state: st.session_state.currency       = "USD"
if "note_editing"  not in st.session_state: st.session_state.note_editing   = {}


# 
# 헬퍼
# 
def krw_to_main(krw_val):
    return krw_val * get_rate(st.session_state.currency)

def to_krw(val, currency):
    if currency == "KRW":
        return float(val)
    r = get_rate(currency)
    return float(val) / r if r else 0.0

def from_krw(krw_val, currency):
    if currency == "KRW":
        return float(krw_val)
    return float(krw_val) * get_rate(currency)

def fmt(val, currency=None):
    cur = currency or st.session_state.currency
    sym = CURRENCY_SYMBOLS.get(cur, "")
    # 소수점 불필요한 통화
    no_decimal = ["JPY", "KRW", "VND", "HKD", "THB"]
    if cur in no_decimal or abs(val) >= 10000:
        return f"{sym} {val:,.0f}"
    return f"{sym} {val:,.2f}"


# 
# 헤더
# 
st.markdown("<h1>💍 Wedding Cost Calculator</h1>", unsafe_allow_html=True)
st.markdown("<p style='color:#ffffff;font-weight:300;margin-top:-0.4rem;margin-bottom:1.5rem;'>Plan smart. Spend wisely</p>", unsafe_allow_html=True)


# 
# 설정 행
# 
st.markdown("---")
col_save, col_load, col_name = st.columns([1, 1, 1])

with col_name:
    save_name = st.text_input("Save Name", placeholder="e.g. Dobbie's Wedding Budget")

with col_save:
    st.write("")
    st.write("")
    if st.button("💾 Save"):
        if save_name.strip():
            supabase.table("budgets").upsert({
                "name": save_name,
                "data": {
                    "budget_data": st.session_state.budget_data,
                    "target_krw": st.session_state.target_krw,
                    "guests": st.session_state.guests,
                    "currency": st.session_state.currency,
                }
            }).execute()
            st.success("saved!")
        else:
            st.warning("Please enter a svae name")

with col_load:
    st.write("")
    st.write("")
    if st.button("📂 Load"):
        if save_name.strip():
            result = supabase.table("budgets").select("*").eq("name", save_name).execute()
            if result.data:
                saved = result.data[0]["data"]
                st.session_state.budget_data = saved["budget_data"]
                st.session_state.target_krw  = saved["target_krw"]
                st.session_state.guests      = saved["guests"]
                st.session_state.currency    = saved["currency"]
                st.rerun()
            else:
                st.warning("No daved data found with that name.")
        else:
            st.warning("Please enter a name to load.")
st.markdown("---")
s1, s2, s3 = st.columns([2, 2, 2])

with s1:
    main_cur = st.selectbox(
        "💱 Selected Currency",
        list(CURRENCY_SYMBOLS.keys()),
        index=list(CURRENCY_SYMBOLS.keys()).index(st.session_state.currency)
    )
    st.session_state.currency = main_cur

with s2:
    # Target budget은 display currency 기준
    main_sym = CURRENCY_SYMBOLS.get(main_cur, "")
    target_in_main = krw_to_main(st.session_state.target_krw)
    new_target = st.number_input(
        f"🎯 Target Budget ({main_sym} {main_cur})",
        min_value=0.0,
        value=float(round(target_in_main, 2)),
        step=100.0
    )
    st.session_state.target_krw = to_krw(new_target, main_cur)

with s3:
    guests_input = st.number_input("👥 Guests", min_value=1, value=st.session_state.guests, step=1, key="guests_widget")
    st.session_state.guests = int(guests_input)

# 환율 안내
main_rate = get_rate(main_cur)
if main_cur != "KRW" and main_rate:
    st.caption(f"📡 Live Rate: {main_sym}1 {main_cur} = ₩{1/main_rate:,.1f} KRW")
else:
    st.caption(f"📡 Live Rate: ₩1 KRW = {main_sym}{main_rate:.6f} {main_cur}")

st.divider()


# 
# 메인 레이아웃
# 
left_col, right_col = st.columns([3, 2], gap="large")

with left_col:

    def render_section(section_key, emoji, title):
        data = st.session_state.budget_data[section_key]
        st.markdown(f"<div class='section-title'>{emoji}&nbsp; {title}</div>", unsafe_allow_html=True)

        pairs = [data[i:i+2] for i in range(0, len(data), 2)]
        for pair in pairs:
            cols = st.columns(2, gap="medium")
            for col, item in zip(cols, pair):
                idx = data.index(item)
                nk = f"{section_key}_{idx}"

                with col:
                    # 항목명 + 삭제 추가
                    c_title, c_del = st.columns([5, 1], vertical_alignment="center")
                    c_title.markdown(f"<div class='item-label'>{item['label']}</div>", unsafe_allow_html=True)
                    with c_del:
                        if st.button("x", key=f"del_{nk}"):
                            data.pop(idx)
                            st.rerun()

                    # 입력 통화 선택 + 금액 입력 (한 줄)
                    ca, cb = st.columns([1.3, 2])
                    with ca:
                        item_cur = st.selectbox(
                            "Currency", list(CURRENCY_SYMBOLS.keys()),
                            index=list(CURRENCY_SYMBOLS.keys()).index(item.get("input_cur", "KRW")),
                            key=f"cur_{nk}",
                            label_visibility="collapsed"
                        )
                        item["input_cur"] = item_cur

                    with cb:
                        cur_sym = CURRENCY_SYMBOLS.get(item_cur, "")
                        current_val = float(round(from_krw(item["krw"], item_cur), 2))
                        new_val = st.number_input(
                            cur_sym, min_value=0.0, value=current_val, step=10.0,
                            key=f"val_{nk}", label_visibility="collapsed"
                        )
                        item["krw"] = to_krw(new_val, item_cur)

                    # Main currency로 환산 표시
                    converted = krw_to_main(item["krw"])
                    st.markdown(
                        f"<div class='converted-amount'>= {fmt(converted)}</div>",
                        unsafe_allow_html=True
                    )

                    # 메모 입력 / 표시
                    is_editing = st.session_state.note_editing.get(nk, False)
                    if is_editing:
                        new_note = st.text_input(
                            "메모", value=item["note"], key=f"note_input_{nk}",
                            placeholder="메모 입력 후 Enter...",
                            label_visibility="collapsed"
                        )
                        # text_input은 Enter 치면 값이 확정됨
                        if new_note != item["note"]:
                            item["note"] = new_note
                        # 메모가 입력되면 편집 종료 (값이 있으면 닫기 버튼 표시)
                        if st.button("✓", key=f"note_done_{nk}"):
                            st.session_state.note_editing[nk] = False
                            st.rerun()
                    else:
                        if item["note"]:
                            # 메모 텍스트 표시 + 클릭해서 편집
                            st.markdown(f"<div class='note-display'>📝 {item['note']}</div>", unsafe_allow_html=True)
                            if st.button("✏️", key=f"note_edit_{nk}"):
                                st.session_state.note_editing[nk] = True
                                st.rerun()
                        else:
                            st.markdown("<div class='note-btn'>", unsafe_allow_html=True)
                            if st.button("+ 📝", key=f"note_add_{nk}"):
                                st.session_state.note_editing[nk] = True
                                st.rerun()
                            st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        with st.expander(f"＋ Add {title} Expense"):
            new_label   = st.text_input("Item", key=f"nl_{section_key}")
            add_cur     = st.selectbox("Currency", list(CURRENCY_SYMBOLS.keys()), key=f"nc_{section_key}")
            new_val_add = st.number_input(f"Cost", min_value=0.0, value=0.0, step=10.0, key=f"nv_{section_key}")
            if st.button("Add", key=f"ab_{section_key}"):
                if new_label.strip():
                    st.session_state.budget_data[section_key].append({
                        "label":     new_label.strip(),
                        "krw":       to_krw(new_val_add, add_cur),
                        "note":      "",
                        "input_cur": add_cur,
                    })
                    st.rerun()
        st.markdown("<br>", unsafe_allow_html=True)

    render_section("pre_wedding", "🤍", "Pre-Wedding")
    render_section("wedding_day", "🎊", "Wedding Day")


# 
# 오른쪽 요약 패널
# 
with right_col:
    all_items   = st.session_state.budget_data["pre_wedding"] + st.session_state.budget_data["wedding_day"]
    total_krw   = sum(i["krw"] for i in all_items)
    total_main  = krw_to_main(total_krw)
    target_main = krw_to_main(st.session_state.target_krw)
    remaining   = target_main - total_main
    progress    = min(total_krw / st.session_state.target_krw, 1.0) if st.session_state.target_krw > 0 else 0.0
    per_guest = total_main / st.session_state.guests if st.session_state.guests > 0 else 0.0
    on_track    = remaining >= 0

    st.markdown("<div style='font-size:1.2rem;font-weight:400;color:#ffffff;margin-bottom:1rem;'>🧮 Add It Up</div>", unsafe_allow_html=True)

    st.metric("TOTAL PLANNED", fmt(total_main))
    st.metric("YOUR BUDGET",   fmt(target_main))
    st.metric("REMAINING",     fmt(abs(remaining)))

    # On Track 배지
    badge_bg    = "#0d2318" if on_track else "#2e0d14"
    badge_color = "#3ecf8e" if on_track else "#e8547a"
    badge_text  = "✅ On Track" if on_track else "⚠️ Over Budget"
    st.markdown(f"""
    <div style='display:flex;gap:0.6rem;margin:0.8rem 0;'>
        <div style='background:{badge_bg};border:1px solid {badge_color};border-radius:8px;
                    padding:0.5rem 1rem;font-size:0.85rem;color:{badge_color};flex:1;
                    font-weight:300;'>
            {badge_text}
        </div>
    </div>
    """, unsafe_allow_html=True)

    g1, g2 = st.columns(2)
    g1.metric("COST / GUEST", fmt(per_guest))
    g2.metric("GUESTS",       str(st.session_state.guests))

    st.markdown("<br>", unsafe_allow_html=True)
    st.progress(progress)
    st.caption(f"Budget Usage: {progress*100:.1f}%")
    st.divider()

    # Budget Breakdown
    st.markdown("<div style='font-size:0.7rem;text-transform:uppercase;letter-spacing:0.1em;color:#ffffff;font-weight:300;margin-bottom:0.6rem;'>Top Expenses</div>", unsafe_allow_html=True)

    pre_total = sum(i["krw"] for i in st.session_state.budget_data["pre_wedding"])
    wed_total = sum(i["krw"] for i in st.session_state.budget_data["wedding_day"])
    
    labels = ["Pre-Wedding", "Wedding Day"]
    values = [krw_to_main(pre_total), krw_to_main(wed_total)]
    colors = ["#e8547a", "#f4a261"]
    fig = go.Figure(go.Pie(
    labels=labels,
    values=values,
    marker=dict(colors=colors, line=dict(color="#000000", width=2)),
    textinfo="label+percent",
    textfont=dict(color="#ffffff", size=18),
    hole=0.4,  # 도넛 모양, 없애려면 0으로
    insidetextorientation="horizontal"
    ))

    fig.update_layout(
    paper_bgcolor="#000000",
    plot_bgcolor="#000000",
    margin=dict(t=10, b=10, l=10, r=10),
    showlegend=False,
    font=dict(color="#ffffff"),
    height=400,
    )

    st.plotly_chart(fig, use_container_width=True)

    # Top Expenses
    st.markdown("<div style='font-size:0.7rem;text-transform:uppercase;letter-spacing:0.1em;color:#ffffff;font-weight:300;margin-bottom:0.6rem;'>Top Expenses</div>", unsafe_allow_html=True)
    top5 = sorted(all_items, key=lambda x: x["krw"], reverse=True)[:5]
    for item in top5:
        if item["krw"] == 0:
            continue
        pct = item["krw"] / total_krw * 100 if total_krw > 0 else 0
        st.markdown(f"""
        <div style='display:flex;justify-content:space-between;font-size:0.84rem;
                    margin-bottom:0.45rem;font-weight:300;color:#ffffff;'>
            <span>{item["label"]}</span>
            <span>{fmt(krw_to_main(item["krw"]))}
                <span style='color:#555;font-size:0.74rem;'> ({pct:.0f}%)</span>
            </span>
        </div>
        """, unsafe_allow_html=True)