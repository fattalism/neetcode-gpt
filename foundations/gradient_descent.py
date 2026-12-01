class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        minizer = init

        for _ in range(iterations):
            dy = 2 * minizer
            minizer = minizer - learning_rate * dy
        
        return round(minizer, 5)

        
