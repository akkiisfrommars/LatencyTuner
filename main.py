import time
from latency_tuner.core import LatencyTuner
from latency_tuner.utils import simulate_model_loading

def main():
    # Configuration
    TARGET_LATENCY_MS = 100
    MIN_QUANTIZATION = 4 # e.g., INT4
    MAX_QUANTIZATION = 16 # e.g., FP16 or a higher precision simulation
    INFERENCE_DURATION_SECONDS = 10
    
    print("Initializing Adaptive Inference Engine Latency Tuner...")
    tuner = LatencyTuner(TARGET_LATENCY_MS, MIN_QUANTIZATION, MAX_QUANTIZATION)
    
    # Simulate loading a model
    model = simulate_model_loading("resnet50")
    
    print(f"Starting inference for {INFERENCE_DURATION_SECONDS} seconds...")
    start_time = time.time()
    
    while time.time() - start_time < INFERENCE_DURATION_SECONDS:
        # Run inference
        result = tuner.run_inference(model)
        # print(f"Inference completed: {result}")
        
        # Monitor and adjust quantization
        tuner.monitor_and_adjust()
        
        # Small delay between inferences to simulate real-world scenarios
        time.sleep(0.1)
        
    print("Inference simulation finished.")

if __name__ == "__main__":
    main()
