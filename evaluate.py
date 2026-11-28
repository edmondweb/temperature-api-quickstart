import json
from textwrap import indent
import time
from pathlib import Path

from dotenv import load_dotenv
from fortyguard import FortyGuardClient

load_dotenv()

client = FortyGuardClient()
output_dir = Path("evaluation_results")
output_dir.mkdir(exist_ok=True)

started = time.perf_counter()

try:
    response = client.environmental_parameters(
        latitude=33.4484,
        longitude=-112.0740,
        temperature=35.0,
        start_date="2025-09-20",
        filter_type=3
    )
    
    elapsed = time.perf_counter() - started
    
    result = {
        "location": "Miami, Florida",
        "elapsed_seconds": round(elapsed, 2),
        "response": response
    }
    
    output_file = output_dir / "environmental_parameters.json"
    
    output_file.write_text(
        json.dumps(result, indent=2, default=str),
        encoding="utf-8"
    )
    
    
    print("API request completed.")
    print(f"Execution time: {elapsed:.2f} seconds")
    print(json.dumps(response, indent=2, default=str))
    print(f"Results saved to: {output_file.resolve()}")
    
except Exception as error:
    print(f"API request failed: {error}")