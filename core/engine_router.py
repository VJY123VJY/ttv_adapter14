class EngineRouter:
    """
    Engine Router integrates the multi-engine system.
    Routes composition output to one or both engines.
    """
    def __init__(self, external_engine, internal_engine):
        self.external_engine = external_engine
        self.internal_engine = internal_engine

    def route(self, composition_output: dict, mode: str = "hybrid") -> dict:
        """
        Mode can be 'external', 'internal', or 'hybrid'.
        """
        results = {
            "execution_id": composition_output["execution_id"],
            "mode": mode,
            "outputs": {}
        }
        
        if mode in ["external", "hybrid"]:
            results["outputs"]["external"] = self.external_engine.generate(composition_output)
            
        if mode in ["internal", "hybrid"]:
            results["outputs"]["internal"] = self.internal_engine.generate(composition_output)

        return results
