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
x_c,y_c = 0., 0.
r = 1e3
features = \
    [shapely.geometry.LineString(list(shapely.geometry.Point(x_c,y_c).buffer(r).exterior.coords))]
with fiona.collection("outline.shp", "w", "ESRI Shapefile", schema, crs=crs) as output:
        for i in range(len(features)):
            output.write({'geometry': shapely.geometry.mapping(features[i]), 'properties':{'PhysID':i+1}})
