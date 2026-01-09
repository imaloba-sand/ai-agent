import os
from google.genai import types


def write_file(working_directory, file_path, content):
    """
    Write content to a file within the specified working directory.

    Args:
        working_directory: The base directory that limits the scope of operations
        file_path: The path to the file (relative to working_directory)
        content: The content to write to the file

    Returns:
        Success message or error string
    """
    try:
        # Get absolute path of working directory
        working_dir_abs = os.path.abspath(working_directory)

        # Construct and normalize the target file path
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # Validate that target file is within working directory
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

        if not valid_target_file:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        # Check if target path is a directory
        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        # Create parent directories if they don't exist
        parent_dir = os.path.dirname(target_file)
        if parent_dir:
            os.makedirs(parent_dir, exist_ok=True)

        # Write content to file
        with open(target_file, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {str(e)}"


# Function declaration schema for LLM
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes or overwrites content to a file within the working directory, creating parent directories if needed",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file",
            ),
        },
        required=["file_path", "content"],
    ),
)