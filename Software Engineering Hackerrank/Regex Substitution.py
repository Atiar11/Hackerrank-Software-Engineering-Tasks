#https://www.hackerrank.com/challenges/re-sub-regex-substitution/problem
# Enter your code here. Read input from STDIN. Print output to STDOUT
import re

s = int(input())

for i in range(s):
    pattern1 = re.compile(r'(?<= )(&&)(?= )')
    pattern2 = re.compile(r'(?<= )(\|\|)(?= )')
    print(pattern2.sub('or', pattern1.sub('and', input())))