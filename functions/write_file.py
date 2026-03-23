import os
from google import genai
from google.genai import types

def write_file(working_directory, file_path, content):
    
    working_dir_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
    valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
    
    if not valid_target_file:
        return f'Error: Cannot write "{file_path}" as it is outside the permitted working directory'
    if os.path.isdir(target_file):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    
    try:
        os.makedirs(working_dir_abs, exist_ok=True)
    except:
        return "Error: makedirs error"
    
    try:
        with open(target_file, "w") as f:
            try:
                f.write(content)
                f.close()
                return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
            except:
                return "Error: write error"
    except:
        return "Error: open error"

schema_write_file = types.FunctionDeclaration(
     name="write_file",
     description="Writes a given content to a file.",
     parameters=types.Schema(
          type=types.Type.OBJECT,
          properties={
                "file_path" : types.Schema(
                    type=types.Type.STRING,
                    description="Path to the file that's read"
                ),
                "content" : types.Schema(
                    type=types.Type.STRING,
                    description="The content that is to be writen to the file",
                )
            },
            required = ["file_path", "content"],
    ),
)
