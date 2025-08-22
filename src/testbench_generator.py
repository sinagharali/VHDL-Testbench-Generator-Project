from models import Entity


class TestbenchGenerator:
    def __init__(self, entity: Entity):
        """Initialize the generator with a parsed Entity object."""
        self.entity = entity
        self.signals = []
        self.stimuli = []
        self.process_block = ""

    def generate_signals(self):
        """
        Generate VHDL signal declarations for all ports.

        Scalars: std_logic, bit, integer
        Vectors: std_logic_vector with range. NOT IMPLEMENTED.

        """
        signal_lines = []
        for port in self.entity.ports:
            if port.port_range:  # vector
                signal_lines.append(
                    f"signal {port.name} : {port.data_type} {port.port_range};",
                )
            else:  # scalar
                signal_lines.append(f"signal {port.name} : {port.data_type};")
        self.signals = signal_lines
        return signal_lines

    def generate_stimuli(self):
        """
        Generate test inputs (stimuli) for the entity.

        For bit/std_logic ports, generate all possible combinations.
        For vectors or integers, use default or min/max patterns.

        """
        stimuli_lines = ["process", "begin"]

        for port in self.entity.ports:
            if port.direction.lower() == "in":  # Only drive inputs
                if port.data_type in {"bit", "std_logic"}:
                    stimuli_lines += [
                        f"    {port.name} <= '0';",
                        "    wait for 10 ns;",
                        f"    {port.name} <= '1';",
                        "    wait for 10 ns;",
                    ]
                elif port.data_type == "integer":
                    stimuli_lines += [
                        f"    {port.name} <= -1;",
                        "    wait for 10 ns;",
                        f"    {port.name} <= 0;",
                        "    wait for 10 ns;",
                        f"    {port.name} <= 1;",
                        "    wait for 10 ns;",
                    ]

        self.stimuli = stimuli_lines
        return self.stimuli

    def generate_process(self):
        """Wrap the stimuli in a VHDL process block with waits."""
        lines = ["process", "begin"]
        lines += ["    " + line for line in self.stimuli]
        lines.append("    wait;")
        lines.append("end process;")
        self.process_block = "\n".join(lines)
        return self.process_block

    def generate_map_ports(self):
        """
        Generate port map connections for the DUT instantiation.

        Each entity port is mapped to a testbench signal with the same name.

        """
        port_lines = []
        for i, port in enumerate(self.entity.ports):
            sep = "," if i < len(self.entity.ports) - 1 else ""
            port_lines.append(f"        {port.name} => {port.name}{sep}")
        return "\n".join(port_lines)

    def generate_tb(self):
        """
        Assemble the full VHDL testbench as a string.

        Includes:
        - Library declarations
        - Testbench entity (empty)
        - Architecture with signals, DUT instantiation, and process block.

        """
        self.generate_stimuli()
        self.generate_process()

        tb_lines = [
            "library ieee;",
            "use ieee.std_logic_1164.all;",
            "",
            f"entity {self.entity.name}_tb is",
            "end entity;",
            "",
            f"architecture behavorial of {self.entity.name}_tb is",
        ]

        # Add signals
        tb_lines += ["    " + line for line in self.signals]

        tb_lines += [
            "begin",
            "    -- DUT instantiation",
            f"    DUT: entity work.{self.entity.name} port map(",
            self.generate_map_ports(),
            "    );",
            "",
            "    -- Stimuli process",
            self.process_block,
            "end architecture;",
        ]

        return "\n".join(tb_lines)
