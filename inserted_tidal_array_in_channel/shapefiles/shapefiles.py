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

features = \
    [shapely.geometry.LineString([(0,0),(20000,0)]),
     shapely.geometry.LineString([(20000,0),(20000,4000)]),
     shapely.geometry.LineString([(20000,4000),(0,4000)]),
     shapely.geometry.LineString([(0,4000),(0,0)])]
with fiona.collection("outline.shp", "w", "ESRI Shapefile", schema, crs=crs) as output:
        for i in range(len(features)):
            output.write({'geometry': shapely.geometry.mapping(features[i]), 'properties':{'PhysID':i}})

# x0,y0, x1,y1 = 9900,1900,10100,2100
x0,y0, x1,y1 = 9000,1000,11000,3000
features2 = \
    [shapely.geometry.LineString([(x0,y0),(x1,y0)]),
     shapely.geometry.LineString([(x1,y0),(x1,y1)]),
     shapely.geometry.LineString([(x1,y1),(x0,y1)]),
     shapely.geometry.LineString([(x0,y1),(x0,y0)])]
with fiona.collection("turbines.shp", "w", "ESRI Shapefile", schema, crs=crs) as output:

    for i in range(len(features2)):
        output.write({'geometry': shapely.geometry.mapping(features2[i]), 'properties':{'PhysID':100}})



schema = {'geometry': 'Polygon', 'properties': {'PhysID':'int'}}
with fiona.collection("turbines_polygon.shp", "w", "ESRI Shapefile", schema, crs=crs) as output:
    output.write({'geometry': shapely.geometry.mapping(shapely.geometry.Polygon([(x0,y0),
                                                                                 (x1,y0),
                                                                                 (x1,y1),
                                                                                 (x0,y1)])),
                  'properties':{'PhysID':100}})
