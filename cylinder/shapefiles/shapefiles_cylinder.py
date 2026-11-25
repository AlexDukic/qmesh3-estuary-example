import os
from pathlib import Path

import shapely.geometry
import fiona
import fiona.crs
import pyproj

os.chdir(Path(__file__).resolve().parent)

UTM_ZONE30 = pyproj.Proj(
    proj='utm',
    zone=30,
    datum='WGS84',
    units='m',
    errcheck=True)
schema = {'geometry': 'LineString', 'properties': {'PhysID':'int'}}
crs = fiona.crs.from_string(UTM_ZONE30.srs)

# Outline location
h = 3.8e-2 # cm
D = 6.3e-2 # cm
x_c,y_c = 0.0, 0.0
x0,y0, x1,y1 = -8*h,-8*h, 25*h ,8*h
features = \
    [shapely.geometry.LineString([(x0,y0),(x1,y0)]),
     shapely.geometry.LineString([(x1,y0),(x1,y1)]),
     shapely.geometry.LineString([(x1,y1),(x0,y1)]),
     shapely.geometry.LineString([(x0,y1),(x0,y0)]),
     shapely.geometry.LineString(list(shapely.geometry.Point(x_c,y_c).buffer(D/2.).exterior.coords[0:-1]))]
with fiona.collection("outline_s2.shp", "w", "ESRI Shapefile", schema, crs=crs) as output:
        for i in range(len(features)):
            output.write({'geometry': shapely.geometry.mapping(features[i]), 'properties':{'PhysID':i+1}})

# Creating array shapefiles to introduce it as subdomain
# x_a0,y_a0, x_a1,y_a1 = x1/4.0, y1/10., 2 * x1/4., y1-y1/10.
x_a0,y_a0, x_a1,y_a1 = -3*h,-3*h, 10*h ,3*h
features2 = \
    [shapely.geometry.LineString([(x_a0,y_a0),(x_a1,y_a0)]),
     shapely.geometry.LineString([(x_a1,y_a0),(x_a1,y_a1)]),
     shapely.geometry.LineString([(x_a1,y_a1),(x_a0,y_a1)]),
     shapely.geometry.LineString([(x_a0,y_a1),(x_a0,y_a0)])]

with fiona.collection("refinement_plot_s2.shp", "w", "ESRI Shapefile", schema, crs=crs) as output:
    for i in range(len(features2)):
        output.write({'geometry': shapely.geometry.mapping(features2[i]), 'properties':{'PhysID':100}})

# Creating array_polygon to have a consistent gradation
schema = {'geometry': 'Polygon', 'properties': {'PhysID':'int'}}
with fiona.collection("refinement_polygon_s2.shp", "w", "ESRI Shapefile", schema, crs=crs) as output:
    output.write({'geometry': shapely.geometry.mapping(shapely.geometry.Polygon([(x_a0,y_a0),(x_a1,y_a0),
                                                                                 (x_a1,y_a1),(x_a0,y_a1)])),
                  'properties':{'PhysID':100}})

# Creating shapefile of cylinder for increased gradation
features3 = \
    [shapely.geometry.LineString(list(shapely.geometry.Point(x_c,y_c).buffer(D/2.).exterior.coords[0:-1]))]

schema = {'geometry': 'LineString', 'properties': {'PhysID':'int'}}
with fiona.collection("cylinder.shp", "w", "ESRI Shapefile", schema, crs=crs) as output:
    for i in range(len(features3)):
        output.write({'geometry': shapely.geometry.mapping(features3[i]), 'properties': {'PhysID': i}})
