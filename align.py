import numpy as np
import matplotlib.pyplot as plt
from astropy.io import fits
from astropy.visualization import make_lupton_rgb
from astropy.utils.data import get_pkg_data_filename
import os
from photutils.centroids import centroid_com, centroid_2dg
from scipy.ndimage import shift

#from photutils import Background2D,MedianBackground
#from astropy.stats import SigmaClip

dir = "/Users/joaosantos/Documents/AL/26-09/" # directory where fits files are found
mask_dir = "/Users/joaosantos/Documents/AL/26-09/mask/"
shift_dir = "/Users/joaosantos/Documents/AL/26-09/shift/"
#clean_dir = "/Users/joaosantos/Documents/AL/26-09/clean/"


# Initial data
data1 = fits.getdata(mask_dir + "mask_m27_2024-09-26_21-43-42_Blue_0158.fits")
pos1 = [838, 463]

# Positions of centroids
positions_blue = [
    [838, 467],
    [835, 467],
    [835, 463],
    [838, 460],
    [838, 463],
    [838, 460],
    [838, 457],
    [839, 450],
    [838, 444]
]

#Blue Alignment
mask_files_blue = [file for file in os.listdir(mask_dir) if "Blue" in file and file != "mask_m27_2024-09-26_21-43-42_Blue_0158.fits"]
data_files = sorted(mask_files_blue)

# Process images
def process_images(data1, data2, pos1, pos2, iteration):
    subdata1 = data1[pos1[1]-30:pos1[1]+30, pos1[0]-30:pos1[0]+30]
    subdata2 = data2[pos2[1]-30:pos2[1]+30, pos2[0]-30:pos2[0]+30]

    center1 = centroid_2dg(subdata1) + pos1 - [30, 30]
    center2 = centroid_2dg(subdata2) + pos2 - [30, 30]

    ccenter1 = centroid_com(subdata1) + pos1 - [30, 30]
    ccenter2 = centroid_com(subdata2) + pos2 - [30, 30]

    # Shift the second data
    shiftdat = shift(data2, (-int(np.round(center2[1]-center1[1])), -int(np.round(center2[0]-center1[0]))))
    return shiftdat

# Loop through each mask file
for i, mask_file in enumerate(data_files):
    data2 = fits.getdata(mask_dir + mask_file)
    head2 = fits.getheader(mask_dir + mask_file)

    # Get the corresponding positions
    pos2 = positions_blue[i + 1] if i + 1 < len(positions_blue) else positions_blue[i]

    # Process the images
    shifted_data = process_images(data1, data2, pos1, pos2, i + 1)

    # Update header and save the shifted data
    head2['PROCESS'] = 'shifted'
    fits.writeto(shift_dir + f"shifted_Blue_{i + 1}.fits", shifted_data, head2, overwrite=True)

print("Blue images aligned and saved to", shift_dir)


#Green Alignment
mask_files_green = [file for file in os.listdir(mask_dir) if "Green" in file
                   and "clean" not in file]

#mask_files_green = [file for file in os.listdir(mask_dir) if "Green" in file
                    #and "clean" in file]

data_files = sorted(mask_files_green)


# Positions of centroids
positions_green = [
    [842, 440],
    [842, 440],
    [841, 436],
    [843, 433],
    [843, 431],
    [845, 434],
    [845, 430],
    [845, 424],
    [845, 417],
    [845, 414]
]

# Process images
def process_images(data1, data2, pos1, pos2, iteration):
    subdata1 = data1[pos1[1]-30:pos1[1]+30, pos1[0]-30:pos1[0]+30]
    subdata2 = data2[pos2[1]-30:pos2[1]+30, pos2[0]-30:pos2[0]+30]

    #plt.imshow(subdata1)

    center1 = centroid_2dg(subdata1) + pos1 - [30, 30]
    center2 = centroid_2dg(subdata2) + pos2 - [30, 30]

    ccenter1 = centroid_com(subdata1) + pos1 - [30, 30]
    ccenter2 = centroid_com(subdata2) + pos2 - [30, 30]

    #print(f"Iteration {iteration}:")
    #print("Centroid 2D:", center1, center2)
    #print("Centroid COM:", ccenter1, ccenter2)

    # Shift the second data
    shiftdat = shift(data2, (-int(np.round(center2[1]-center1[1])),
                             -int(np.round(center2[0]-center1[0]))))
    return shiftdat

# Loop through each mask file
for i, mask_file in enumerate(data_files):
    data2 = fits.getdata(mask_dir + mask_file)
    head2 = fits.getheader(mask_dir + mask_file)

    # Get the corresponding positions
    pos2 = positions_green[i + 1] if i + 1 < len(positions_green) else positions_green[i]

    # Process the images
    shifted_data = process_images(data1, data2, pos1, pos2, i + 1)

    # Update header and save the shifted data
    head2['PROCESS'] = 'shifted'
    fits.writeto(shift_dir + f"shifted_Green_{i+1}.fits", shifted_data, head2, overwrite=True)

print("Green images aligned and saved to", shift_dir)


#Red Alignment
mask_files_red = [file for file in os.listdir(mask_dir) if "Red" in file]

data_files = sorted(mask_files_red)

# Positions of centroids
positions_red = [
    [845, 411],
    [845, 408],
    [848, 409],
    [847, 408],
    [848, 407],
    [848, 404],
    [848, 397],
    [848, 391],
    [848, 387],
    [850, 390]
]

# Process the images
def process_images(data1, data2, pos1, pos2, iteration):
    subdata1 = data1[pos1[1]-30:pos1[1]+30, pos1[0]-30:pos1[0]+30]
    subdata2 = data2[pos2[1]-30:pos2[1]+30, pos2[0]-30:pos2[0]+30]

    #plt.imshow(subdata1)
    center1 = centroid_2dg(subdata1) + pos1 - [30, 30]
    center2 = centroid_2dg(subdata2) + pos2 - [30, 30]

    ccenter1 = centroid_com(subdata1) + pos1 - [30, 30]
    ccenter2 = centroid_com(subdata2) + pos2 - [30, 30]

    # Shift the second data based on the centroids
    shiftdat = shift(data2, (-int(np.round(center2[1]-center1[1])),
                             -int(np.round(center2[0]-center1[0]))))
    return shiftdat

# Loop through each mask file
for i, mask_file in enumerate(data_files):
    data2 = fits.getdata(mask_dir + mask_file)
    head2 = fits.getheader(mask_dir + mask_file)

    # Get the corresponding positions
    pos2 = positions_red[i + 1] if i + 1 < len(positions_red) else positions_red[i]

    # Process the images
    shifted_data = process_images(data1, data2, pos1, pos2, i + 1)

   # Update header and save the shifted data
    head2['PROCESS'] = 'shifted'
    fits.writeto(shift_dir + f"shifted_Red_{i+1}.fits", shifted_data, head2, overwrite=True)

print("Red images aligned and saved to",shift_dir)

#Master Blue
shifted_files_blue = [file for file in os.listdir(shift_dir) if "Blue" in file]

shifted_images_blue = []
for file in shifted_files_blue:
    image_blue = fits.getdata(shift_dir+file)
    shifted_images_blue.append(image_blue)

master_shifted_blue = np.median(np.asarray(shifted_images_blue), axis=0)

savename_blue=shift_dir+"master_shifted_blue.fits"
fits.writeto(savename_blue, master_shifted_blue, overwrite=True)

print("Saved master_shifted_blue.fits in",shift_dir)

#Master Green
shifted_files_green = [file for file in os.listdir(shift_dir) if "Green" in file]

shifted_images_green = []
for file in shifted_files_green:
    image_green = fits.getdata(shift_dir+file)
    shifted_images_green.append(image_green)

master_shifted_green = np.median(np.asarray(shifted_images_green), axis=0)

savename_green=shift_dir+"master_shifted_green.fits"
fits.writeto(savename_green, master_shifted_green, overwrite=True)

print("Saved master_shifted_green.fits in",shift_dir)


#Master Red
shifted_files_red = [file for file in os.listdir(shift_dir) if "Red" in file]

shifted_images_red = []
for file in shifted_files_red:
    image_red = fits.getdata(shift_dir+file)
    shifted_images_red.append(image_red)

master_shifted_red = np.median(np.asarray(shifted_images_red), axis=0)

savename_red=shift_dir+"master_shifted_red.fits"
fits.writeto(savename_red, master_shifted_red, overwrite=True)

print("Saved master_shifted_red.fits in",shift_dir)
