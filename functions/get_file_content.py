import os
from config import MAX_FILE_CHARS
from google.genai import types


def get_file_content(working_directory, file_path):
    """
    Get the content of a file within the specified working directory.

    Args:
        working_directory: The base directory that limits the scope of operations
        file_path: The path to the file (relative to working_directory)

    Returns:
        String content of the file or error message
    """
    try:
        # Get absolute path of working directory
        working_dir_abs = os.path.abspath(working_directory)

        # Construct and normalize the target file path
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # Validate that target file is within working directory
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

        if not valid_target_file:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        # Check if target path is actually a file
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        # Read file content with character limit
        with open(target_file, "r") as f:
            content = f.read(MAX_FILE_CHARS)

            # Check if file was truncated
            if f.read(1):
                content += f'\n[...File "{file_path}" truncated at {MAX_FILE_CHARS} characters]'

        return content

    except Exception as e:
        return f"Error: {str(e)}"


# Function declaration schema for LLM
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads and returns the content of a file within the working directory, with automatic truncation for large files",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read, relative to the working directory",
            ),
        },
        required=["file_path"],
    ),
)