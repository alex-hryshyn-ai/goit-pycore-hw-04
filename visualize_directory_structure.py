import sys
from colorama import Fore, Style
from pathlib import Path

# Visualize directory structure with colored output
def visualize_directory_structure(directory_path, prefix=""):
    try:
        # Get all items in the directory and sort them (directories first, then files)
        items = sorted(directory_path.iterdir(), key=lambda x: (x.is_file(), x.name))
        
        # Filter out hidden files and .git directory
        items = [item for item in items if not item.name.startswith('.')]
        
        for index, item in enumerate(items):
            # Determine if this is the last item
            is_last = index == len(items) - 1
            
            # Create tree structure characters
            connector = "┗ " if is_last else "┣ "
            
            if item.is_dir():
                # Print directory in blue color
                print(f"{prefix}{connector}{Fore.BLUE}📂 {item.name}{Style.RESET_ALL}")
                
                # Recursively process subdirectory
                extension = "   " if is_last else "┃  "
                visualize_directory_structure(item, prefix + extension)
            else:
                # Print file in green color
                print(f"{prefix}{connector}{Fore.GREEN}📜 {item.name}{Style.RESET_ALL}")
                
    except PermissionError:
        print(f"{prefix}{Fore.RED}[Permission Denied]{Style.RESET_ALL}")


def main():
    # Check if directory path was provided as command-line argument
    if len(sys.argv) < 2:
        print(f"{Fore.RED}Error: Please provide a directory path as an argument.{Style.RESET_ALL}")
        print(f"Usage: python {sys.argv[0]} /path/to/directory")
        sys.exit(1)
    
    # Get the directory path from command-line argument
    directory_path = Path(sys.argv[1])
    
    # Validate the path
    if not directory_path.exists():
        print(f"{Fore.RED}Error: The path '{directory_path}' does not exist.{Style.RESET_ALL}")
        sys.exit(1)
    
    if not directory_path.is_dir():
        print(f"{Fore.RED}Error: The path '{directory_path}' is not a directory.{Style.RESET_ALL}")
        sys.exit(1)
    
    # Print the root directory
    print(f"{Fore.CYAN}📦 {directory_path.absolute()}{Style.RESET_ALL}")
    
    # Visualize the directory structure
    visualize_directory_structure(directory_path)


if __name__ == "__main__":
    main()