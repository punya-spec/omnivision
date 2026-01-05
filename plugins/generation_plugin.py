import streamlit as st
from core.plugin import Plugin
from core.model_registry import ModelRegistry
from modules.generation import GenerationModule
from io import BytesIO

class GenerationPlugin(Plugin):
    name = "Generation"

    def render(self):
        st.header("🎨 Image Generation")

        prompt = st.text_area("Prompt")
        steps = st.slider("Steps", 10, 50, 25)

        if st.button("Generate"):
            gen = ModelRegistry.get("generator", GenerationModule)
            img = gen.generate(prompt, steps)

            st.image(img, use_column_width=True)

            buf = BytesIO()
            img.save(buf, format="PNG")
            st.download_button("Download", buf.getvalue(), "image.png")
