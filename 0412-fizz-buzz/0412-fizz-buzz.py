class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
       
        toReturn = []
        for i in range(1, n + 1):
            if i % 3 == i % 5 == 0:
                toReturn.append("FizzBuzz")
            elif i % 3 == 0:
                toReturn.append("Fizz")
            elif i % 5 == 0:
                toReturn.append("Buzz")
            else:
                toReturn.append(f"{i}")
        return toReturn