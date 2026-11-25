
import os
from pathlib import Path

import shapely.geometry
import fiona
import fiona.crs
from shapely.ops import polygonize, linemerge
import pyproj
import numpy as np


def line_split(start, end, total_points):
    """
    Split a line based on two coordinates
    :param start: starting coordinate
    :param end: ending coordinate
    :param total_points: points added
    :return:
    """
    x_delta = (end[0] - start[0]) / float(total_points-1)
    y_delta = (end[1] - start[1]) / float(total_points-1)
    points = []
    for i in range(1, int(total_points-1)):
        points.append([start[0] + i * x_delta, start[1] + i * y_delta])
    return np.array([start] + points + [end])


def create_shapefile(features, schema, name="shapefile.shp", physID=None):
    """
    Create shapefile
    :param features: features included in the final shapefile
    :param name: Name of shapefile
    :param physID: array equal to the number of features to specify physID
    :return:
    """
    with fiona.collection(name, "w", "ESRI Shapefile", schema, crs=crs) as output:
        for i in range(len(features)):
            if physID==None: output.write({'geometry': shapely.geometry.mapping(features[i]), 'properties':{'PhysID':i}})
            else: output.write({'geometry': shapely.geometry.mapping(features[i]), 'properties':{'PhysID':physID[i]}})



if __name__ == '__main__':
    os.chdir(Path(__file__).resolve().parent)
    """
    In this example we have put together the files for an idealised setup of an array occupying the full width of the 
    channel.
    """
    import shapely.geometry
    import fiona
    import fiona.crs
    import pyproj
    import numpy as np


    # Defining projection - we will keep this idealised and in m
    UTM_ZONE30 = pyproj.Proj(
        proj='utm',
        zone=30,
        datum='WGS84',
        units='m',
        errcheck=True)
    crs = fiona.crs.from_string(UTM_ZONE30.srs)
    schema_line = {'geometry': 'LineString', 'properties': {'PhysID': 'int'}}
    schema_polygon = {'geometry': 'Polygon', 'properties': {'PhysID': 'int'}}


    # Channel dimensions

    # width of array
    B = 10000
    L = 120000
    L_a = 5000

    # We will create an array of features that we will combine in the end
    # Creating the geometry sides
    xy =[
        # Left rectangle
        np.round(line_split([0, 0], [L/2 - L_a / 2, 0], 20), 3),
        np.round(line_split([L / 2 - L_a / 2, 0], [L / 2 - L_a / 2, B], 20), 3),
        np.round(line_split([L / 2 - L_a / 2, B], [0, B], 20), 3),
        np.round(line_split([0, B], [0, 0], 20), 3),
        # Mid section (array)
        np.round(line_split([L /2 - L_a /2,0 ], [L / 2 + L_a / 2, 0], 20), 3),
        np.round(line_split([L / 2 + L_a / 2, 0], [L / 2 + L_a / 2, B], 20), 3),
        np.round(line_split([L / 2 + L_a / 2, B], [L / 2 - L_a / 2, B], 20), 3),
        np.round(line_split([L / 2 - L_a / 2, B], [L / 2 - L_a / 2, 0], 20), 3),
        # Right rectangle
        np.round(line_split([L / 2 + L_a / 2, 0], [L, 0], 20), 3),
        np.round(line_split([L, 0], [L, B], 20), 3),
        np.round(line_split([L, B], [L / 2 + L_a / 2, B], 20), 3),
        np.round(line_split([L / 2 + L_a / 2, B], [L / 2 + L_a / 2, 0], 20), 3),
    ]

    L = []
    for item in xy:
        L.append(shapely.geometry.LineString(item))
    print(L)

    # Create outline.shp - careful to avoid duplicate lines L[7]=L[2], L[11]=L[5]


    # Left polygon
    create_shapefile([L[0],L[1],L[2],L[3]], schema_line, name="left.shp")
    left_line = shapely.geometry.MultiLineString([L[0],L[1],L[2],L[3]])
    print(left_line)
    left_polygon = list(polygonize(left_line))[0]
    create_shapefile([left_polygon], schema_polygon, name="left_polygon.shp", physID=[0])

    # central array
    create_shapefile([L[4],L[5],L[6],L[7]], schema_line, name="array.shp")
    array_line = shapely.geometry.MultiLineString([L[4],L[5],L[6],L[7]])
    array_polygon = list(polygonize(array_line))[0]
    create_shapefile([array_polygon], schema_polygon, name="array_polygon.shp", physID=[1])

    # Right polygon
    create_shapefile([L[8],L[9],L[10],L[11]], schema_line, name="right.shp")
    right_line = shapely.geometry.MultiLineString([L[8],L[9],L[10],L[11]])
    right_polygon = list(polygonize(right_line))[0]
    create_shapefile([right_polygon], schema_polygon, name="right_polygon.shp", physID=[0])

    # Should have more than 2 coordinates.
    create_shapefile([left_polygon, array_polygon, right_polygon], schema_polygon, name="all_polygons.shp", physID=[0,1,0])
    create_shapefile([L[0],L[1],L[2],L[3],L[4],L[5],L[6],L[8],L[9],L[10]], schema_line, name="outline.shp")

