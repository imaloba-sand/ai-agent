from functions.get_files_info import get_files_info


def main():
    """Test the get_files_info function with various scenarios."""

    # Test 1: List current directory in calculator
    print("get_files_info(\"calculator\", \".\"):")
    result = get_files_info("calculator", ".")
    print("Result for current directory:")
    for line in result.split('\n'):
        print(f"  {line}")
    print()

    # Test 2: List pkg directory
    print("get_files_info(\"calculator\", \"pkg\"):")
    result = get_files_info("calculator", "pkg")
    print("Result for 'pkg' directory:")
    for line in result.split('\n'):
        print(f"  {line}")
    print()

    # Test 3: Try to access /bin (should fail)
    print("get_files_info(\"calculator\", \"/bin\"):")
    result = get_files_info("calculator", "/bin")
    print("Result for '/bin' directory:")
    print(f"    {result}")
    print()

    # Test 4: Try to access parent directory (should fail)
    print("get_files_info(\"calculator\", \"../\"):")
    result = get_files_info("calculator", "../")
    print("Result for '../' directory:")
    print(f"    {result}")


if __name__ == "__main__":
    main()