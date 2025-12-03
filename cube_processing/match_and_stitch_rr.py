from ismwestern.data_processing import reproject, stitch_spectra
from specutils import Spectrum1D, Spectrum
from pathlib import Path
from pprint import pprint
import re
from ismwestern import io

def sort_by_channel_and_band(paths):
    """
    Sort FITS paths first by channel number (ch1, ch2, ch3, ch4)
    and then by band (short, medium, long).
    """
    band_order = {"short": 0, "medium": 1, "long": 2}

    def key_func(p: Path):
        name = p.name.lower()

        # Extract channel number (e.g., ch3 → 3)
        ch_match = re.search(r"ch(\d)", name)
        ch_num = int(ch_match.group(1)) if ch_match else 999

        # Extract band type
        band = next((b for b in band_order if b in name), None)
        band_num = band_order.get(band, 999)

        return (ch_num, band_num)

    return sorted(paths, key=key_func)

extension = 'PSF_SOURCE'
out_dir = Path('/home/Alex/work_dir/RR/JWST/stitched')

out_dir.mkdir(exist_ok=True)

if extension == 'SCI':
    spec_dir = Path('/home/Alex/work_dir/RR/JWST/with_psf')
elif extension == 'PSF':
    spec_dir = Path('/home/Alex/work_dir/RR/JWST/psf')
elif extension == 'PSF_SOURCE':
    spec_dir = Path('/home/Alex/work_dir/RR/JWST/psf_source')
   
positions = ['c1001_t001', 'c1004_t004', 'c1023_t023', ]

for position in positions:
    target_file = f'jw05749-{position}_miri_ch1-short_s3d.fits'
    target_cube = Spectrum.read(spec_dir / target_file)
    file_list = list(spec_dir.glob(f'*{position}*'))
    file_list = [item for item in file_list if item.match('*s3d.fits')]
    file_list = sort_by_channel_and_band(file_list)
    pprint(file_list)

    spec_list = []

    for file in file_list:
        cube = Spectrum.read(file)
        new_cube = reproject(cube, target_cube)
        spec_list.append(new_cube)
    print(len(spec_list))
    stitched_spec = stitch_spectra(spec_list, method='offset', reference=3)
    print(stitched_spec.spectral_axis)
    stitched_spec.write(out_dir / f'jw05749-{position}_{extension}_stitched.fits', overwrite=True, format='jwst')


