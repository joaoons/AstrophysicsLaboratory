import numpy as np
from astropy.modeling.models import Gaussian2D
from photutils.datasets import make_noise_image
import matplotlib.pyplot as plt
from astropy.io import fits
from photutils.isophote import EllipseGeometry
from photutils.aperture import EllipticalAperture
from astropy.visualization import ZScaleInterval

#data=fits.getdata("/Users/joaosantos/Documents/AL/26-09/clean/clean_blue.fits")
data=fits.getdata("/Users/joaosantos/Downloads/clear_master_shifted_green_wcs.fits")

zscale = ZScaleInterval()
vmin, vmax = zscale.get_limits(data)

geometry = EllipseGeometry(x0=850, y0=470, sma=250, eps=0.5, pa=30.0 * np.pi / 180.0) #give an initial guess for the isophote
aper = EllipticalAperture((geometry.x0, geometry.y0), geometry.sma, geometry.sma * (1 - geometry.eps), geometry.pa)
plt.imshow(data, origin='lower', cmap='gray', vmin=vmin, vmax=vmax)
aper.plot(color='white')
plt.show() 


from photutils.isophote import Ellipse
ellipse = Ellipse(data, geometry)
isolist = ellipse.fit_image() #this returns a list of the fitted isophotes. you can check everything thats returned by looking at the IsophoteList object documentation
print(isolist.to_table())

#Example of plots

plt.errorbar(isolist.sma,isolist.intens,yerr=isolist.int_err)
plt.xlabel("Semi Major Axis (Pix)")
plt.ylabel("Intensity")

plt.show()


#Plot some of the fitted isophotes

plt.imshow(data, origin='lower')
for i in range(5):
  aper = EllipticalAperture((isolist.x0[i*10+1], isolist.y0[i*10+1]), isolist.sma[i*10+1], isolist.sma[i*10+1] * (1 - isolist.eps[i*10+1]), isolist.pa[i*10+1])
  aper.plot(color='white')
plt.show()

#Building a Model Image

from photutils.isophote import build_ellipse_model
model_image = build_ellipse_model(data.shape, isolist)
plt.imshow(model_image)
plt.show()
"""
#Plot the residual
residual = data - model_image
plt.imshow(residual)
"""