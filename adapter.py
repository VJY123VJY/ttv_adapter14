from core.composition_layer import CompositionLayer
from core.engine_router import EngineRouter
from engines.external_engine import ExternalEngine
from engines.internal_engine import BHIVGenV2Engine
from core.dataset_logger import DatasetLogger
import sys

def execute_pipeline(execution_id: str, prompt: str, token: str, mode: str = "hybrid") -> dict:
    
    input_data = {
        "execution_id": execution_id,
        "prompt": prompt,
        "enforcement_token": token
    }
    
    # 1. Adapter validation layer to composition layer
    comp_layer = CompositionLayer()
    composition_output = comp_layer.process(input_data)
    
    # 2. Routing to engines
    router = EngineRouter(ExternalEngine(), BHIVGenV2Engine())
    engine_results = router.route(composition_output, mode=mode)
    
    # 3. Dataset extension and RL Safe logging
    logger = DatasetLogger()
    logger.log_execution(input_data, composition_output, engine_results)
    
    return engine_results
