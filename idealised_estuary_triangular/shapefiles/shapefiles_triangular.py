
import os
from pathlib import Path

import shapely.geometry
import fiona
import fiona.crs
import pyproj
import numpy as np

# Remember to change location of resolution patch to area of interest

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

if __name__ == '__main__': # Will execute if script is run as main module but will not if it is not run as main module
    os.chdir(Path(__file__).resolve().parent)
    """
    In this example we have put together the files for an idealised setup.
    """
    import shapely.geometry
    import fiona
    import fiona.crs
    import pyproj
    import numpy as np


    # Defining projection - we will keep this idealised and
    UTM_ZONE30 = pyproj.Proj(
        proj='utm',
        zone=30,
        datum='WGS84',
        units='m',
        errcheck=True)
    schema = {'geometry': 'LineString', 'properties': {'PhysID':'int'}}
    crs = fiona.crs.from_string(UTM_ZONE30.srs)

    # We will create an array of features that we will combine in the end

    # Creating a loop based on a mathematical equations to get the y coordinate for the estuary sides.
    y_func = lambda x: -35000+(35000/160000)*x # b = 100 is half of the largest width and L = 10 000

    # Creating the bottom of the estuary
    x_0 = np.linspace(0,160000,160)
    y_0 = np.round(y_func(x_0),3)
    xy_0 = np.column_stack([x_0, y_0])
    # Convert to linestring
    bottom = shapely.geometry.LineString(xy_0)

    # Creating the top of the estuary using symmetry
    y_1 = -y_0 # y=0 is the centreline # will have a breadth of 1000m at left boundary
    y_1[-1] =y_0[-1]
    x_1 = x_0.copy()
    xy_1 = np.column_stack([x_1,y_1])
    top = shapely.geometry.LineString(xy_1)

    print(xy_0[-1])
    print(xy_1[-1])
    # left side of the estuary
    xy_l = np.round(line_split(xy_0[0],xy_1[0],100),3)
    left = shapely.geometry.LineString(xy_l)

    # Create our outline
    schema = {'geometry': 'LineString', 'properties': {'PhysID': 'int'}}
    create_shapefile([bottom,top,left],schema, name="outline.shp") # add left boundary if required

    # Create shapefile for increased resolution on the right - let's create a polygon
    # The polygon will contain the minimum resolution within it and will reduce resolution away from it.
    resolution_patch = np.array([[157e3,-34e3],[160e3,-34e3],[160e3,34e3],[157e3,34e3]])
    resolution_polygon = shapely.geometry.Polygon(resolution_patch)
    schema = {'geometry': 'Polygon', 'properties': {'PhysID': 'int'}}
    create_shapefile([resolution_polygon], schema, name="resolution_patch.shp")

