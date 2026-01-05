from transformers import pipeline
import torch

class UnderstandingModule:
    def __init__(self):
        self.classifier = None
        self.detector = None

    def classify(self, image):
        if self.classifier is None:
            self.classifier = pipeline(
                "image-classification",
                model="google/vit-base-patch16-224",
                device=0 if torch.cuda.is_available() else -1,
                torch_dtype=torch.float16
            )
        return self.classifier(image)

    def detect(self, image):
        if self.detector is None:
            self.detector = pipeline(
                "object-detection",
                model="facebook/detr-resnet-50",
                device=0 if torch.cuda.is_available() else -1
            )
        return self.detector(image)
