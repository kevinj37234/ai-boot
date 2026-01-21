import os
import config
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if valid_target_dir == False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(target_file) == False:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if target_file.endswith(".py") == False:
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_file]
        if args:
            command.extend(args)
        result = subprocess.run(command,text=True, timeout = 30, capture_output = True, cwd = working_dir_abs)
        returnstring = ""
        if result.returncode != 0:
            returnstring += f'Process exited with code "{result.returncode}" \n'
        if result.stdout.strip() == "" and result.stderr.strip() == "":
            returnstring += "No output produced \n"
        else:
            returnstring += f"STDOUT: {result.stdout} \n STDERR: {result.stderr}"
        return returnstring
    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Full path to file to run",),
			"args": types.Schema(
				type=types.Type.ARRAY,
				items=types.Schema(type=types.Type.STRING)
            ),
        },required=["file_path"]
    ),
)
