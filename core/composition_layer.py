import hashlib

class CompositionLayer:
    """
    Deterministic Composition Layer (Shashank's Intelligence Reinstated)
    Takes validated structured input and produces an execution-ready structured video plan.
    SAME input MUST produce SAME output. No randomness, no external calls.
    """
    def __init__(self):
        pass

    def _hash_input(self, text_prompt: str) -> str:
        return hashlib.sha256(text_prompt.encode('utf-8')).hexdigest()

    def process(self, validated_input: dict) -> dict:
        """
        Input: {'execution_id': '...', 'prompt': '...', 'enforcement_token': '...'}
        Output: Execution-ready video plan.
        """
        prompt = validated_input.get("prompt", "")
        execution_id = validated_input.get("execution_id", "unknown")
        
        words = prompt.split()
        num_scenes = max(1, len(words) // 10)
        
        scenes = []
        for i in range(num_scenes):
            scene = {
                "scene_id": f"scene_{i+1}",
                "description": f"Scene {i+1} covering part of prompt: {' '.join(words[i*10:(i+1)*10])}",
                "shot_type": "wide" if i % 3 == 0 else "medium",
                "camera_movement": "pan_right" if i % 2 == 0 else "static",
                "duration_seconds": 3
            }
            scenes.append(scene)

        return {
            "execution_id": execution_id,
            "prompt_hash": self._hash_input(prompt),
            "video_plan": {
                "total_duration": num_scenes * 3,
                "scenes": scenes,
                "pacing": "moderate"
            },
            "composition_version": "1.0",
            "metadata": {"deterministic": True}
        }
