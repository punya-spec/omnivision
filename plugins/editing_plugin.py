import streamlit as st
from core.plugin import Plugin
from modules.editing import EditingModule
from PIL import Image

class EditingPlugin(Plugin):
    name = "Editing"

    def render(self):
        st.header("🛠️ Editing")

        file = st.file_uploader("Upload image", type=["jpg", "png"])
        if not file:
            return

        image = Image.open(file).convert("RGB")

        b = st.slider("Brightness", 0.5, 2.0, 1.0)
        c = st.slider("Contrast", 0.5, 2.0, 1.0)
        s = st.slider("Sharpness", 0.0, 2.0, 1.0)
        g = st.checkbox("Grayscale")
        e = st.checkbox("Edges")

        out = EditingModule.adjust(image, b, c, s, g)
        if e:
            out = EditingModule.edges(out)

        st.image(out, use_column_width=True)
