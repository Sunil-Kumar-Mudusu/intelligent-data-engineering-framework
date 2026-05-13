class IDEFError(Exception):
    pass


class IngestionError(IDEFError):
    pass


class ValidationError(IDEFError):
    pass


class TransformationError(IDEFError):
    pass


class QualityError(IDEFError):
    pass


class MetadataStoreError(IDEFError):
    pass


class LineageError(IDEFError):
    pass


class PipelineError(IDEFError):
    pass
