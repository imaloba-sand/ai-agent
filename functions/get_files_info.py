import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    """
    Get information about files and directories in a specified directory.

    Args:
        working_directory: The base directory that limits the scope of operations
        directory: The target directory to list (relative to working_directory)

    Returns:
        String representation of directory contents or error message
    """
    try:
        # Get absolute path of working directory
        working_dir_abs = os.path.abspath(working_directory)

        # Construct and normalize the target directory path
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

        # Validate that target directory is within working directory
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        # Check if target path is actually a directory
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        # List directory contents
        items = os.listdir(target_dir)

        # Build result string
        result_lines = []
        for item in items:
            item_path = os.path.join(target_dir, item)
            is_dir = os.path.isdir(item_path)
            file_size = os.path.getsize(item_path)

            result_lines.append(f"- {item}: file_size={file_size} bytes, is_dir={is_dir}")

        return "\n".join(result_lines)

    except Exception as e:
        return f"Error: {str(e)}"


# Function declaration schema for LLM
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)