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


class ChangeByFunctionWarning(RuntimeWarning):
    """The result may differ from that of pySHACL because a function in Python changes its data.

    `count` is the number of statements.
    """

    def __init__(self, count, message):
        self.count = count
        super().__init__(message)


class UnseenStatementWarning(ChangeByFunctionWarning):
    """Something that runs with or after a function in Python can miss what the function changed."""

    def __init__(self, count):
        super().__init__(
            count,
            f"Statements that a function in Python added or removed while validation ran: {count}. "
            "The rest of the rule that called the function, or rules, targets and constraints that run "
            "later, use the data without these changes. pySHACL uses the changed data, so the result may differ: "
            "the data can conform here where pySHACL reports a violation. To get the same result, "
            "change the data before you call validate() or shacl_rules().",
        )


class RemovedStatementWarning(ChangeByFunctionWarning):
    """A function in Python removed statements that are still in the result of the rules."""

    def __init__(self, count):
        super().__init__(
            count,
            f"Statements that a function in Python removed and that are still in the data: {count}. "
            "If rules run too, what a function removes stays in the result, and with inplace=True "
            "in your data, because a later rule can have made it again. The result may differ from "
            "that of pySHACL.",
        )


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


class MalformedDeclarationError(ReportableRuntimeError, ValueError):
    """A declaration in the shapes graph that cannot be used.

    pySHACL raises a ReportableRuntimeError for it. Earlier versions of this
    package raised a ValueError, so code that catches either one keeps working.
    """


class MalformedShapeError(ShapeLoadError, ValueError):
    """A shape, a target or a list of shapes that cannot be used."""

    def __init__(self, message):
        super().__init__(message, "https://www.w3.org/TR/shacl/#shapes")


class MalformedConstraintError(ConstraintLoadError, ValueError):
    """A constraint or a constraint component that cannot be used."""

    def __init__(self, message):
        super().__init__(message, "https://www.w3.org/TR/shacl/#constraints")


class MalformedRuleError(RuleLoadError, ValueError):
    """A SHACL rule that cannot be used."""

    def __init__(self, message):
        super().__init__(message, "https://www.w3.org/TR/shacl-af/#rules")


class UnknownRuleTypeError(RuleLoadError, NotImplementedError):
    """A value of sh:rule that is not of a known type of rule."""

    def __init__(self, message):
        super().__init__(message, "https://www.w3.org/TR/shacl-af/#rules")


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
