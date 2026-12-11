class PageError(Exception):
    """Domain error for page operations."""

    def __init__(self, code: str, message: str) -> None:
        self.code = code
        self.message = message
        super().__init__(message)


class PageNotFoundError(PageError):
    def __init__(self, path: str) -> None:
        super().__init__("not_found", f"page not found: {path}")


class PageConflictError(PageError):
    def __init__(self, path: str) -> None:
        super().__init__("conflict", f"page already exists: {path}")
