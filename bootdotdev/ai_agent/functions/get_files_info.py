import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        print(f"Result for '{directory}' directory:")
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        file_records= []
        for item in os.listdir(target_dir):
            file_name = item
            is_dir = os.path.isdir(os.path.join(target_dir,item))
            file_size = os.path.getsize(os.path.join(target_dir,item))
            file_record = f"- {file_name}: file_size={file_size}, is_dir={is_dir}"
            file_records.append(file_record)
        final_records = "\n".join(file_records)

            
        return final_records
    except Exception as e:
        print(f"Error encountered: {e}")
        return 


schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "list the contents of a directory",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}
