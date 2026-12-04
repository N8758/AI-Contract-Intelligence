import os
import tempfile
from pathlib import Path

import streamlit as st

from frontend.services.auth_service import SupabaseAuthError, SupabaseAuthService
from frontend.services.upload_service import UploadService
from frontend.utils.config import setting

st.set_page_config(page_title="Upload Contract", page_icon="⬆️", layout="wide")
auth = SupabaseAuthService()
try:
    has_session = bool(auth.access_token())
except SupabaseAuthError:
    has_session = False

st.markdown('<div class="eyebrow">DOCUMENT INTAKE</div>', unsafe_allow_html=True)
st.title("Upload a contract")
st.caption("Add a source document to start contract analysis and review.")

if not has_session:
    st.warning("Your session is unavailable. Return to the sign-in page to continue.")
    st.stop()

max_file_size = int(setting("MAX_FILE_SIZE", "10485760"))
uploaded_file = st.file_uploader(
    "Choose a contract document",
    type=["pdf", "txt"],
    help="The current upload API accepts PDF and TXT. DOCX is not supported by the backend yet.",
)
st.caption("Supported by the current backend: PDF and TXT. DOCX parsing is not available.")

if uploaded_file is None:
    st.info("Drop a PDF or TXT file here, or browse to select one.")
    st.stop()

filename = Path(uploaded_file.name).name
extension = Path(filename).suffix.lower()
size = uploaded_file.size
file_col, validation_col = st.columns([1.2, 1])
with file_col:
    st.markdown("#### Selected file")
    st.write(f"**{filename}**")
    st.caption(f"{size / 1024:.1f} KB · {extension[1:].upper() or 'Unknown'}")
with validation_col:
    st.markdown("#### Validation")
    if size == 0:
        st.error("This file is empty.")
    elif size > max_file_size:
        st.error(f"File exceeds the {max_file_size / 1024 / 1024:.0f} MB upload limit.")
    elif extension == ".pdf" and not uploaded_file.getvalue().startswith(b"%PDF-"):
        st.error("The file extension is PDF, but its content is not a PDF.")
    elif extension == ".txt" and not uploaded_file.getvalue().strip():
        st.error("The text file is empty.")
    else:
        st.success("File type and size look valid.")

valid_file = (
    size > 0
    and size <= max_file_size
    and (
        (extension == ".pdf" and uploaded_file.getvalue().startswith(b"%PDF-"))
        or (extension == ".txt" and bool(uploaded_file.getvalue().strip()))
    )
)

if not valid_file:
    st.stop()

if st.button("Upload and analyze", type="primary", use_container_width=True):
    progress = st.progress(0, text="Preparing file...")
    temp_path = None
    try:
        suffix = ".txt" if extension == ".txt" else ".pdf"
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp_file:
            temp_file.write(uploaded_file.getvalue())
            temp_path = temp_file.name

        progress.progress(25, text="Uploading document...")
        with st.spinner("Saving document and creating its contract record..."):
            result = UploadService().upload_and_process(
                temp_path,
                original_filename=filename,
            )

        if not result.get("success"):
            progress.empty()
            st.error(result.get("error", "Upload failed."))
            st.stop()

        progress.progress(70, text="Running analysis and verification...")
        upload = result.get("upload", {})
        pipeline = result.get("pipeline", {})
        progress.progress(100, text="Processing finished.")
        st.success("The document was uploaded.")
        if pipeline.get("success"):
            st.success("Analysis and verification completed.")
        else:
            st.warning("The contract is saved, but analysis did not complete.")

        st.metric("Contract ID", upload.get("contract_id", "Unavailable"))
        if pipeline:
            st.subheader("Analysis results")
            st.json(pipeline)
        else:
            st.info("No analysis response was returned.")
    finally:
        progress.empty()
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
