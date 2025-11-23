## load Libraires
import numpy as np
import os
from astropy.io import fits
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
import astropy.units as u
from astropy.table import Table
from scipy import interpolate
from shapely.geometry import LineString, Point
from astropy.stats import sigma_clipped_stats
import requests,io
from photutils.aperture import aperture_photometry, CircularAnnulus, CircularAperture
from photutils.background import Background2D
from photutils.background import MedianBackground
from astropy.stats import SigmaClip
from photutils.utils import calc_total_error

## Load image
dir="/Users/joaosantos/Downloads/"
fits1 = fits.open(dir+"clear_master_shifted_green_wcs.fits")
#dir="/Users/joaosantos/Documents/AL/26-09/clean/"
#fits1 = fits.open(dir+"clean_blue.fits")
head = fits1[0].header
image = fits1[0].data

edir="/Users/joaosantos/Documents/AL/26-09/clean/"
erimage = fits.getdata(edir+"erimage_green.fits")

## Estimate position with an initial position guess of the star with centroid
pos_guess = [262,80]   ## initial guess (x,y) (CHANGE TO YOUR STAR POSITION!)
from photutils.centroids import centroid_com, centroid_2dg  #load centroid libraries
img = image[pos_guess[1]-20:pos_guess[1]+20,pos_guess[0]-20:pos_guess[0]+20]#select subportion of 60x60 image
plt.imshow(img,origin='lower')
position = centroid_com(img)+pos_guess-[20,20]
print(position)

## Get several apertures for one star position (you could have more positions)
from photutils.aperture import CircularAperture
radii = np.arange(3,31)  # radii (pix) of circular apertures
aperture = [CircularAperture(position, r=r) for r in radii] # define circular apertures

## Perform aperture photometry (sum of all pixels within aperture) SUBTRACTING first background found previously
phot_table = aperture_photometry(image, aperture,error=erimage)
print(phot_table)  ## print table
y = np.asarray([phot_table['aperture_sum_'+str(i)] for i in np.arange(0,radii.size)],dtype=float)
ery = np.asarray([phot_table['aperture_sum_err_'+str(i)] for i in np.arange(0,radii.size)],dtype=float)
y=np.reshape(y, (len(y),))
ery=np.reshape(ery, (len(ery),))
print(ery)

## Plot both: curve growth and image with apertures
from astropy.visualization import simple_norm
fig,ax = plt.subplots(3,figsize=(9,10))
norm = simple_norm(img,'log',percent=99.)
ax[0].imshow(image,norm=norm,cmap='viridis', aspect=1, interpolation='nearest')
ax[0].scatter(position[0],position[1],color='red',marker='x')
for r in radii:
  circle = plt.Circle(position,r,color='green',fill=False)
  ax[0].add_artist(circle)
ax[0].set_xlim([position[0]-35,position[0]+35])
ax[0].set_ylim([position[1]-35,position[1]+35])
# plot curve of growth
ax[1].errorbar(radii,y,yerr=ery,fmt='o')
ax[1].set_xlabel('aperture radius (pix)')
ax[1].set_ylabel('flux inside aperture')
# plot flux/fluxerr (S/N)
ax[2].errorbar(radii,y/ery,fmt='o')
ax[2].set_xlabel('aperture radius (pix)')
ax[2].set_ylabel('flux/fluxerr')
plt.show()


## Final flux and error at a given radius. All stars in the same image should have SAME radius
radius = 12 # (CHANGE TO YOUR RADIUS!) -choose radius (here large radius since curve of growth is nice -it has an asymptotic value- but if not take a smaller radius where S/N is high, i.e ~16 in this example)
flux = y[np.round(radii) == np.round(radius)]
error = ery[np.round(radii) == np.round(radius)]
#print("    Star flux (counts): %f +/- %f" %(flux,error))
#print("    Star flux (counts) per second: %f +/- %f" %(flux/head['EXPTIME'],error/head['EXPTIME']))