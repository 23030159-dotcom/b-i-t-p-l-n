import streamlit as st
import time

# 1. Cấu hình trang (Phải đặt ở dòng đầu tiên)
st.set_page_config(page_title="Hệ Thống Thẩm Định Doanh Nghiệp", page_icon="🏢", layout="wide")

# 2. Nhúng CSS tuỳ chỉnh để làm đẹp giao diện
st.markdown("""
    <style>
    /* Chỉnh màu nền và font chữ */
    .stApp {
        background-color: #f4f7f6;
    }
    
    /* Làm đẹp nút bấm Xét Duyệt */
    div.stButton > button:first-child {
        background-color: #0056b3;
        color: white;
        font-size: 18px;
        font-weight: bold;
        border-radius: 8px;
        height: 55px;
        border: none;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        transition: all 0.3s ease;
    }
    div.stButton > button:first-child:hover {
        background-color: #003d82;
        transform: translateY(-2px);
    }

    /* Làm đẹp các khối hiển thị Metric (Chỉ số) */
    div[data-testid="metric-container"] {
        background-color: #ffffff;
        border: 1px solid #e1e4e8;
        padding: 15px 20px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        border-left: 5px solid #0056b3;
    }
    </style>
""", unsafe_allow_html=True)

# 3. Phần Header
st.title("🏢 HỆ THỐNG THẨM ĐỊNH TÍN DỤNG DOANH NGHIỆP")
st.markdown("<p style='font-size: 18px; color: #555;'>Hệ thống đánh giá rủi ro, phân tích chỉ số tài chính và tự động ra quyết định phê duyệt.</p>", unsafe_allow_html=True)
st.divider()

# 4. Khu vực Nhập liệu (Sử dụng container có viền để tạo khối gọn gàng)
col1, col2 = st.columns(2)

with col1:
    with st.container(border=True):
        st.subheader("📊 1. Hồ sơ Tài chính Doanh nghiệp")
        LNST = st.number_input("Lợi nhuận sau thuế năm gần nhất (Triệu VND)", value=2000.0, step=100.0)
        
        # Nhóm ROA và ROE trên cùng 1 dòng cho tiết kiệm diện tích
        c1, c2 = st.columns(2)
        with c1:
            ROA = st.number_input("Chỉ số ROA (%)", value=5.0, step=0.1)
        with c2:
            ROE = st.number_input("Chỉ số ROE (%)", value=15.0, step=0.1)
            
        CIC_DN = st.selectbox(
            "Xếp hạng Tín dụng Nội bộ / CIC",
            [
                "Hạng A (Rất tốt, Rủi ro rất thấp)", 
                "Hạng B (Tốt, Rủi ro thấp)", 
                "Hạng C (Trung bình, Rủi ro vừa)", 
                "Hạng D (Rủi ro cao - Nợ xấu)"
            ]
        )

with col2:
    with st.container(border=True):
        st.subheader("💰 2. Phương án Vay vốn & TSĐB")
        STV = st.number_input("Số tiền đề nghị vay (Triệu VND)", min_value=1.0, value=5000.0, step=100.0)
        TGV = st.number_input("Thời gian vay (Năm)", min_value=0.5, value=3.0, step=0.5)
        LSV = st.number_input("Lãi suất cho vay (%/năm)", min_value=0.0, value=8.5, step=0.1)
        GTTSDB = st.number_input("Giá trị Tài sản đảm bảo (Triệu VND)", min_value=1.0, value=8000.0, step=100.0)

st.write("") # Tạo khoảng trắng

# 5. Xử lý tính toán với hiệu ứng UI
if st.button("🚀 BẮT ĐẦU PHÂN TÍCH & XÉT DUYỆT", use_container_width=True):
    
    # Hiệu ứng chờ tạo cảm giác chuyên nghiệp
    with st.spinner('Hệ thống đang trích xuất dữ liệu và chạy mô hình rủi ro...'):
        time.sleep(1.5) # Dừng 1.5 giây để tạo hiệu ứng
        
        # Tính toán
        goc_hang_nam = STV / TGV
        lai_hang_nam = STV * (LSV / 100)
        tong_no_hang_nam = goc_hang_nam + lai_hang_nam
        DSCR = LNST / tong_no_hang_nam if tong_no_hang_nam > 0 else float('inf')
        LTV = STV / GTTSDB

        st.divider()
        st.subheader("📈 KẾT QUẢ PHÂN TÍCH CHỈ SỐ")
        
        # Hiển thị các chỉ số với khối Card (đã được CSS ở trên)
        col3, col4, col5 = st.columns(3)
        col3.metric(label="Tỷ lệ cấp tín dụng (LTV)", value=f"{LTV * 100:.2f}%", delta="Mức an toàn: < 80%", delta_color="normal" if LTV <= 0.8 else "inverse")
        col4.metric(label="Hệ số trả nợ (DSCR)", value=f"{DSCR:.2f}x", delta="Mức an toàn: > 1.2x", delta_color="normal" if DSCR >= 1.2 else "inverse")
        col5.metric(label="Nghĩa vụ nợ hàng năm", value=f"{tong_no_hang_nam:,.0f} Tr")

        # Trực quan hoá thanh tiến trình cho LTV
        st.write("**Trạng thái Tài sản đảm bảo (LTV):**")
        ltv_progress = min(LTV, 1.0) # Đảm bảo thanh tiến trình không vượt quá 100%
        progress_bar = st.progress(0)
        for percent_complete in range(int(ltv_progress * 100)):
            time.sleep(0.01)
            progress_bar.progress(percent_complete + 1)
            
        st.write("---")
        
        # 6. Trả kết quả phê duyệt
        st.subheader("📋 QUYẾT ĐỊNH TỪ HỘI ĐỒNG TÍN DỤNG TỰ ĐỘNG:")

        if "Hạng D" in CIC_DN:
            st.error("#### ❌ TỪ CHỐI CẤP TÍN DỤNG\n**Lý do:** Doanh nghiệp có lịch sử tín dụng/xếp hạng rủi ro cao (Hạng D).")
        elif LNST <= 0:
            st.error("#### ❌ TỪ CHỐI CẤP TÍN DỤNG\n**Lý do:** Doanh nghiệp đang hoạt động thua lỗ (LNST <= 0). Không có nguồn tiền trả nợ.")
        elif LTV > 0.8: 
            st.warning(f"#### ⚠️ YÊU CẦU BỔ SUNG TÀI SẢN ĐẢM BẢO\n**Lý do:** Tỷ lệ LTV ({LTV * 100:.2f}%) vượt mức trần 80%. Rủi ro thanh lý tài sản cao.")
        elif DSCR < 1.2:
            st.warning(f"#### ⚠️ YÊU CẦU GIẢM HẠN MỨC HOẶC KÉO DÀI THỜI GIAN VAY\n**Lý do:** Hệ số bù đắp nợ DSCR ({DSCR:.2f}x) thấp hơn 1.2x. Dòng tiền hiện tại tạo áp lực trả nợ lớn.")
        elif ROA < 3.0 or ROE < 8.0:
            st.info("#### ⚠️ PHÊ DUYỆT CÓ ĐIỀU KIỆN\n**Lưu ý:** Đảm bảo khả năng trả nợ (DSCR an toàn) nhưng hiệu quả sinh lời (ROA/ROE) thấp. Yêu cầu chuyên viên kiểm soát chặt chẽ mục đích sử dụng vốn.")
        else:
            st.success("#### ✅ ĐỒNG Ý CẤP TÍN DỤNG\n**Đánh giá:** Hồ sơ xuất sắc. Doanh nghiệp có hiệu quả hoạt động tốt (ROA, ROE cao), khả năng trả nợ an toàn và TSĐB đầy đủ.")
            st.balloons() # Hiệu ứng bóng bay chúc mừng khi hồ sơ được duyệt
