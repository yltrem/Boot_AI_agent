import os
from google import genai
from google.genai import types

def get_files_info(working_directory, directory="."):
   
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    
    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    
    return_string = ""
    dir_items = os.listdir(target_dir)
    try:
        for item in dir_items:
            try:
                file_size = os.path.getsize(os.path.join(target_dir, item))
            except:
                    return f'Error: File size error'
            try:
                 is_dir = os.path.isdir(os.path.join(target_dir, item))
            except:
                 return f'Error: Is dir error'
            return_string = return_string + f"- {item}: file_size={file_size} bytes, is_dir={is_dir}\n"
    except:
        return f'Error: for-loop error'
    return return_string



schema_get_files_info = types.FunctionDeclaration(
     name="get_files_info",
     description="Lists files in a specified directory relative to the working direcotry, providing file size and directory status",
     parameters=types.Schema(
          type=types.Type.OBJECT,
          properties={
               "directory" : types.Schema(
                    type=types.Type.STRING,
                    description="Directory path to list files from, relative to the woriking directory (default is the working directory itself)",
                )
            },
    ),
)
   