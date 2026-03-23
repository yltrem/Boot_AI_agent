import os
import subprocess
from google import genai
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        
        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regural file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_file]

        if args != None:
            for arg in args:
                command.extend(arg)

        subproc = subprocess.run(command, capture_output = True, timeout=30, text=True)

        output_string = ""
        if subproc.returncode != 0:
            output_string += f"\nProcess existed with code {subproc.returncode}"
        
        if subproc.stdout == None or subproc.stderr == None:
            output_string += "\nNo outputproduced"
        else:
            output_string += f"\nSTDOUT: {subproc.stdout}"
            output_string += f"\nSTDERR: {subproc.stderr}"
        
        return output_string
    except Exception as e:
        return f"Error: executing Python file: {e}"    

schema_run_python_file = types.FunctionDeclaration(
     name="run_python_file",
     description="Runs a python file",
     parameters=types.Schema(
          type=types.Type.OBJECT,
          properties={
                "file_path" : types.Schema(
                    type=types.Type.STRING,
                    description="Path to the file that's read"
                ),
                "args" : types.Schema(
                    type=types.Type.ARRAY,
                    items=types.Schema(
                        type=types.Type.STRING,
                    ),
                    description="Array of arquments for the called function",
                ),
          },
          required = ["file_path"],
     ),
)
