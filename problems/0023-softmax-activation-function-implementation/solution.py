import torch
import torch.nn.functional as F

def softmax(scores: list[float]) -> list[float]:
    """
    Compute the softmax activation function using PyTorch's built-in API.
    Input:
      - scores: list of floats (logits)
    Returns:
      - list of floats representing the softmax probabilities.
    """
    # Your implementation here
    if not scores:
        return []
    s = torch.tensor(scores, dtype=torch.float64)
    s = s - s.max()
    exp_s = torch.exp(s)
    exp_sum = exp_s.sum()
    return (exp_s/exp_sum).tolist()
