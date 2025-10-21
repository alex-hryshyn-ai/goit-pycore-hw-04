# Calculate total and average salary from file
def total_salary(path):
  # Average salary
  average = 0
  # Salaries values
  salaries = []
  try:
    # Open file and read lines
    with open(path, 'r') as file:
      # Read each line
      for line in file:
        # Split line into name and salary
        _, salary = line.strip().split(',')
        # Add salary to salaries list
        salaries.append(int(salary))
      # Calculate average salary
      average = sum(salaries) / len(salaries)
    # Calculate total salary
    total = sum(salaries)
    # Return total and average salary
    return (total, average)
  except FileNotFoundError:
    print(f"File not found: {path}")
    return (0, 0)
  except ValueError:
    print(f"Invalid salary value in file: {path}")
    return (0, 0)

total, average = total_salary("developers.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")