import os
from pathlib import Path

import numpy as np
from pyproj import CRS
import netCDF4 as nc4

os.chdir(Path(__file__).resolve().parent)

CRS_32630 = CRS.from_epsg(32630)
CRS_wkt = CRS_32630.to_wkt(pretty=False)

# create grid
x_grid = np.linspace(-0.1, 36.1, 300)
y_grid = np.linspace(-0.1, 19.1, 200)
X, Y = np.meshgrid(x_grid, y_grid, indexing='ij')

raster = np.where(Y<10., -1/20 * (Y-10) -0.48, -0.48)
slope1= np.where(X<36.5/2, 0.08-1/5 *(36.5/2-X), -np.infty)
slope1 = np.where(Y<5.5,slope1,-np.infty)
slope2= np.where(X>36.5/2, 0.08-1/5 *(X-36.5/2), -np.infty)
slope2 = np.where(Y<5.5,slope2,-np.infty)
slopes = np.where(slope1>slope2,slope1, slope2)
comb_raster =  np.where(raster>slopes, raster,slopes)
cone_r0 = 5.; cone_x0 = 36.5/2; cone_y0 =5.5
cone = 0.08 - np.sqrt((X-cone_x0)**2 + (Y-cone_y0)**2)/cone_r0
bathymetry_raster = np.where(comb_raster>cone, comb_raster,cone)


# --- Open NetCDF file to write on
with nc4.Dataset('bathy.nc', 'w', format='NETCDF4') as ds:
    # --- Initialize the dimensions of the dataset
    dim_time = ds.createDimension('time', None)
    dim_x = ds.createDimension('X', X.shape[0])
    dim_y = ds.createDimension('Y', Y.shape[1])


    # --- Create the corresponding variables for the dimensions
    time = ds.createVariable('time', np.float32, 'time')
    y = ds.createVariable('Y', np.float32, 'Y')
    y.units = ['m_north']
    y.axis = ['Y']
    y.standard_name = ['latitude']
    x= ds.createVariable('X', np.float32, 'X')
    x.units = ['m_east']
    x.axis = ['X']
    x.standard_name = ['longitude']

    # --- Fill with 1D (!) arrays of xi/yi, as the meshgrid returns 2D arrays...
    time[:] = 0
    y[:] = Y[0, :]
    x[:] = X[:, 0]

    # --- Create a coordinate reference system
    crs = ds.createVariable('CRS', 'c')
    crs.spatial_ref = CRS_wkt

    # --- Ready the Temperature data field
    value = ds.createVariable('z', np.float32, ('time', 'X', 'Y'))

    value.grid_mapping = 'CRS'  # the crs variable name
    value.grid_mapping_name = 'y_x'

    # --- Fill with values
    value[0, :, :] = bathymetry_raster


