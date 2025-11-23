import numpy as np
import matplotlib.pyplot as plt
from astropy.io import fits
from astropy.visualization import make_lupton_rgb
from astropy.utils.data import get_pkg_data_filename
import os
from photutils.centroids import centroid_com, centroid_2dg
from scipy.ndimage import shift

from photutils import Background2D,MedianBackground
from astropy.stats import SigmaClip

dir = "/Users/joaosantos/Documents/AL/26-09/" # directory where fits files are found
shift_dir = "/Users/joaosantos/Documents/AL/26-09/shift/"
clean_dir = "/Users/joaosantos/Documents/AL/26-09/clean/"

master_blue = fits.getdata(shift_dir + "master_shifted_blue.fits")
master_green = fits.getdata(shift_dir + "master_shifted_green.fits")
master_red = fits.getdata(shift_dir + "master_shifted_red.fits")

#Background
### background removal ###
sigma_clip = SigmaClip(sigma=2.0)
bkg_estimator = MedianBackground()
### defining the mask ###
radius = 363
center = (832, 231) #x, y

# Create a grid of coordinates
y, x = np.ogrid[:1024, :1536]
mask = (x - center[0])**2 + (y - center[1])**2 <= radius**2
#mask =~mask

# coverage mask
coverage_mask = (master_red == 0) | (master_blue == 0) | (master_green == 0)

# ---------------------------------


# Blue
bkg_blue = Background2D(master_blue,(25,25),filter_size=(3,3),
                        sigma_clip=sigma_clip, bkg_estimator=bkg_estimator, mask=mask, exclude_percentile=10,
                        coverage_mask=master_blue==0)

fits.writeto(os.path.join(clean_dir, "bkg_blue.fits"), bkg_blue.background, overwrite=True)
  
bkg_blue_values = bkg_blue.background_median
bkg_blue_noise = bkg_blue.background_rms_median

clean_blue = master_blue-bkg_blue.background
fits.writeto(os.path.join(clean_dir, "clean_blue.fits"), clean_blue, overwrite=True)

from photutils.utils import calc_total_error
erimage_b = calc_total_error(clean_blue, bkg_blue.background_rms, 1.5)
fits.writeto(os.path.join(clean_dir, "erimage_blue.fits"), erimage_b, overwrite=True)

# Green
bkg_green = Background2D(master_green,(25, 25),filter_size=(3,3),
                        sigma_clip=sigma_clip, bkg_estimator=bkg_estimator, mask=mask, exclude_percentile=11,
                        coverage_mask=master_green==0)

fits.writeto(os.path.join(clean_dir, "bkg_green.fits"), bkg_green.background, overwrite=True)
  
bkg_green_values = bkg_green.background_median
bkg_green_noise = bkg_green.background_rms_median
clean_green = master_green-bkg_green.background
fits.writeto(os.path.join(clean_dir, "clean_green.fits"), clean_green, overwrite=True)

erimage_g = calc_total_error(clean_green, bkg_green.background_rms, 1.5)
fits.writeto(os.path.join(clean_dir, "erimage_green.fits"), erimage_g, overwrite=True)

# Red
bkg_red = Background2D(master_red,(25, 25),filter_size=(3,3),
                      sigma_clip=sigma_clip, bkg_estimator=bkg_estimator, mask=mask, exclude_percentile=11,
                      coverage_mask=master_red==0)

fits.writeto(os.path.join(clean_dir, "bkg_red.fits"), bkg_red.background, overwrite=True)
  
bkg_red_values = bkg_red.background_median
bkg_red_noise = bkg_red.background_rms_median

clean_red = master_red-bkg_red.background
fits.writeto(os.path.join(clean_dir, "clean_red.fits"), clean_red, overwrite=True)

erimage_r = calc_total_error(clean_red, bkg_red.background_rms, 1.5)
fits.writeto(os.path.join(clean_dir, "erimage_red.fits"), erimage_r, overwrite=True)

b = fits.open(clean_dir+"clean_blue.fits")[0].data
g = fits.open(clean_dir+"clean_green.fits")[0].data
r = fits.open(clean_dir+"clean_red.fits")[0].data

r_clean = r - np.median(r)
g_clean = g - np.median(g)
b_clean = b - np.median(b)

# Normalize
r_clean_scaled = r_clean / np.percentile(r_clean, 99)
g_clean_scaled = g_clean / np.percentile(g_clean, 99)
b_clean_scaled = b_clean / np.percentile(b_clean, 99)

# RGB image
rgb = make_lupton_rgb(r_clean_scaled, g_clean_scaled, b_clean_scaled,
                      stretch=1.5, Q=3, filename="M27 Not Clean.jpeg")

plt.imshow(rgb)
plt.title('M27 Nebula - RGB Composite')
plt.xlabel('X (pixels)')
plt.ylabel('Y (pixels)')
plt.show()