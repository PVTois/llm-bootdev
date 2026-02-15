import os
from google.genai import types

def get_file_content(working_directory, file_path):
	try:
		abs_working = os.path.abspath(working_directory)
		absolute_path = os.path.normpath(os.path.join(abs_working, file_path))
		valid_absolute_path = os.path.commonpath([abs_working, absolute_path]) ==  abs_working

		if not valid_absolute_path:
			return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

		if not  os.path.isfile(absolute_path):
			return f'Error: File not found or is not a regular file: "{file_path}"'

		MAX_CHARS = 10000
		with open(absolute_path, "r") as f:
			file_content_string = f.read(MAX_CHARS)
			if f.read(1):
				file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

		return file_content_string

	except Exception as e:
		return f'Error: {e}'


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Returns the content of a file, maximimum of 10000 characters ",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path of the file",
            ),
        },
	required=["file_path"],
    ),
)
