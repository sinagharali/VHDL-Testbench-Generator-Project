class VHDLParseError(Exception):
    """Base class for all VHDL parsing errors."""


class EntityNotFoundError(VHDLParseError):
    """Raised when an entity declaration is missing or malformed."""


class PortBlockNotFoundError(VHDLParseError):
    """Raised when the port block is missing or malformed."""


class MalformedPortLineError(VHDLParseError):
    """Raised when a port line does not have the expected format."""


class InvalidPortDirectionError(VHDLParseError):
    """Raised when a port direction is invalid (not in/out/inout)."""


class UnsupportedPortDataTypeError(VHDLParseError):
    """Raised when a port has a data type that is not supported."""
