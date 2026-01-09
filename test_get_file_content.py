from functions.get_file_content import get_file_content


def main():
    """Test the get_file_content function with various scenarios."""

    # Test 1: Lorem ipsum file (should be truncated)
    print("Testing lorem.txt (should be truncated):")
    result = get_file_content("calculator", "lorem.txt")
    print(f"Content length: {len(result)} characters")
    if "[...File" in result:
        print("✓ File was properly truncated")
        print(f"Last 100 characters: {result[-100:]}")
    else:
        print("✗ File was not truncated (may need more content)")
    print()

    # Test 2: Read main.py
    print("get_file_content(\"calculator\", \"main.py\"):")
    result = get_file_content("calculator", "main.py")
    print("Result:")
    print(result)
    print()

    # Test 3: Read calculator.py from pkg subdirectory
    print("get_file_content(\"calculator\", \"pkg/calculator.py\"):")
    result = get_file_content("calculator", "pkg/calculator.py")
    print("Result:")
    print(result)
    print()

    # Test 4: Try to access /bin/cat (should fail)
    print("get_file_content(\"calculator\", \"/bin/cat\"):")
    result = get_file_content("calculator", "/bin/cat")
    print("Result:")
    print(f"    {result}")
    print()

    # Test 5: Try to access non-existent file (should fail)
    print("get_file_content(\"calculator\", \"pkg/does_not_exist.py\"):")
    result = get_file_content("calculator", "pkg/does_not_exist.py")
    print("Result:")
    print(f"    {result}")


if __name__ == "__main__":
    main()