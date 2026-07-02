
import os



MAX_CHARS = 10000





def get_file_content(working_directory: str, file_path: str) -> str:

    try:

        working_dir_abs = os.path.abspath(working_directory)



        target_path = os.path.normpath(

            os.path.join(working_dir_abs, file_path)

        )





        if os.path.commonpath([working_dir_abs, target_path]) != working_dir_abs:

            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'





        if not os.path.isfile(target_path):

            return f'Error: File not found or is not a regular file: "{file_path}"'





        with open(target_path, "r", encoding="utf-8") as f:

            content = f.read(MAX_CHARS)





            extra = f.read(1)

            if extra:

                content += f'\n[...File "{file_path}" truncated at {MAX_CHARS} characters]'



        return content



    except Exception as e:

        return f"Error: {e}"

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads the contents of a file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file relative to the working directory",
                },
            },
            "required": ["file_path"],
        },
    },
}