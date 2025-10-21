# Get cats info from file
def get_cats_info(path):
  cats = []
  try:
    # Open file and read lines
    with open(path, 'r') as file:
      for line in file:
        # Split line into id, name and age
        id, name, age = line.strip().split(',')
        # Add cat info to list
        cats.append({id, name, age})
    return cats
  except FileNotFoundError:
    print(f"File not found: {path}")
    return []
  except ValueError:
    print(f"Invalid cat information in file: {path}")
    return []

cats_info = get_cats_info("cats.txt")
print(cats_info)