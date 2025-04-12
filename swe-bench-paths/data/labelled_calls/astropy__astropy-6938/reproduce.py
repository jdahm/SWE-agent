import numpy as np
from numpy import char as chararray
from astropy.io.fits.util import encode_ascii

# Create a simple character array with 'E' in it
arr = np.array(['1.23E+45', '6.78E-09'], dtype='S10')
print("Original array:", arr)

# Convert to chararray
output_field = chararray.array(arr, itemsize=arr.dtype.itemsize)
print("As chararray:", output_field)

# Try to replace 'E' with 'D' using the current method (as in the code)
result = output_field.replace(encode_ascii('E'), encode_ascii('D'))
print("After replace (result):", result)
print("Original chararray after replace:", output_field)

# This shows that the original array is unchanged
# The correct way would be to assign the result back:
output_field = output_field.replace(encode_ascii('E'), encode_ascii('D'))
print("After proper replacement:", output_field)
