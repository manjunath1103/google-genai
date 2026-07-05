import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))

        is_valid_path = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs

        if not is_valid_path:
            raise Exception(f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')
        
        if not os.path.isfile(target_file):
            raise Exception(f'Error: "{file_path}" does not exist or is not a regular file')

        if not target_file.endswith(".py"):
            raise Exception(f'Error: "{file_path}" is not a Python file')
        
        command = ["python", target_file]
        if args and len(args) > 0:
            command.extend(args)

        response = subprocess.run(command, capture_output=True, text=True, timeout=30)

        result = ""

        if response.returncode != 0:
            result += "Process exited with code X"
        
        if not response.stdout and response.stderr:
            result += "No output produced"

        if response.stdout:
            result += f"STDOUT: {response.stdout}"

        if response.stderr:
            result += f"STDERR: {response.stderr}"

        return result
    except Exception as e:
        return f"Error: executing Python file: {e}" 