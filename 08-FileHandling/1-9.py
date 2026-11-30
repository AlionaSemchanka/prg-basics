###
# Prints employees employed in a specified position.
#

# Employee List
file_name = 'it_company.txt'

# Position
job_title = 'Software Engineer'
def read_from_file(name):
    with open(name) as file:
        for line in file_name:
            if job_title in file_name:
                print(job_title)