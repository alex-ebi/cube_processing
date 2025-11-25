from ismwestern.data_processing import reproject, match_and_stitch_spectra
from specutils import Spectrum1D
from pathlib import Path


# out_dir = Path('/home/Alex/work_dir/RR/JWST/reprojected')
out_dir = Path('/home/Alex/work_dir/RR/JWST/stitched')

out_dir.mkdir(exist_ok=True)

position = 'c1002_t002'
spec_dir = Path('/home/Alex/JWST_reduction')
target_file = f'jw05749-{position}_miri_ch1-short_s3d.fits'
target_cube = Spectrum1D.read(spec_dir / target_file)
file_list = list(spec_dir.glob(f'*{position}*'))
file_list = [item for item in file_list if item.match('*s3d.fits')]
spec_list = []

for file in file_list:
    cube = Spectrum1D.read(file)
    new_cube = reproject(cube, target_cube)
    spec_list.append(new_cube)
stitched_spec = match_and_stitch_spectra(spec_list, method='scale', reference=3)
stitched_spec.write(out_dir / f'jw05749-{position}_stitched.fits', overwrite=True, format='jwst')

spec_dir = Path('/home/Alex/work_dir/RR/JWST/with_psf')
positions = ['c1001_t001', 'c1004_t004']

for position in positions:
    target_file = f'jw05749-{position}_miri_ch1-short_s3d.fits'
    file_list = sorted(list(spec_dir.glob(f'*{position}*')))
    target_cube = Spectrum1D.read(spec_dir / target_file)
    spec_list = []
    for file in file_list:
        cube = Spectrum1D.read(file)
        new_cube = reproject(cube, target_cube)
        spec_list.append(new_cube)
    print(spec_list)
    stitched_spec = match_and_stitch_spectra(spec_list, method='scale', reference=3)
    stitched_spec.write(out_dir / f'jw05749-{position}_stitched.fits', overwrite=True, format='jwst')


