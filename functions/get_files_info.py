import os
from google.genai import types

def get_files_info(working_directory, directory="."):
	try:
		abs_working = os.path.abspath(working_directory)
		absolute_path = os.path.normpath(os.path.join(abs_working, directory))
		valid_absolute_path = os.path.commonpath([abs_working, absolute_path]) ==  abs_working

		if not valid_absolute_path:
			return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

		if not os.path.isdir(absolute_path):
			return f'Error: "{directory}" is not a directory'

		contents = []
		for content in os.listdir(absolute_path):
			full_path = os.path.join(absolute_path, content)
			string = f"- {content}: "
			string += f"file_size={os.path.getsize(full_path)} bytes, "
			string += f"is_dir={os.path.isdir(full_path)}"
			contents.append(string)

		result = "\n".join(contents)

		return f"Result for '{directory}' directory:\n" + result
	except Exception as e:
		return f"Error: {e}"



schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
