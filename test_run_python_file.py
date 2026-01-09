from functions.run_python_file import run_python_file


def main():
    """Test the run_python_file function with various scenarios."""
    
    # Test 1: Run calculator main.py without arguments (should show usage)
    print('run_python_file("calculator", "main.py"):')
    result = run_python_file("calculator", "main.py")
    print("Result:")
    print(result)
    print()
    
    # Test 2: Run calculator with arguments
    print('run_python_file("calculator", "main.py", ["3 + 5"]):')
    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print("Result:")
    print(result)
    print()
    
    # Test 3: Run calculator tests
    print('run_python_file("calculator", "tests.py"):')
    result = run_python_file("calculator", "tests.py")
    print("Result:")
    print(result)
    print()
    
    # Test 4: Try to run file outside working directory (should fail)
    print('run_python_file("calculator", "../main.py"):')
    result = run_python_file("calculator", "../main.py")
    print("Result:")
    print(f"    {result}")
    print()
    
    # Test 5: Try to run non-existent file (should fail)
    print('run_python_file("calculator", "nonexistent.py"):')
    result = run_python_file("calculator", "nonexistent.py")
    print("Result:")
    print(f"    {result}")
    print()
    
    # Test 6: Try to run non-Python file (should fail)
    print('run_python_file("calculator", "lorem.txt"):')
    result = run_python_file("calculator", "lorem.txt")
    print("Result:")
    print(f"    {result}")


if __name__ == "__main__":
    main()