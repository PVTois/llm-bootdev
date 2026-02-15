import os
from google.genai import types

def write_file(working_directory, file_path, content):
	try:
		abs_working = os.path.abspath(working_directory)
		absolute_path = os.path.normpath(os.path.join(abs_working, file_path))
		valid_absolute_path = os.path.commonpath([abs_working, absolute_path]) ==  abs_working

		if not valid_absolute_path:
			return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

		if os.path.isdir(absolute_path):
			return f'Error: Cannot write to "{file_path}" as it is a directory'

		if not os.path.dirname(absolute_path):
			os.makedirs(absolute_path, exist_ok=True)

		with open(absolute_path, "w") as f:
			f.write(content)

		return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

	except Exception as e:
		return f'Error: {e}'


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write's content on a file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path of the file",
            ),
	    "content": types.Schema(
		type=types.Type.STRING,
		description="Content to be written",
	    ),
        },
	required=["file_path","content"],
    ),
)
