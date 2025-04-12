from astropy.wcs import WCS
import os

# Check if the 2MASS_h.fits file exists in the testbed directory
if not os.path.exists('2MASS_h.fits'):
    # If not, create a simple WCS object
    wcs = WCS(naxis=2)
    wcs.wcs.crpix = [1, 1]
    wcs.wcs.cdelt = [1, 1]
    wcs.wcs.crval = [0, 0]
    wcs.wcs.ctype = ["RA---TAN", "DEC--TAN"]
else:
    # If it exists, use it as in the PR description
    wcs = WCS('2MASS_h.fits')

# Try to transform empty arrays
try:
    result = wcs.wcs_pix2world([], [], 0)
    print("Success! Result:", result)
except Exception as e:
    print(f"Error: {type(e).__name__}: {e}")
