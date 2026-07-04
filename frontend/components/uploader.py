import os
import tempfile

import streamlit as st

from frontend.services.upload_service import UploadService


service = UploadService()


def upload_component():

    uploaded_file = st.file_uploader(

        "Choose Contract",

        type=[

            "pdf",

            "docx",

            "txt",

        ],

    )

    if uploaded_file is None:

        return None

    st.success(

        uploaded_file.name

    )

    st.write(

        f"Size : {round(uploaded_file.size/1024,2)} KB"

    )

    st.write(

        uploaded_file.type

    )

    return uploaded_file
def upload_and_process(

    uploaded_file,

):

    progress = st.progress(

        0,

    )

    with tempfile.NamedTemporaryFile(

        delete=False,

        suffix=os.path.splitext(

            uploaded_file.name

        )[1],

    ) as temp_file:

        temp_file.write(

            uploaded_file.getbuffer()

        )

        temp_path = temp_file.name

    progress.progress(

        25,

    )

    result = service.upload_pdf(

        temp_path,

    )

    progress.progress(

        60,

    )

    if not result.get(

        "success",

        False,

    ):

        os.remove(

            temp_path,

        )

        progress.empty()

        st.error(

            result.get(

                "error",

                "Upload failed.",

            )

        )

        return None

    contract_id = result.get(

        "contract_id",

    )

    progress.progress(

        80,

    )
    pipeline = service.run_pipeline(

        contract_id,

    )

    progress.progress(

        100,

    )

    if os.path.exists(

        temp_path,

    ):

        os.remove(

            temp_path,

        )

    progress.empty()

    if pipeline.get(

        "success",

        False,

    ):

        st.success(

            "Contract uploaded and processed successfully."

        )

    else:

        st.warning(

            "Contract uploaded, but pipeline execution failed."

        )

    with st.expander(

        "Upload Response",

        expanded=False,

    ):

        st.json(

            result,

        )

    with st.expander(

        "Pipeline Response",

        expanded=False,

    ):

        st.json(

            pipeline,

        )

    return {

        "success": pipeline.get(

            "success",

            False,

        ),

        "contract_id": contract_id,

        "upload": result,

        "pipeline": pipeline,

    }