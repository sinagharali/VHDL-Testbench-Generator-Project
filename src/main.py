from errors import (
    EntityNotFoundError,
    InvalidPortDirectionError,
    MalformedPortLineError,
    PortBlockNotFoundError,
    UnsupportedPortDataTypeError,
    VHDLParseError,
)
from file_handler import FileHandler
from testbench_generator import TestbenchGenerator
from text_parser import VHDLParser

fh = FileHandler(r"E:\VHDL\Exam\Project\tests\and_gate.txt")
content = fh.read()


try:
    # Initialize parser with file content
    vhdl_parser = VHDLParser(content)

    # Parse entity and ports
    entity = vhdl_parser.parse()

    # Generate test bench
    tb_gen = TestbenchGenerator(entity)
    tb_gen.generate_signals()  # generate signals
    tb_gen.generate_stimuli()  # generate stimuli (input combinations)
    tb_gen.generate_process()  # wrap stimuli in process
    tb_text = tb_gen.generate_tb()  # assemble full testbench

    output_file_path = rf"E:\VHDL\Exam\Project\tests\{entity.name}_tb.vhd"
    fh.write(
        tb_text,
        f"{output_file_path}",
    )
    print(f"File saved at: {output_file_path}")

except EntityNotFoundError as e:
    print(f"Entity error: {e}")
except PortBlockNotFoundError as e:
    print(f"Port block error: {e}")
except MalformedPortLineError as e:
    print(f"Port line error: {e}")
except InvalidPortDirectionError as e:
    print(f"Port direction error: {e}")
except UnsupportedPortDataTypeError as e:
    print(f"Data type error: {e}")
except VHDLParseError as e:
    print(f"Other parsing error: {e}")
