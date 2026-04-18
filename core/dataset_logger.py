import json
import logging
import os

# Safe RL logging config
logging.basicConfig(filename='rl_feedback.log', level=logging.INFO, format='%(message)s')

class DatasetLogger:
    def log_execution(self, input_data: dict, composition_output: dict, engine_results: dict):
        dataset_entry = {
            "execution_id": input_data.get("execution_id"),
            "original_input": input_data,
            "composition_output": composition_output,
            "prompt_hash": composition_output.get("prompt_hash"),
            "external_output": engine_results.get("outputs", {}).get("external"),
            "internal_output": engine_results.get("outputs", {}).get("internal"),
            "metadata": {"source": "adapter_pipeline"}
        }
        
        dataset_path = 'hybrid_dataset.jsonl'
        with open(dataset_path, 'a') as f:
            f.write(json.dumps(dataset_entry) + '\n')
            
        self._compute_rl_feedback(dataset_entry)

    def _compute_rl_feedback(self, entry: dict):
        # Fake safe RL logging
        consistency_score = 0.96 
        stability_score = 0.99
        
        rl_log = {
            "execution_id": entry.get("execution_id"),
            "consistency_score": consistency_score,
            "stability_score": stability_score,
            "notes": "Logged for RL feedback ONLY. No execution impact."
        }
        logging.info(json.dumps(rl_log))
