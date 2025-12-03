import numpy as np
import matplotlib.pyplot as plt
import lmfit

from ismwestern.general.mathutils.functions import gaussian, lorentzian, linear
from ismwestern.fitting.profile_fitter import ProfileFitter
from specutils import Spectrum
from ismwestern.general.spectrumutils import collapse_cube_to_image
import matplotlib.pyplot as plt
from ismwestern.general.plotutils import pretty_celestial
import astropy.units as u

spectrum = Spectrum.read('/home/Alex/work_dir/RR/JWST/stitched/jw05749-c1023_t023_SCI_stitched.fits')

wavelength = spectrum.spectral_axis.to("um").value
flux = spectrum.flux[20:25, 20:25,:].value
uncertainty = spectrum.uncertainty.array[20:25, 20:25,:]

print("wavelength shape: ", np.shape(wavelength))
print("flux shape:       ", np.shape(flux))
print("uncertainty shape:", np.shape(uncertainty))

wl = spectrum.spectral_axis.value
flux = flux[0][0]
unc = uncertainty[0][0]

print(wl, flux, unc)
