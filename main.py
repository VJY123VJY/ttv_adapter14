import json
import uuid
from adapter import execute_pipeline

if __name__ == "__main__":
    prompt = "A highly detailed, cinematic shot of a realistic, epic-scale scene of the Kurukshetra battlefield from the Mahabharata."
    execution_id = "exec_" + str(uuid.uuid4())
    token = "ENF_TOKEN_4455"
    
    print(f"--- Running Execution Pipeline ---")
    print(f"Mode: hybrid")
    print(f"Prompt: {prompt}")
    
    # Run the Hybrid Execution
    result = execute_pipeline(execution_id, prompt, token, mode="hybrid")
    
    print("\n--- Execution Output ---")
    print(json.dumps(result, indent=2))
    print("\nLogs written to rl_feedback.log and dataset written to hybrid_dataset.jsonl")
