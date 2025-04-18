import struct
import inspect
from sphinx.util import typing

def consume_struct(_: struct.Struct) -> None:
    pass

def make_struct() -> struct.Struct:
    mystruct = struct.Struct('HH')
    return mystruct

# Get the signature of the functions
consume_sig = inspect.signature(consume_struct)
make_sig = inspect.signature(make_struct)

# Print the stringified type annotations
print("Parameter annotation for consume_struct:")
for param in consume_sig.parameters.values():
    if param.annotation is not param.empty:
        print(f"  {param.name}: {typing.stringify(param.annotation)}")

print("\nReturn annotation for make_struct:")
if make_sig.return_annotation is not make_sig.empty:
    print(f"  {typing.stringify(make_sig.return_annotation)}")
