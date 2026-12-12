import io

import streamlit as st
from PIL import Image

from modules.steganography import (
    encode_image,
    decode_image,
    get_image_mode
)

from modules.ocr import extract_text


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="StegoNex | Image Security",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: #0B1120;
        color: #E5EDF7;
    }

    [data-testid="stSidebar"] {
        background: #101A2C;
        border-right: 1px solid #26364D;
    }

    .brand {
        font-size: 32px;
        font-weight: 800;
        letter-spacing: 2px;
        color: #53D9E8;
        margin-bottom: 0;
    }

    .tagline {
        color: #8FA7C1;
        font-size: 12px;
        letter-spacing: 2px;
        margin-top: 3px;
    }

    .hero {
        background: linear-gradient(135deg, #14263C, #102E40);
        border: 1px solid #25465C;
        padding: 35px;
        border-radius: 18px;
        margin: 15px 0 25px 0;
    }

    .hero h1 {
        color: #FFFFFF;
        font-size: 36px;
        font-weight: 800;
        margin-bottom: 10px;
    }

    .hero p {
        color: #B5C9DC;
        font-size: 15px;
    }

    .feature-card {
        background: #142136;
        border: 1px solid #263A54;
        border-radius: 14px;
        padding: 22px;
        min-height: 150px;
        margin-bottom: 12px;
    }

    .feature-icon {
        font-size: 28px;
        margin-bottom: 12px;
    }

    .feature-title {
        color: #53D9E8;
        font-size: 18px;
        font-weight: 700;
        margin-bottom: 7px;
    }

    .feature-description {
        color: #A9BBD0;
        font-size: 13px;
        line-height: 1.6;
    }

    .section-label {
        color: #53D9E8;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 2px;
    }

    .stButton > button {
        background: linear-gradient(90deg, #087F91, #12A9B5);
        color: white;
        border: none;
        border-radius: 9px;
        font-weight: 700;
        min-height: 44px;
    }

    .stButton > button:hover {
        background: #16BAC5;
        color: white;
        border: none;
    }

    .stDownloadButton > button {
        background: #142F43;
        color: #53D9E8;
        border: 1px solid #28748A;
        border-radius: 9px;
        font-weight: 600;
    }

    div[data-testid="stMetric"] {
        background: #142136;
        border: 1px solid #263A54;
        padding: 18px;
        border-radius: 12px;
    }

    div[data-testid="stMetricLabel"] {
        color: #9FB5CB;
    }

    div[data-testid="stMetricValue"] {
        color: #53D9E8;
    }

    .stTextInput input,
    .stTextArea textarea {
        background: #111D30;
        color: #FFFFFF;
        border: 1px solid #344963;
        border-radius: 8px;
    }

    .footer {
        color: #71869D;
        font-size: 12px;
        text-align: center;
        padding: 25px 0 10px 0;
    }

    hr {
        border-color: #263A54;
    }
</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown(
        '<div class="brand">🔐 StegoNex</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="tagline">HIDE. ENCRYPT. REVEAL.</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.caption("MAIN MENU")

    menu = st.radio(
        "Navigation",
        ["Home", "Encode", "Decode", "OCR", "About"],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("**SYSTEM INFORMATION**")
    st.caption("Steganography Engine: LSB")
    st.caption("Encryption: AES-256-GCM")
    st.caption("OCR Engine: Tesseract")

    st.divider()

    st.caption("StegoNex © 2026")


# ==========================================
# HEADER
# ==========================================

st.markdown(
    '<div class="brand">StegoNex</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="tagline">'
    'SECURE IMAGE INTELLIGENCE PLATFORM'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# ==========================================
# HOME
# ==========================================

if menu == "Home":

    st.markdown("""
    <div class="hero">
        <div class="section-label">IMAGE SECURITY PLATFORM</div>
        <h1>Protect Your Secret Messages.</h1>
        <p>
            Hide secret information inside images, encrypt sensitive
            messages, and extract visible text using OCR technology.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Core Features", "03")

    with col2:
        st.metric("Encryption", "AES-256")

    with col3:
        st.metric("Steganography", "LSB")

    st.write("")
    st.markdown("### Explore StegoNex")
    st.caption("Pilih fitur yang ingin kamu gunakan.")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🔐</div>
            <div class="feature-title">Encode Message</div>
            <div class="feature-description">
                Sembunyikan pesan rahasia di dalam gambar.
                Gunakan password untuk mengenkripsi pesan
                atau kosongkan password untuk Encode tanpa enkripsi.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">📝</div>
            <div class="feature-title">OCR Recognition</div>
            <div class="feature-description">
                Ekstrak tulisan yang terlihat pada gambar
                menggunakan Optical Character Recognition.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🔎</div>
            <div class="feature-title">Decode Message</div>
            <div class="feature-description">
                Ekstrak pesan tersembunyi dari gambar.
                Sistem mendeteksi secara otomatis apakah
                password diperlukan.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🛡️</div>
            <div class="feature-title">Data Protection</div>
            <div class="feature-description">
                AES-256-GCM melindungi isi pesan ketika
                pengguna memilih menggunakan password.
            </div>
        </div>
        """, unsafe_allow_html=True)


# ==========================================
# ENCODE
# ==========================================

elif menu == "Encode":

    st.title("🔐 Encode Secret Message")

    st.caption(
        "Sisipkan pesan rahasia ke dalam gambar menggunakan metode LSB."
    )

    st.info(
        "Password bersifat opsional. Jika diisi, pesan dienkripsi "
        "menggunakan AES-256-GCM. Jika dikosongkan, pesan tidak dienkripsi."
    )

    uploaded_file = st.file_uploader(
        "Upload Cover Image",
        type=["png", "jpg", "jpeg"],
        key="encode_upload"
    )

    if uploaded_file:

        try:
            image = Image.open(uploaded_file).convert("RGB")

            left, right = st.columns([1.1, 1])

            with left:
                st.image(
                    image,
                    caption="Cover Image",
                    use_container_width=True
                )

                st.caption(
                    f"Resolusi: {image.width} × {image.height} pixels"
                )

            with right:

                st.markdown("### Message Configuration")

                message = st.text_area(
                    "Secret Message",
                    placeholder="Tuliskan pesan rahasia di sini...",
                    height=160,
                    key="encode_message"
                )

                password = st.text_input(
                    "Encryption Password (Optional)",
                    type="password",
                    help="Kosongkan jika tidak ingin mengenkripsi pesan."
                )

                confirm_password = ""

                if password:
                    confirm_password = st.text_input(
                        "Confirm Password",
                        type="password"
                    )

                if password:
                    st.success("Mode enkripsi AES-256-GCM aktif.")
                else:
                    st.warning("Mode tanpa enkripsi aktif.")

                if st.button(
                    "🔐 Encode Message",
                    type="primary",
                    use_container_width=True
                ):

                    if not message:
                        st.error("Pesan wajib diisi.")

                    elif password and password != confirm_password:
                        st.error("Konfirmasi password tidak cocok.")

                    else:
                        try:
                            stego_image = encode_image(
                                image,
                                message,
                                password=password.strip() or None
                            )

                            buffer = io.BytesIO()
                            stego_image.save(buffer, format="PNG")

                            st.session_state["encoded_image"] = (
                                buffer.getvalue()
                            )

                            st.session_state["encoded_mode"] = (
                                "AES-256-GCM"
                                if password.strip()
                                else "Tanpa enkripsi"
                            )

                            st.success("Pesan berhasil disisipkan!")

                        except Exception as error:
                            st.error(str(error))

            if "encoded_image" in st.session_state:
                st.divider()
                st.markdown("### Encode Result")

                st.success(
                    "Mode: " + st.session_state["encoded_mode"]
                )

                result_image = Image.open(
                    io.BytesIO(st.session_state["encoded_image"])
                )

                st.image(
                    result_image,
                    caption="Stego Image",
                    width=450
                )

                st.download_button(
                    "⬇️ Download Stego Image",
                    data=st.session_state["encoded_image"],
                    file_name="stegonex_output.png",
                    mime="image/png",
                    use_container_width=True
                )

        except Exception as error:
            st.error(f"Gagal membuka gambar: {error}")


# ==========================================
# DECODE
# ==========================================

elif menu == "Decode":

    st.title("🔎 Decode Secret Message")

    st.caption(
        "Ekstrak pesan tersembunyi dari gambar StegoNex."
    )

    uploaded_file = st.file_uploader(
        "Upload Stego Image",
        type=["png"],
        key="decode_upload"
    )

    if uploaded_file:

        try:
            image = Image.open(uploaded_file).convert("RGB")

            col1, col2 = st.columns([1, 1])

            with col1:
                st.image(
                    image,
                    caption="Uploaded Stego Image",
                    use_container_width=True
                )

            with col2:

                mode = get_image_mode(image)

                if mode == "password":
                    st.warning(
                        "Gambar ini menggunakan enkripsi. "
                        "Password diperlukan."
                    )

                    password = st.text_input(
                        "Decryption Password",
                        type="password",
                        key="decode_password"
                    )

                else:
                    st.success(
                        "Gambar ini tidak menggunakan password."
                    )
                    password = None

                if st.button(
                    "🔓 Decode Message",
                    type="primary",
                    use_container_width=True
                ):

                    if mode == "password" and not password:
                        st.error("Masukkan password terlebih dahulu.")

                    else:
                        try:
                            message = decode_image(
                                image,
                                password=password
                            )

                            st.session_state["decoded_message"] = message

                            st.success("Pesan berhasil ditemukan!")

                        except Exception as error:
                            st.error(str(error))

            if "decoded_message" in st.session_state:
                st.divider()
                st.markdown("### Extracted Message")

                st.text_area(
                    "Secret Message",
                    value=st.session_state["decoded_message"],
                    height=180
                )

        except Exception as error:
            st.error(str(error))


# ==========================================
# OCR
# ==========================================

elif menu == "OCR":

    st.title("📝 Optical Character Recognition")

    st.caption(
        "Ekstrak teks yang terlihat dari gambar menggunakan Tesseract OCR."
    )

    uploaded_file = st.file_uploader(
        "Upload Image",
        type=["png", "jpg", "jpeg"],
        key="ocr_upload"
    )

    language = st.selectbox(
        "OCR Language",
        options=["ind+eng", "ind", "eng"],
        format_func=lambda x: {
            "ind+eng": "Indonesia + English",
            "ind": "Indonesia",
            "eng": "English"
        }[x]
    )

    if uploaded_file:

        try:
            image = Image.open(uploaded_file)

            col1, col2 = st.columns(2)

            with col1:
                st.image(
                    image,
                    caption="OCR Input Image",
                    use_container_width=True
                )

            with col2:
                st.markdown("### Recognition Settings")

                st.write("Selected language:")
                st.info(language)

                if st.button(
                    "📝 Extract Text",
                    type="primary",
                    use_container_width=True
                ):

                    try:
                        result = extract_text(
                            image,
                            language
                        )

                        st.session_state["ocr_result"] = result

                        if result:
                            st.success("OCR berhasil dijalankan!")
                        else:
                            st.warning("Tidak ditemukan teks pada gambar.")

                    except Exception as error:
                        st.error(str(error))

            if "ocr_result" in st.session_state:
                st.divider()
                st.markdown("### Extracted Text")

                result = st.session_state["ocr_result"]

                st.text_area(
                    "Recognition Result",
                    value=result,
                    height=220
                )

                if result:
                    st.download_button(
                        "⬇️ Download TXT",
                        data=result.encode("utf-8"),
                        file_name="stegonex_ocr.txt",
                        mime="text/plain"
                    )

        except Exception as error:
            st.error(f"Gagal memproses gambar: {error}")


# ==========================================
# ABOUT
# ==========================================

elif menu == "About":

    st.title("About StegoNex")

    st.markdown("""
    <div class="hero">
        <div class="section-label">ABOUT THE PROJECT</div>
        <h1>StegoNex</h1>
        <p>
            A modern platform for image steganography,
            cryptography, and optical character recognition.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Technologies")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        - **Python** — Main programming language.
        - **Streamlit** — Web application framework.
        - **Pillow** — Image processing.
        - **NumPy** — Image data manipulation.
        """)

    with col2:
        st.markdown("""
        - **AES-256-GCM** — Message encryption.
        - **PBKDF2-HMAC-SHA256** — Key derivation.
        - **LSB** — Image steganography.
        - **Tesseract OCR** — Text recognition.
        """)

    st.divider()

    st.markdown("### How StegoNex Works")

    st.markdown("""
    **1. Encode**

    Pesan disisipkan ke dalam gambar menggunakan teknik LSB.
    Enkripsi AES-256-GCM digunakan jika pengguna mengisi password.

    **2. Decode**

    Pesan tersembunyi diekstrak dari gambar.
    Sistem mendeteksi apakah password diperlukan.

    **3. OCR**

    Sistem membaca teks yang terlihat pada gambar
    menggunakan Tesseract OCR.
    """)

    st.warning(
        "Mode tanpa password tidak mengenkripsi isi pesan. "
        "Metode LSB juga bukan perlindungan terhadap steganalisis."
    )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    '<div class="footer">'
    'StegoNex | Hide. Encrypt. Reveal. | Image Security Platform'
    '</div>',
    unsafe_allow_html=True
)
