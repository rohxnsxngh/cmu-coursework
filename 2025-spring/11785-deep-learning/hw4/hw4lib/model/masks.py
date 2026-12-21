import torch

''' 
Implement this function.

Specification:
- Function should create a padding mask that identifies padded positions in the input
- Mask should be a boolean tensor of shape (N, T) where:
  * N = batch size from padded_input
  * T = sequence length from padded_input
- True values indicate padding positions that should be masked
- False values indicate valid positions that should not be masked
- Padding is assumed to be on the right side of sequences
- Each sequence in the batch may have different valid lengths
- Mask should be on same device as input tensor
'''
def PadMask(padded_input, input_lengths):
    """ 
    Create a mask to identify non-padding positions. 
    Args:
        padded_input: The input tensor with padding, shape (N, T, ...) or (N, T).
        input_lengths: The actual lengths of each sequence before padding, shape (N,).
    Returns:
        A boolean mask tensor with shape (N, T), where: 
            - padding positions are marked with True 
            - non-padding positions are marked with False.
    """
    # Get batch size and sequence length
    if len(padded_input.shape) > 2:
        batch_size, seq_length = padded_input.shape[:2]
    else:
        batch_size, seq_length = padded_input.shape
    
    # Create a range tensor of sequence positions: (T,)
    positions = torch.arange(seq_length, device=padded_input.device)
    
    # Expand to shape (N, T) to compare with each sequence length
    positions = positions.expand(batch_size, seq_length)
    
    # Compare positions with lengths to create the mask
    # For each sequence i in the batch:
    #   - positions < lengths[i] are valid (False in the mask)
    #   - positions >= lengths[i] are padding (True in the mask)
    mask = positions >= input_lengths.unsqueeze(1)
    
    return mask

''' 
TODO: Implement this function.

Specification:
- Function should create a causal mask for self-attention
- Mask should be a boolean tensor of shape (T, T) where T is sequence length
- True values indicate positions that should not attend to each other
- False values indicate positions that can attend to each other
- Causal means each position can only attend to itself and previous positions
- Mask should be on same device as input tensor
- Mask should be upper triangular (excluding diagonal)
'''
def CausalMask(padded_input):
    """ 
    Create a mask to identify non-causal positions. 
    Args:
        padded_input: The input tensor with padding, shape (N, T, ...) or (N, T).
    
    Returns:
        A boolean mask tensor with shape (T, T), where: 
            - non-causal positions (don't attend to) are marked with True 
            - causal positions (can attend to) are marked with False.
    """
    # Get sequence length from input shape
    if len(padded_input.shape) > 2:
        seq_length = padded_input.shape[1]
    else:
        seq_length = padded_input.shape[1]
    
    # Create a square matrix of positions: (T, T)
    # where element (i, j) represents whether position i can attend to position j
    # In a causal mask, position i can only attend to positions j <= i
    
    # Create indices for rows and columns
    i = torch.arange(seq_length, device=padded_input.device)
    j = torch.arange(seq_length, device=padded_input.device)
    
    # Expand to create a grid of indices
    i = i[:, None]  # Shape: (T, 1)
    j = j[None, :]  # Shape: (1, T)
    
    # Create mask: position i cannot attend to position j if j > i
    # This creates an upper triangular matrix (excluding the diagonal)
    mask = j > i
    
    return mask

