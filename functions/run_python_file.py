import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=None):
    """
    Execute a Python file within the specified working directory.

    Args:
        working_directory: The base directory that limits the scope of operations
        file_path: The path to the Python file (relative to working_directory)
        args: Optional list of command-line arguments to pass to the script

    Returns:
        String output from the execution or error message
    """
    try:
        # Get absolute path of working directory
        working_dir_abs = os.path.abspath(working_directory)

        # Construct and normalize the target file path
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        # Validate that target file is within working directory
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        # Check if target path is actually a file
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        # Check if file is a Python file
        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'

        # Build command to execute
        command = ["python", target_file]

        # Add additional arguments if provided
        if args:
            command.extend(args)

        # Execute the Python file
        result = subprocess.run(
            command,
            cwd=working_dir_abs,
            capture_output=True,
            text=True,
            timeout=30
        )

        # Build output string
        output_parts = []

        # Include exit code if non-zero
        if result.returncode != 0:
            output_parts.append(f"Process exited with code {result.returncode}")

        # Include stdout if present
        if result.stdout:
            output_parts.append(f"STDOUT:\n{result.stdout}")

        # Include stderr if present
        if result.stderr:
            output_parts.append(f"STDERR:\n{result.stderr}")

        # If no output was produced
        if not result.stdout and not result.stderr:
            output_parts.append("No output produced")

        return "\n".join(output_parts)

    except Exception as e:
        return f"Error: executing Python file: {e}"


# Function declaration schema for LLM
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file within the working directory with optional command-line arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional list of command-line arguments to pass to the Python script",
                items=types.Schema(type=types.Type.STRING),
            ),
        },
        required=["file_path"],
    ),
)