class ModelRegistry:
    _models = {}

    @classmethod
    def get(cls, key, loader):
        if key not in cls._models:
            cls._models[key] = loader()
        return cls._models[key]

    @classmethod
    def clear(cls):
        cls._models.clear()

