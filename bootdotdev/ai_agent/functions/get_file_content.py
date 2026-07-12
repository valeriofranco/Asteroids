import os
import io

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        print(f"Result for '{file_path}' directory:")
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        if not os.path.isfile(target_dir):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        MAX_CHARS = 10000
        with open(target_dir,"r") as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read()
    except Exception as e:
        print(f"Error encountered: {e}")
        return "Error"