class ExternalEngine:
    """
    Mock for Pika AI external engine.
    Must remain unaffected.
    """
    def generate(self, composition_output: dict) -> dict:
        return {"status": "success", "engine": "external_pika", "url": "https://api.external.com/video_render_5224.mp4"}
