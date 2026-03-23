import os
from google import genai
from google.genai import types

def get_file_content(working_directory, file_path):
    
    working_dir_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
    
    if not valid_target_file:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(target_file):
        return f'Error: File not found or is not a regural file: "{file_path}"'
    

    try:
        MAX_CHARS = 10000
        with open(target_file, "r") as f:
            try:
                file_contet_string = f.read(MAX_CHARS)
                if f.read(1):
                    file_contet_string += f'[... File "{file_path}" truncated at {MAX_CHARS} characters]'
            except:
                return f'Error: File read error'
            f.close()
            return file_contet_string

    except:
        return f'Error: File opening error'


schema_get_file_content = types.FunctionDeclaration(
     name="get_file_content",
     description="Prints out at most 10 000 characters of a file",
     parameters=types.Schema(
          type=types.Type.OBJECT,
          properties={
                "file_path" : types.Schema(
                    type=types.Type.STRING,
                    description="Path to the file that's read"
                )
          },
          required=["file_path"],
    ),
)
