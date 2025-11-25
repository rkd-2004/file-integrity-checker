
import streamlit as st
import hashlib
import os

st.set_page_config(page_title="SHA-256 File Integrity Checker", page_icon="🛡️", layout="centered")

def compute_hash(file_bytes, algo="sha256"):
    h = hashlib.new(algo)
    h.update(file_bytes)
    return h.hexdigest()

st.markdown(
    """
    <h1 style="text-align:center">🛡️ File Integrity Checker — SHA Family</h1>
    <p style="text-align:center;color:gray">Compute cryptographic hashes (SHA-256, SHA-1, SHA-512) for files and verify integrity.</p>
    """,
    unsafe_allow_html=True,
)

st.sidebar.header("Options")
algo = st.sidebar.selectbox("Hash algorithm", ["sha256", "sha1", "sha512"])
show_preview = st.sidebar.checkbox("Show file preview (text files only)", value=False)

st.markdown("### 1) Upload a file to compute its hash")
uploaded = st.file_uploader("Choose a file", type=None)

col1, col2 = st.columns(2)
with col1:
    st.markdown("#### Compute hash")
with col2:
    st.markdown("#### Verify / Compare")

if uploaded is not None:
    file_bytes = uploaded.read()
    file_name = uploaded.name
    file_size_kb = len(file_bytes)/1024
    st.write(f"**File:** {file_name} — {file_size_kb:.1f} KB")
    if show_preview:
        try:
            text = file_bytes.decode('utf-8')
            st.text_area("File preview (first 32 KB)", value=text[:32768], height=200)
        except Exception:
            st.info("Preview not available for binary files.")

    hash_val = compute_hash(file_bytes, algo=algo)
    st.markdown(f"**Computed {algo.upper()} hash:**")
    st.code(hash_val)

    if st.button("Copy hash to clipboard"):
        # Streamlit doesn't have clipboard API server-side; use browser JS
        st.write("Click the button below and press Ctrl+C to copy the hash:")
        st.code(hash_val)

    st.download_button("Download computed hash (txt)", data=hash_val, file_name=f"{file_name}.{algo}.txt")

    # Comparison area
    st.markdown("### Compare with expected hash")
    expected = st.text_input("Paste expected hash (hex)", "")
    if expected:
        if expected.strip().lower() == hash_val.lower():
            st.success("✅ MATCH — File is authentic and unmodified.")
        else:
            st.error("❌ MISMATCH — File may be corrupted or tampered with.")
    else:
        st.info("Enter an expected hash to verify.")

else:
    st.info("No file uploaded yet. Use the file uploader above.")

st.markdown("---")
st.markdown("### Quick sample")
st.markdown(
    "You can try the app with a sample file uploaded by you earlier. "
    "If you want to test the uploaded PDF from your session, use the link below to download it and then re-upload here."
)
# Link to the uploaded file in the notebook environment. The path will be transformed by the platform.
sample_path = "sandbox:/mnt/data/Applications_list-_BCS701[1].pdf"
st.markdown(f"[Download sample PDF]({sample_path})")

st.markdown("---")
st.markdown("**Notes:** This tool computes only file hashes. It does not fetch or verify hashes from external websites. For secure verification, obtain the expected hash from a trusted official source and compare here.")
