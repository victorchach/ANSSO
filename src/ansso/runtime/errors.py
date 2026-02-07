class AnssoError(Exception):
    """Base error for ANSSO."""


class IntentNotUnderstood(AnssoError):
    pass


class ToolError(AnssoError):
    pass


class PathNotFound(ToolError):
    pass
