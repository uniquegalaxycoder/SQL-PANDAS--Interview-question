""" Q: Write a SQL query to find the employee who is in the same department with the same salary

    Write a SQL query to find the employees who have the same salary and are in the same department.
"""

  
CREATE TABLE emp_salary (
    emp_id INT,
    name VARCHAR(20),
    salary INT,
    dept_id INT
);

INSERT INTO emp_salary (emp_id, name, salary, dept_id) VALUES
(101, 'sohan',  3000, 11),
(104, 'cat',    3000, 11),
(108, 'kamal',  8000, 11),
(105, 'suresh', 4000, 12),
(109, 'mahesh', 7000, 12),
(102, 'rohan',  4000, 12),
(103, 'mohan',  5000, 13);

select * from emp_salary ;



select 
  distinct a1.emp_id,
  a1.name,
  a1.salary,
  a1.dept_id
from emp_salary as a1 
join emp_salary as a2 
on a1.dept_id = a2.dept_id and a1.salary = a2.salary 
where a1.emp_id <> a2.emp_id;



