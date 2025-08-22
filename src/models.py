from enum import Enum


class PortDirection(str, Enum):
    """Enumeration for VHDL port directions."""

    IN = "in"
    OUT = "out"
    INOUT = "inout"

    def __str__(self):
        return self.value


class PortDataTypes(str, Enum):
    """Enumeration for supported VHDL port data types."""

    BIT = "bit"
    STD_LOGIC = "std_logic"
    STD_LOGIC_VECTOR = "std_logic_vector"
    INTEGER = "integer"

    def __str__(self):
        return self.value


class PortRange:
    """
    Represents a range for vector ports in VHDL.

    Attributes:
        left (int): Left boundary of the range.
        right (int): Right boundary of the range.
        direction (str): Direction of the range, e.g., "downto" or "to".

    """

    def __init__(self, left: int, right: int, direction: str = "downto"):
        self.left = left
        self.right = right
        self.direction = direction

    def __str__(self) -> str:
        return f"({self.left} {self.direction} {self.right})"


class Port:
    """
    Represents a single VHDL port.

    Attributes:
        name (str): Name of the port.
        direction (PortDirection): Direction of the port (IN, OUT, INOUT).
        data_type (PortDataTypes): Data type of the port.
        port_range (PortRange | None): Range for vector ports, None for scalars.

    """

    def __init__(
        self,
        name: str,
        direction: PortDirection,
        data_type: PortDataTypes,
        port_range: PortRange = None,
    ):
        self.name = name
        self.direction = direction
        self.data_type = data_type
        self.port_range = port_range

    def __str__(self):
        return f"{self.name} : {self.direction} {self.data_type} {self.port_range if self.port_range is not None else ''};"

    @classmethod
    def scalar(cls, name, direction, data_type):
        """
        Create a scalar port (no range).

        Args:
            name (str): Port name.
            direction (PortDirection): Port direction.
            data_type (PortDataTypes): Data type.

        Returns:
            Port: A scalar Port object.

        """
        return cls(name, direction, data_type)

    @classmethod
    def vector(cls, name, direction, data_type, left, right, dir_: str | None = None):  # noqa: PLR0913
        """
        Create a vector port with a range.

        Args:
            name (str): Port name.
            direction (PortDirection): Port direction.
            data_type (PortDataTypes): Data type.
            left (int): Left bound of the range.
            right (int): Right bound of the range.
            dir_ (str | None): Range direction ("downto" or "to"). Defaults to "downto".

        Returns:
            Port: A vector Port object.

        """
        return cls(name, direction, data_type, PortRange(left, right, dir_))


class Entity:
    """
    Represents a VHDL entity with a name and a list of ports.

    Attributes:
        name (str): Entity name.
        ports (list[Port]): List of Port objects belonging to the entity.

    """

    def __init__(self, name: str, ports: list[Port]):
        self.name = name
        self.ports = ports

    def __str__(self):
        ports_str = "\n    ".join(str(p) for p in self.ports)
        return (
            f"entity {self.name} is\n  port(\n    {ports_str}\n  );\nend {self.name};"
        )
