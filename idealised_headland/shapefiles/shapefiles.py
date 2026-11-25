
import os
from pathlib import Path

import shapely.geometry
import fiona
import fiona.crs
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
    schema_line = {'geometry': 'LineString', 'properties': {'PhysID': 'int'}}
    schema_polygon = {'geometry': 'Polygon', 'properties': {'PhysID': 'int'}}
    crs = fiona.crs.from_string(UTM_ZONE30.srs)

    xy = []
    # We will create an array of features that we will combine in the end

    x_0 = np.linspace(0,36/2. - 0.05, 100)
    y_0 = np.zeros(100)
    xy.append(np.column_stack([x_0, y_0]))

    x_1 = np.full(30, 36/2.-0.05)
    y_1 = np.linspace(0,5.5,30)
    xy.append(np.column_stack([x_1, y_1]))

    x_2 = np.linspace(36/2-0.05,36/2+0.05,2)
    y_2 = np.full(2,5.5)
    xy.append(np.column_stack([x_2,y_2]))

    x_3 = np.full(30, 36/2.+0.05)
    y_3 = np.linspace(5.5,0,30)
    xy.append(np.column_stack([x_3, y_3]))

    x_4 = np.linspace(36/2.+0.05, 36,100)
    y_4 = np.zeros(100)
    xy.append(np.column_stack([x_4, y_4]))

    x_5 = np.full(5, 36)
    y_5 = np.linspace(0,2,5)
    xy.append(np.column_stack([x_5, y_5]))

    x_6 = np.full(100, 36)
    y_6 = np.linspace(2,19,100)
    xy.append(np.column_stack([x_6, y_6]))

    x_7 = np.linspace(36,0,100)
    y_7 = np.full(100,19)
    xy.append(np.column_stack([x_7, y_7]))

    x_8 = np.zeros(100)
    y_8 = np.linspace(19,2,100)
    xy.append(np.column_stack([x_8, y_8]))

    x_9 = np.zeros(5)
    y_9 = np.linspace(2,0,5)
    xy.append(np.column_stack([x_9, y_9]))

    L = []
    for item in xy:
        L.append(shapely.geometry.LineString(item))

    create_shapefile(L, schema_line, name="outline.shp")


