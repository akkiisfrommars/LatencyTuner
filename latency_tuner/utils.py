import time

def simulate_model_loading(model_name):
    print(f"Simulating loading model: {model_name}...")
    time.sleep(1) # Simulate loading time
    print("Model loaded.")
    return f"loaded_{model_name}"

def get_current_time_ms():
    return int(time.time() * 1000)
