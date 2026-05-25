import os
from config import MAX_CHARS


def get_file_content(working_directory: str, file_path: str) -> str:

    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_working_dir, file_path))
        if os.path.commonpath([abs_working_dir, target_dir]) != abs_working_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_dir):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        # return f'Success: "{file_path}" is within the working directory'
    except Exception as e:
        return f"Error: {e}"

    with open(target_dir, 'r') as f:
        file_content = f.read(MAX_CHARS)
        if f.read(1):
            file_content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return file_content


print(get_file_content("calculator", "lorem.txt"))
