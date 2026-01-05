import streamlit as st
from core.plugin import Plugin
from core.model_registry import ModelRegistry
from modules.understanding import UnderstandingModule
from PIL import Image, ImageDraw

class UnderstandingPlugin(Plugin):
    name = "Understanding"

    def render(self):
        st.header("🧠 Understanding")

        file = st.file_uploader("Upload image", type=["jpg", "png"])
        if not file:
            return

        image = Image.open(file).convert("RGB")
        st.image(image, width=400)

        module = ModelRegistry.get("vision", UnderstandingModule)

        if st.button("Classify"):
            results = module.classify(image)
            for r in results:
                st.write(f"{r['label']} — {round(r['score']*100,2)}%")

        if st.button("Detect Objects"):
            results = module.detect(image)
            draw = ImageDraw.Draw(image)

            for r in results:
                box = r["box"]
                draw.rectangle(
                    [box["xmin"], box["ymin"], box["xmax"], box["ymax"]],
                    outline="red", width=3
                )
                draw.text((box["xmin"], box["ymin"]), r["label"], fill="red")

            st.image(image, use_column_width=True)
