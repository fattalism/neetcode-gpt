import numpy as np
from numpy.typing import NDArray


class Solution:

    def softmax(self, z: NDArray[np.float64]) -> NDArray[np.float64]:

        shifted = z - np.max(z)
        props = np.exp(shifted)
        return np.round(props/np.sum(props),4)
