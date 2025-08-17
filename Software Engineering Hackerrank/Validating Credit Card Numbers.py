#https://www.hackerrank.com/challenges/validating-credit-card-number/problem
# Enter your code here. Read input from STDIN. Print output to STDOUT
import re

valid_card = r"^[456]\d{3}(-\d{4}){3}$|^[456]\d{15}$"
no_repeats = r"(\d)(-?\1){3}"

for i in range(int(input())):
    card = input()
    print(f'{"Valid" if (re.match(valid_card, card) and not re.search(no_repeats, card)) else "Invalid"}')