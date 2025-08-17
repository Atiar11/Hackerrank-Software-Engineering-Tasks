if __name__ == '__main__':
    n = int(input())
    student_marks = {}
    for _ in range(n):
        name, *line = input().split()
        scores = list(map(float, line))
        student_marks[name] = scores
    query_name = input()
    
# extract the values into a list
query_scores = student_marks[query_name]

# sum the scores in the list
total_scores = sum(query_scores)

# convert the floats to decimals and average the scores
from decimal import Decimal
avg = Decimal(total_scores/3)

# Print the mean of the scores, correct to two decimals
print(round(avg,2))