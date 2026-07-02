import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)

        target_dir = os.path.normpath(
            os.path.join(working_dir_abs, directory)
        )

        if os.path.commonpath([working_dir_abs, target_dir]) != working_dir_abs:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        items = os.listdir(target_dir)

        result_lines = []

        for item in items:
            item_path = os.path.join(target_dir, item)

            file_size = os.path.getsize(item_path)
            is_dir = os.path.isdir(item_path)

            result_lines.append(
                f"- {item}: file_size={file_size} bytes, is_dir={is_dir}"
            )

        if directory == ".":
            header = "Result for current directory:"
        else:
            header = f"Result for '{directory}' directory:"

        return header + "\n  " + "\n  ".join(result_lines)

    except Exception as e:
        return f"Error: {str(e)}"


schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path relative to working directory",
                }
            },
        },
    },
}
