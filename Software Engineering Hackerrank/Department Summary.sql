SELECT department.name, COUNT(employee.id) AS numberOfEmployees
FROM department
LEFT JOIN employee ON department.id = employee.dept_id
GROUP BY department.name
ORDER BY numberOFEmployees DESC, department.name ASC