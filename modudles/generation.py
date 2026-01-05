import torch
from core.device import DeviceConfig

class GenerationModule:
    def __init__(self):
        self.device = DeviceConfig.get_device()
        self.pipeline = None

    def load(self):
        if self.pipeline is not None:
            return

        from diffusers import StableDiffusionPipeline

        dtype = torch.float16 if self.device == "cuda" else torch.float32

        self.pipeline = StableDiffusionPipeline.from_pretrained(
            "CompVis/stable-diffusion-v1-4",
            torch_dtype=dtype
        )

        self.pipeline.to(self.device)

        if self.device == "cuda":
            self.pipeline.enable_attention_slicing()
            self.pipeline.enable_vae_slicing()
            try:
                self.pipeline.enable_xformers_memory_efficient_attention()
            except:
                pass

    def generate(self, prompt, steps):
        self.load()

        with torch.autocast(self.device):
            image = self.pipeline(
                prompt,
                num_inference_steps=steps,
                height=512,
                width=512
            ).images[0]

        torch.cuda.empty_cache()
        return image
