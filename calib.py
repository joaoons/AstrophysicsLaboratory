import numpy as np
import scipy
import matplotlib.pyplot as plt
from astropy.io import fits
import os

dir = "/Users/joaosantos/Documents/AL/26-09/" # directory where fits files are found
mask_dir = "/Users/joaosantos/Documents/AL/26-09/mask/"

blue = [file for file in os.listdir(dir) if "m27" in file and "Blue" in file and "clean" not in file and "mask" not in file]
green = [file for file in os.listdir(dir) if "m27" in file and "Green" in file and "clean" not in file and "mask" not in file]
red = [file for file in os.listdir(dir) if "m27" in file and "Red" in file and "clean" not in file and "mask" not in file]

bias_b= dir+'master_bias.fits' #file names
master_bias = fits.getdata(bias_b)  # data matrices

flat_b= dir+'master_flat_b.fits' #file names
master_flat_b = fits.getdata(flat_b)  # data matrices

flat_r= dir+'master_flat_r.fits' #file names
master_flat_r = fits.getdata(flat_r)  # data matrices

flat_g= dir+'master_flat_g.fits' #file names
master_flat_g = fits.getdata(flat_g)  # data matrices

for file in blue:
   science_blue = fits.getdata(os.path.join(dir,file))
   science_calibrated_blue=(science_blue-master_bias)/master_flat_b

   mask_blue=np.zeros(np.shape(science_calibrated_blue))
   for i in range(len(science_calibrated_blue)):
       for j in range(len(science_calibrated_blue[i])):
           if master_flat_b[i][j]<0.2:
               science_calibrated_blue[i][j]=0
               mask_blue[i][j]=1

   mask_blue=mask_blue.astype(bool)

   #Save Blue
   filename = f"mask_{os.path.splitext(file)[0]}.fits"
   fits.writeto(mask_dir+filename, science_calibrated_blue, overwrite=True)

for file in green:
   science_green = fits.getdata(os.path.join(dir,file))
   science_calibrated_green=(science_green-master_bias)/master_flat_g

   mask_green=np.zeros(np.shape(science_calibrated_green))
   for i in range(len(science_calibrated_green)):
       for j in range(len(science_calibrated_green[i])):
           if master_flat_g[i][j]<0.2:
               science_calibrated_green[i][j]=0
               mask_green[i][j]=1

   mask_green=mask_green.astype(bool)

   #Save Green
   filename = f"mask_{os.path.splitext(file)[0]}.fits"
   fits.writeto(mask_dir+filename, science_calibrated_green, overwrite=True)

for file in red:
   science_red = fits.getdata(os.path.join(dir,file))
   science_calibrated_red=(science_red-master_bias)/master_flat_r

   mask_red=np.zeros(np.shape(science_calibrated_red))
   for i in range(len(science_calibrated_red)):
       for j in range(len(science_calibrated_red[i])):
           if master_flat_r[i][j]<0.2:
               science_calibrated_red[i][j]=0
               mask_red[i][j]=1

   mask_red=mask_red.astype(bool)

   #Save Red
   filename = f"mask_{os.path.splitext(file)[0]}.fits"
   fits.writeto(mask_dir+filename, science_calibrated_red, overwrite=True)