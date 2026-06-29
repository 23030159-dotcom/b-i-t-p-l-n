import streamlit as st

# Cấu hình trang
st.set_page_config(page_title="Thẩm Định Vay Doanh Nghiệp", layout="wide")

st.title("🏢 Ứng dụng Thẩm định Cho vay Doanh nghiệp")
st.markdown("Hệ thống đánh giá năng lực tài chính và ra quyết định tín dụng doanh nghiệp dựa trên Lợi nhuận, ROA, ROE và TSĐB.")

st.divider()

# Chia 2 cột giao diện
col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Thông tin Tài chính Doanh nghiệp")
    LNST = st.number_input("Lợi nhuận sau thuế năm gần nhất (Triệu VND)", value=2000.0, step=100.0)
    ROA = st.number_input("Chỉ số ROA - Tỷ suất sinh lời trên tài sản (%)", value=5.0, step=0.1)
    ROE = st.number_input("Chỉ số ROE - Tỷ suất sinh lời trên vốn chủ sở hữu (%)", value=15.0, step=0.1)
    
    # Bổ sung xếp hạng tín dụng doanh nghiệp
    CIC_DN = st.selectbox(
        "Xếp hạng Tín dụng (CIC / Xếp hạng nội bộ)",
        [
            "Hạng A (Rất tốt, Rủi ro rất thấp)", 
            "Hạng B (Tốt, Rủi ro thấp)", 
            "Hạng C (Trung bình, Rủi ro vừa)", 
            "Hạng D (Rủi ro cao - Nợ xấu)"
        ]
    )

with col2:
    st.subheader("💰 Thông tin Khoản vay & TSĐB")
    STV = st.number_input("Số tiền đề nghị vay (Triệu VND)", min_value=1.0, value=5000.0, step=100.0)
    TGV = st.number_input("Thời gian vay (Năm)", min_value=0.5, value=3.0, step=0.5)
    LSV = st.number_input("Lãi suất cho vay (%/năm)", min_value=0.0, value=8.5, step=0.1)
    GTTSDB = st.number_input("Giá trị Tài sản đảm bảo (Triệu VND)", min_value=1.0, value=8000.0, step=100.0)

st.divider()

# Xử lý tính toán khi bấm nút
if st.button("🔍 XÉT DUYỆT KHOẢN VAY DOANH NGHIỆP", use_container_width=True):
    
    # 1. Tính toán nghĩa vụ nợ hàng năm (Gốc + Lãi dự kiến)
    goc_hang_nam = STV / TGV
    lai_hang_nam = STV * (LSV / 100)
    tong_no_hang_nam = goc_hang_nam + lai_hang_nam

    # 2. Tính Tỷ lệ bao phủ nợ (DSCR)
    # DSCR = Lợi nhuận / Nghĩa vụ nợ. Trị số > 1.2 là an toàn.
    if tong_no_hang_nam > 0:
        DSCR = LNST / tong_no_hang_nam
    else:
        DSCR = float('inf')

    # 3. Tính Tỷ lệ cấp tín dụng trên TSĐB (LTV)
    LTV = STV / GTTSDB

    # Hiển thị Chỉ số tài chính
    st.subheader("📈 Phân tích Chỉ số Tín dụng")
    col3, col4, col5 = st.columns(3)
    col3.metric(label="Tỷ lệ LTV", value=f"{LTV * 100:.2f}%", help="Mức tối đa thường là 70-80%")
    col4.metric(label="Chỉ số khả năng trả nợ (DSCR)", value=f"{DSCR:.2f}x", help="Bằng Lợi nhuận / Nghĩa vụ nợ hàng năm. Ngân hàng thường yêu cầu >= 1.2")
    col5.metric(label="Nghĩa vụ nợ hàng năm", value=f"{tong_no_hang_nam:,.0f} Tr")

    st.write("---")
    
    # 4. Lô-gic Xét Duyệt Ngân Hàng
    st.subheader("📝 Quyết định Phê duyệt từ Hệ thống:")

    if "Hạng D" in CIC_DN:
        st.error("❌ TỪ CHỐI: Doanh nghiệp có lịch sử tín dụng/xếp hạng rủi ro cao.")
    elif LNST <= 0:
        st.error("❌ TỪ CHỐI: Doanh nghiệp đang hoạt động thua lỗ (LNST <= 0). Không có nguồn tiền trả nợ.")
    elif LTV > 0.8: 
        # Giới hạn LTV cho doanh nghiệp thường khoảng 80% tuỳ loại tài sản
        st.warning(f"⚠️ TỪ CHỐI/YÊU CẦU THÊM TSĐB: Tỷ lệ LTV vượt mức cho phép ({LTV * 100:.2f}% > 80%). Tài sản bảo đảm không đủ điều kiện.")
    elif DSCR < 1.2:
        st.warning(f"⚠️ TỪ CHỐI/GIẢM HẠN MỨC: Hệ số khả năng bù đắp nợ DSCR thấp ({DSCR:.2f}x < 1.2x). Lợi nhuận không đủ an toàn để cover gốc và lãi hàng năm.")
    elif ROA < 3.0 or ROE < 8.0:
        st.info("⚠️ CẦN THẨM ĐỊNH THÊM: Doanh nghiệp có dòng tiền trả nợ, nhưng hiệu quả sinh lời (ROA/ROE) thấp so với trung bình ngành. Yêu cầu chuyên viên tín dụng đánh giá lại phương án kinh doanh.")
    else:
        st.success("✅ ĐỦ ĐIỀU KIỆN CẤP TÍN DỤNG: Doanh nghiệp có hiệu quả hoạt động tốt, khả năng trả nợ an toàn và TSĐB đầy đủ.")
