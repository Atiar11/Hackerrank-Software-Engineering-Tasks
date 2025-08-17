--https://www.hackerrank.com/challenges/placements/problem
SELECT s.name
FROM students s
INNER JOIN friends f
ON s.id = f.id
INNER JOIN packages p_student
ON s.id = p_student.id
INNER JOIN packages p_friend
ON f.friend_id = p_friend.id
WHERE 
1 = 1
AND p_student.salary < p_friend.salary
ORDER BY p_friend.salary;