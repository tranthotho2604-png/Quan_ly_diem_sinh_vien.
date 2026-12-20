import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
import pandas as pd
import matplotlib.pyplot as plt

data = {
  "Ho_ten": ["Phan Quốc Anh", "Phạm Thị Băng Băng", "Nguyễn Chí Cường", "Trần Quốc Dũng", "Cao Minh Đức", "Võ Gia Huy", "Lê Gia Linh", "Nguyễn Trúc Mai", "Dương Thị Yến Nhi", "Lý Thị Cẩm Thu"],
  "Diem_chuyen_can": [8.0, 7.0, 9.0, 6.0, 8.0, 4.0, 7.0, 5.0, 6.0, 9.0 ],
  "Diem_giua_ky": [9.5, 7.0, 8.5, 6.0, 7.0, 5.5, 8.5, 9.0, 7.5, 10.0 ],
  "Diem_cuoi_ky": [8.0, 7.5, 9.5, 6.5, 8.0, 9.0, 5.0, 8.5, 9.0, 6.5 ],
}
df = pd.DataFrame(data)
df["Tổng kết"] = (
0.20*df["Điểm chuyên cần"]+
0.30*df["Điểm giữa kỳ"]+
0.50*df["Điểm cuối kỳ"]
)
def Xếp_loại(diem):
    if diem >= 8.5:
     return "Giỏi"
    elif 7.0<= diem < 8.5:
     return " Khá"
    elif 5.0<= diem < 7.0:
     return " Trung Bình"
    else:
     return " Yếu"
df["Xếp loại"] = df["Tổng kết"].apply(Xếp_loại)
st.subheader("Bảng điểm sinh viên")
df_hien_thi = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Diem_chuyen_can": "Điểm chuyên cần",
    "Diem_giua_ky": "Điểm giữa kỳ",
    "Diem_cuoi_ky": "Điểm cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại",
})
st.dataframe(df_hien_thi, use_container_width=True, hide_index=True)
diem_tb = df["Tong_ket"].mean()
sv_cao = df.loc[df["Tong_ket"].idxmax()]
sv_thap = df.loc[df["Tong_ket"].idxmin()]
so_dat = int((df["Tong_ket"] >= 5.0).sum())

st.subheader("Thống kê lớp")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Điểm trung bình", f"{diem_tb:.2f}")
col2.metric("Cao nhất", f"{sv_cao['Ho_ten']} ({sv_cao['Tong_ket']})")
col3.metric("Thấp nhất", f"{sv_thap['Ho_ten']} ({sv_thap['Tong_ket']})")
col4.metric("Số sinh viên đạt", f"{so_dat}/{len(df)}")
st.subheader("Tra cứu chi tiết sinh viên")
ten_chon = st.selectbox("Chọn sinh viên", df["Ho_ten"].tolist())
sv_chon = df[df["Ho_ten"] == ten_chon].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Điểm chuyên cần", sv_chon["Diem_chuyen_can"])
c2.metric("Điểm giữa kỳ", sv_chon["Diem_giua_ky"])
c3.metric("Điểm cuối kỳ", sv_chon["Diem_cuoi_ky"])
c4.metric("Tổng kết", sv_chon["Tong_ket"])
c5.metric("Xếp loại", sv_chon["Xep_loai"])
st.subheader("Biểu đồ điểm tổng kết")
df_plot = df.sort_values("Ho_ten", ascending=False)
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.barh(df_plot["Ho_ten"], df_plot["Tong_ket"], color="#5B9BFA")
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Sinh viên")
ax.set_xlim(0, 10)
ax.grid(axis="x", linestyle="--", alpha=0.4)
st.pyplot(fig)
st.markdown(
    "<p style='font-size: 12px; color: gray; text-align: center; margin-top: 30px;'>"
    "Người tạo ứng dụng: Trần Thị Anh Thơ- MSSV: 082308009164"
    "</p>",
    unsafe_allow_html=True,
)
