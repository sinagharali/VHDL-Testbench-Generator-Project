import re

from errors import (
    EntityNotFoundError,
    InvalidPortDirectionError,
    MalformedPortLineError,
    PortBlockNotFoundError,
    UnsupportedPortDataTypeError,
)
from models import Entity, Port, PortDataTypes, PortDirection

ENTITY_REGEX = re.compile(r"entity\s+(\w+)\s+is", re.IGNORECASE | re.DOTALL)
PORT_BLOCK_REGEX = re.compile(r"port\s*\((.*?)\)\s*;", re.IGNORECASE | re.DOTALL)
PORT_REGEX = re.compile(
    r"(?P<name>\w+)\s*:\s*(?P<dir>in|out|inout|buffer)\s+(?P<dtype>[a-zA-Z0-9_() ]+)",
    re.IGNORECASE,
)


class VHDLParser:
    def __init__(self, content: str):
        self.content = content

    def parse(self) -> Entity:
        """
        Parse the VHDL content and return an Entity object.

        Steps:
            1. Extract the entity name.
            2. Extract the port block.
            3. Split the port block into individual ports.
            4. Validate each port line (correct format, supported direction/type).
            5. Create Port objects for each valid port.
            6. Return an Entity containing all ports.

        Raises:
            EntityNotFoundError: If the entity declaration is missing or malformed.
            PortBlockNotFoundError: If the port block is missing or malformed.
            MalformedPortLineError: If a port line doesn't follow `name : direction type`.
            InvalidPortDirectionError: If the port direction is not PortDirection Enum.
            UnsupportedPortDataTypeError: If the port type is not PortDataType Enum.

        Returns:
            Entity: An Entity object containing the parsed name and ports.

        """
        entity_name = self._parse_entity_name()
        ports = self._parse_ports()
        return Entity(entity_name, ports)

    def _parse_entity_name(self) -> str:
        match = self.ENTITY_REGEX.search(self.content)
        if not match:
            msg = "Entity declaration not found or malformed"
            raise EntityNotFoundError(msg)
        return match.group(1)

    def _parse_ports(self) -> list[Port]:
        block = self.PORT_BLOCK_REGEX.search(self.content)
        if not block:
            msg = "Port(s) declaration not found or malformed"
            raise PortBlockNotFoundError(msg)

        port_text = block.group(1)
        port_lines = [line.strip() for line in port_text.split(";") if line.strip()]

        ports: list[Port] = []
        for i, line in enumerate(port_lines, start=1):
            match = self.PORT_REGEX.match(line)
            if not match:
                msg = f"Malformed port line at {i}: '{line}'"
                raise MalformedPortLineError(msg)

            name = match.group("name")
            direction_str = match.group("dir").lower()
            dtype_str = match.group("dtype").strip().lower()

            # validate direction
            try:
                direction = PortDirection(direction_str)
            except ValueError:
                msg = f"Invalid direction '{direction_str}' at line {i}"
                raise InvalidPortDirectionError(msg) from None

            # validate data type
            try:
                data_type = PortDataTypes(dtype_str)
            except ValueError:
                msg = f"Unsupported data type '{dtype_str}' at line {i}"
                raise UnsupportedPortDataTypeError(msg) from None

            ports.append(Port(name, direction.value, data_type.value))

        return ports
