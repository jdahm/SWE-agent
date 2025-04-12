from astropy.table import QTable
import astropy.units as u
import sys

# Create a simple table with units
tbl = QTable({'wave': [350, 950] * u.nm, 'response': [0.7, 1.2] * u.count})

# Write table in RST format (works fine)
print("RST format without header_rows:")
tbl.write(sys.stdout, format="ascii.rst")
print()

# Write table in fixed_width format with header_rows (works fine)
print("Fixed width format with header_rows:")
tbl.write(sys.stdout, format="ascii.fixed_width", header_rows=["name", "unit"])
print()

# Try to write table in RST format with header_rows (should fail)
print("RST format with header_rows (should fail):")
try:
    tbl.write(sys.stdout, format="ascii.rst", header_rows=["name", "unit"])
except TypeError as e:
    print(f"Error: {e}")
