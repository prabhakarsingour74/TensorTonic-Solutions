import numpy as np
from numpy.linalg import norm

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    pass
    x=np.array(a)
    y=np.array(b)

    if norm(x)*norm(y)==0:
        return 0.0
    else:
        result=np.dot(x,y)/(norm(x)*norm(y))

    return float(result)