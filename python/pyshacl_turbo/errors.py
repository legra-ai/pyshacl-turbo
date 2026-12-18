"""Public exception and warning contracts without a pySHACL dependency."""


class ReportableRuntimeError(RuntimeError):
    def __init__(self, message):
        self.message = message

    @property
    def args(self):
        return [self.message]

    def __str__(self):
        return str(self.message)

    def __repr__(self):
        return f"ReportableRuntimeError: {self}"


class ShapeLoadError(ReportableRuntimeError):
    def __init__(self, message, link):
        self.message = message
        self.link = link

    @property
    def args(self):
        return [self.message, self.link]

    def __str__(self):
        return f"{self.message}\nFor reference, see {self.link}"

    def __repr__(self):
        return f"ShapeLoadError: {self}"


class ConstraintLoadError(ReportableRuntimeError):
    def __init__(self, message, link):
        self.message = message
        self.link = link

    @property
    def args(self):
        return [self.message, self.link]

    def __str__(self):
        return f"{self.message}\nFor reference, see {self.link}"

    def __repr__(self):
        return f"ConstraintLoadError: {self}"


class ValidationWarning(RuntimeWarning):
    def __init__(self, message, link):
        super().__init__()
        self.message = message
        self.link = link

    @property
    def args(self):
        return [self.message, self.link]

    def __str__(self):
        return f"{self.message}\nFor reference, see {self.link}"

    def __repr__(self):
        return f"{self.__class__}: {self}"


class ValidationFailure(ReportableRuntimeError):
    """https://www.w3.org/TR/shacl/#failures: validation could not complete."""

    def __init__(self, message):
        self.message = message

    @property
    def args(self):
        return [self.message]

    def __str__(self):
        return str(self.message)

    def __repr__(self):
        return f"ValidationFailure: {self.message}"


class ShapeRecursionWarning(ValidationWarning):
    LINK = "https://www.w3.org/TR/shacl/#shapes-recursion"

    def __init__(self, evaluation_path):
        path = "->".join(str(step) for step in evaluation_path)
        super().__init__(
            "Warning, A Recursive Shape was detected executing a recursive validation sequence "
            f"{len(evaluation_path)} levels deep. Backing out.\n{path}",
            self.LINK,
        )

    @classmethod
    def reported(cls, message):
        """The warning for a recursion message the native engine already formatted."""
        warning = cls.__new__(cls)
        ValidationWarning.__init__(warning, message, cls.LINK)
        return warning


class RuleLoadError(ReportableRuntimeError):
    def __init__(self, message, link):
        self.message = message
        self.link = link

    @property
    def args(self):
        return [self.message, self.link]

    def __str__(self):
        return f"{self.message}\nFor reference, see {self.link}"

    def __repr__(self):
        return f"RuleLoadError: {self}"


class ConstraintLoadWarning(RuntimeWarning):
    def __init__(self, message, link):
        super().__init__()
        self.message = message
        self.link = link

    @property
    def args(self):
        return [self.message, self.link]

    def __str__(self):
        return f"{self.message}\nFor reference, see {self.link}"

    def __repr__(self):
        return f"ConstraintLoadWarning: {self}"
