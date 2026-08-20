import time
import random

class LatencyTuner:
    def __init__(self, latency_target_ms, min_quantization, max_quantization):
        self.latency_target_ms = latency_target_ms
        self.min_quantization = min_quantization
        self.max_quantization = max_quantization
        self.current_quantization = max_quantization
        self.last_inference_time = 0

    def set_quantization(self, quantization_level):
        # In a real system, this would interact with the inference framework
        # to set the model's quantization level.
        # For this simulation, we just store it.
        self.current_quantization = max(self.min_quantization, min(self.max_quantization, quantization_level))
        print(f"Quantization level set to: {self.current_quantization}")

    def run_inference(self, model):
        # Simulate inference with varying latency based on quantization and load
        start_time = time.time()
        
        # Simulate work based on quantization level
        # Lower quantization (higher number) means faster but less accurate
        # Higher quantization (lower number) means slower but more accurate
        simulated_work_factor = 1.0 / (self.current_quantization / self.max_quantization + 0.1) # Scale factor
        base_latency = 50 # ms
        
        # Add some randomness to simulate varying hardware load and model complexity
        random_factor = random.uniform(0.8, 1.2)
        simulated_latency_ms = base_latency * simulated_work_factor * random_factor
        
        time.sleep(simulated_latency_ms / 1000.0)
        end_time = time.time()
        self.last_inference_time = (end_time - start_time) * 1000 # in ms
        
        # Simulate returning some result
        return f"Inference result (quantization: {self.current_quantization})"

    def monitor_and_adjust(self):
        if self.last_inference_time == 0:
            # No inference yet, do nothing or set to default
            return

        print(f"Last inference latency: {self.last_inference_time:.2f} ms, Target: {self.latency_target_ms} ms")

        if self.last_inference_time > self.latency_target_ms * 1.1: # If significantly over target
            # Need to speed up, decrease quantization level (increase number)
            new_quantization = self.current_quantization + (self.max_quantization - self.min_quantization) * 0.1
            self.set_quantization(new_quantization)
        elif self.last_inference_time < self.latency_target_ms * 0.9: # If significantly under target
            # Can afford to be more accurate, increase quantization level (decrease number)
            new_quantization = self.current_quantization - (self.max_quantization - self.min_quantization) * 0.1
            self.set_quantization(new_quantization)
        else:
            # Within acceptable range, no change needed
            print("Latency within target range. No adjustment needed.")

