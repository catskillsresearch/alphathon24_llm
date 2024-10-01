# region imports
from AlgorithmImports import *
# endregion

from chronos import ChronosPipeline, ChronosConfig
import torch

def chronos_model():
    torch.use_deterministic_algorithms(False)
    # Load the ChronosPipeline model.
    pipeline = ChronosPipeline.from_pretrained(
        "amazon/chronos-t5-tiny",
        device_map="cuda" if torch.cuda.is_available() else "cpu",
        torch_dtype=torch.bfloat16)
    return lambda sample: float(pipeline.predict([torch.tensor(sample)],1).mean())
