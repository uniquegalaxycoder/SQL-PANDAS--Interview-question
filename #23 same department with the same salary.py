import pandas as pd  

"""
  Q. Write pandas logic to find the employee who's in the same department with the same salary
"""

employee = {
    'emp_id' : [101, 102, 103, 104, 105, 108, 109],
    'emp_name' : ['Sohan', 'Rohan', 'Mohan', 'Rajesh', 'Suresh', 'Mahesh', 'Ganesh'],
    'salary' : [3000, 4000, 5000, 3000, 4000, 8000, 7000],
    'dept_id' : [11, 12, 13, 11, 12, 11, 12]
}

emp_df = pd.DataFrame(employee).reset_index(drop=True)

print(emp_df)


prod_1 = pd.merge(
    left = emp_df,
    right = emp_df,
    on = ['dept_id', 'salary']
)

# filtring those employees whose department & salary are the same

prod_2 = prod_1[
    prod_1['emp_id_x'] != prod_1['emp_id_y']
    ]
# columns selection
prod_2 = prod_2[['emp_name_x','emp_name_y', 'salary', 'dept_id']].drop_duplicates()


print(prod_2)







