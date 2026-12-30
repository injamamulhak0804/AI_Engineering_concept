file_tools_schema = {
    "type": "function",
    "function": {
        "name": "file_operations",
        "description": (
            "Perform file and directory operations such as creating, "
            "deleting, renaming, reading files, and listing directory contents. "
            "Use this tool whenever the user requests file management."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "operation": {
                    "type": "string",
                    "enum": [
                        "create",
                        "delete",
                        "rename",
                        "read",
                        "list"
                    ],
                    "description": "The file operation to perform."
                },
                "file_name": {
                    "type": "string",
                    "description": "Name or path of the target file."
                },
                "new_name": {
                    "type": "string",
                    "description": "New file name. Required for rename."
                },
                "content": {
                    "type": "string",
                    "description": "File content. Required for create."
                }
            },
            "required": ["operation"]
        }
    }
}

terminal_tools_schema = {
    "type": "function",
    "function": {
        "name": "run_terminal_cmd",
        "description": (
            "Execute terminal commands and return structured output. "
            "Use this tool whenever the user asks to execute shell commands, "
            "inspect directories, check files, or run Python scripts."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "command": {
                    "type": "array",
                    "items": {
                        "type": "string"
                    },
                    "description": (
                        "Terminal command as a list of arguments. "
                        "Example: ['ls', '-la']"
                    )
                },
                "timeout": {
                    "type": "integer",
                    "description": "Maximum execution time in seconds.",
                    "default": 30
                }
            },
            "required": ["command"]
        }
    }
}
