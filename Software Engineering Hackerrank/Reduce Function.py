#https://www.hackerrank.com/challenges/reduce-function/problem

from fractions import Fraction
from functools import reduce

def product(fracs):
    t = reduce(lambda fraction1,fraction2:fraction1* fraction2,fracs)
    return t.numerator, t.denominator

if __name__ == '__main__':