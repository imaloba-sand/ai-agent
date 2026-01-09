from functions.write_file import write_file


def main():
    """Test the write_file function with various scenarios."""

    # Test 1: Overwrite existing lorem.txt file
    print('write_file("calculator", "lorem.txt", "wait, this isn\'t lorem ipsum"):')
    result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print("Result:")
    print(f"    {result}")
    print()

    # Test 2: Write to new file in pkg subdirectory
    print('write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"):')
    result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print("Result:")
    print(f"    {result}")
    print()

    # Test 3: Try to write outside working directory (should fail)
    print('write_file("calculator", "/tmp/temp.txt", "this should not be allowed"):')
    result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print("Result:")
    print(f"    {result}")


if __name__ == "__main__":
    main()