#https://www.hackerrank.com/challenges/ginorts/problem
# Enter your code here. Read input from STDIN. Print output to STDOUT
import re

s = input()
l = sorted(re.findall('[a-z]', s)) + sorted(re.findall('[A-Z]', s)) + sorted(re.findall('[13579]', s)) + sorted(re.findall('[24680]', s))

print(''.join(l))