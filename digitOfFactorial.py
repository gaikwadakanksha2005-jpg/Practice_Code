class Solution:
    def digitsInFactorial(self, n):
        if n <= 1:
            return 1
        
        fact = 1
        for i in range(2, n+1):
            fact *= i
        
        return len(str(fact))
    n=int(input("Enter a Number:"))
    print(digitsInFactorial(n))