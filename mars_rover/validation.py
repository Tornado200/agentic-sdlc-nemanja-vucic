ALLOWED_COMMANDS = {"L", "R", "M"}


class InvalidCommandError(ValueError):
    """Raised when a command sequence is empty or has an unsupported character."""


def validate_commands(commands: str) -> str:
    if not commands.strip():
        raise InvalidCommandError("Command sequence must not be empty")
    for command in commands:
        if command not in ALLOWED_COMMANDS:
            raise InvalidCommandError(f"Invalid command '{command}' in sequence")
    return commands
