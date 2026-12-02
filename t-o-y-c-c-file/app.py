import streamlit as st

st.set_page_config(page_title="Long Thanh Air Cargo Control", page_icon="✈️", layout="wide", initial_sidebar_state="expanded")
st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
:root{--navy:#10243a;--blue:#1479bd;--pale:#edf5fb;--orange:#eb8b36}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif;color:var(--navy)}
h1,h2,h3{font-family:'Manrope',sans-serif;letter-spacing:-.03em}
.block-container{padding-top:2rem;max-width:1440px}
[data-testid="stMetric"]{background:#fff;border:1px solid #e7edf2;padding:18px 20px;border-radius:14px;box-shadow:0 4px 16px #1735520a}
[data-testid="stMetricLabel"]{color:#60758a}
.hero{padding:28px 32px;border-radius:18px;background:linear-gradient(115deg,#10243a,#174b72);color:white;margin-bottom:22px}
.hero h1{color:white;margin:4px 0 8px}.hero p{color:#d8e8f5;margin:0}
.eyebrow{font-size:11px;letter-spacing:.15em;text-transform:uppercase;color:#73c1f5;font-weight:700}
.sim-note{padding:10px 14px;border-radius:10px;background:#fff5e9;border-left:4px solid var(--orange);color:#714718;font-size:13px}
div[data-testid="stSidebar"]{background:#f6f9fc}
</style>""", unsafe_allow_html=True)
st.sidebar.markdown("### ✈ LONG THANH\n**AIR CARGO CONTROL**")
st.sidebar.caption("Hệ thống mô phỏng học tập E‑Logistics")
st.sidebar.markdown("---")
st.sidebar.info("Dữ liệu thị trường có nguồn trích dẫn. Lô hàng, chuyến bay và thông số vận hành đều là dữ liệu mô phỏng.")
st.markdown('<div class="hero"><div class="eyebrow">Air cargo management & operational optimization</div><h1>LONG THANH AIR CARGO CONTROL</h1><p>Trung tâm mô phỏng quản lý, gom hàng, phân bổ chuyến bay và vận hành nhà ga hàng hóa.</p></div>', unsafe_allow_html=True)
st.subheader("Bắt đầu khám phá")
st.write("Chọn một khu vực trong thanh điều hướng để xem dữ liệu thị trường hoặc chạy các thuật toán logistics tương tác.")
c1,c2,c3=st.columns(3)
for col,icon,title,desc in [(c1,"📊","Dữ liệu có nguồn","Khám phá thống kê vận chuyển hàng hóa hàng không Việt Nam."),(c2,"🧮","Thuật toán vận hành","Chạy FFD, tối ưu MILP và mô phỏng sự kiện rời rạc."),(c3,"🔬","Thử nghiệm kịch bản","Điều chỉnh tải hàng, năng lực và nguồn lực để so sánh kết quả.")]:
    with col:
        st.markdown(f"### {icon} {title}")
        st.write(desc)
st.markdown('<div class="sim-note">Bản demo học tập độc lập, không phải hệ thống chính thức của Cảng hàng không quốc tế Long Thành; không kết nối WebCargo, Vietnam Airlines hoặc ACV.</div>',unsafe_allow_html=True)
