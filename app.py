import streamlit as st

# MUST be first for multipage apps
st.set_page_config(
    page_title="Matrix Image Processing",
    page_icon="✨",
    layout="wide"
)

# Simple Elegant CSS
elegant_css = """
<style>
img {
    border-radius: 10px;
}
</style>
"""
st.markdown(elegant_css, unsafe_allow_html=True)

st.title("✨ Matrix Image Processing Web Application")

st.write("""
Selamat datang di aplikasi transformasi gambar berbasis **Mathematical Matrix**.

Aplikasi ini menyediakan fitur:
- ➤ Translation  
- ➤ Scaling  
- ➤ Rotation  
- ➤ Shearing  
- ➤ Reflection  
- ➤ Blur & Sharpen Filters

Silakan pilih menu di **Sidebar (kiri)** untuk mulai menggunakan aplikasi.
""")

st.success("Jika sidebar tidak muncul, pastikan file halaman berada di folder `pages/`.")
