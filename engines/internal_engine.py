from bhiv_gen_v2.scene_to_representation import convert_to_renderable
from bhiv_gen_v2.frame_generator_interface import FrameGenerator
from bhiv_gen_v2.temporal_module import ensure_continuity
from bhiv_gen_v2.upscaling_module import upscale_frames
from bhiv_gen_v2.post_processing_module import apply_cinematic_effects

class BHIVGenV2Engine:
    def __init__(self):
        self.frame_gen = FrameGenerator()
        
    def generate(self, composition_output: dict) -> dict:
        video_plan = composition_output.get("video_plan", {})
        scenes = video_plan.get("scenes", [])
        
        final_video_data = []
        for scene in scenes:
            renderable = convert_to_renderable(scene)
            raw_frames = self.frame_gen.generate_frames(renderable)
            smooth_frames = ensure_continuity(raw_frames)
            upscaled = upscale_frames(smooth_frames)
            final_frames = apply_cinematic_effects(upscaled)
            final_video_data.append({"scene_id": scene.get("scene_id"), "frames": len(final_frames), "renderable_target": renderable.get("render_target")})
            
        return {"status": "success", "engine": "bhiv_gen_v2", "data": final_video_data}
