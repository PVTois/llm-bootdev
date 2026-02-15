import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
	try:
		abs_path = os.path.abspath(working_directory)
		absolute_path = os.path.normpath(os.path.join(abs_path, file_path))
		valid_path = os.path.commonpath([abs_path, absolute_path]) == abs_path

		if not valid_path:
			return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

		if not os.path.isfile(absolute_path):
			return f'Error: "{file_path}" does not exist or is not a regular file'

		if not absolute_path[-3:] == '.py':
			return f'Error: "{file_path}" is not a Python file'


		command = ['python', absolute_path]
		if args:
			command.extend(args)

		process = subprocess.run(command, capture_output=True, text=True, timeout=30)

		output_string = ""

		if not process.returncode == 0:
			output_string += "Process exited with code X"
		if not process.stdout and not process.stderr:
			output_string += "No output produced"
		else:
			if process.stdout:
				output_string += f"STDOUT: {process.stdout}"
			if process.stderr:
				output_string += f"STDERR: {process.stderr}"

		return output_string

	except Exception as e:
		return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file (only .py files)",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path of the file",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Arguments to be passed to the execution of the file",
		items=types.Schema(
			type=types.Type.STRING,
			description="Argument used in the execution of the file",)
            ),
        },
	required=["file_path"],
    ),
)
