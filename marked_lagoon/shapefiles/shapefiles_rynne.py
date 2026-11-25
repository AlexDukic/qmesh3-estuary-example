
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
    crs = fiona.crs.from_string(UTM_ZONE30.srs)
    schema_line = {'geometry': 'LineString', 'properties': {'PhysID': 'int'}}
    schema_polygon = {'geometry': 'Polygon', 'properties': {'PhysID': 'int'}}


    # We will create an array of features that we will combine in the end
    # Creating the geometry sides
    xy_0 = np.round(line_split([0,500], [5e3,0], 20), 3)
    xy_1 = np.round(line_split([5e3,0], [5e3,2e3], 20), 3)
    xy_2 = np.round(line_split([5e3, 2e3], [6e3, 2e3], 20), 3)
    xy_3 = np.round(line_split([6e3, 2e3], [6e3, 0], 20), 3)
    xy_4 = np.round(line_split([6e3,0],[8e3, 0], 20), 3)
    xy_5 = np.round(line_split([8e3, 0], [8e3, 5e3], 20), 3)
    xy_6 = np.round(line_split([8e3, 5e3],[6e3, 5e3], 20), 3)
    xy_7 = np.round(line_split([6e3, 5e3], [6e3, 3e3], 20), 3)
    xy_8 = np.round(line_split([5e3, 3e3], [6e3, 3e3], 20), 3)
    xy_9 = np.round(line_split([5e3, 3e3], [5e3,5e3],20),3)
    xy_10 = np.round(line_split([5e3, 5e3], [0, 5e3], 20), 3)
    xy_11 = np.round(line_split([0, 5e3], [0, 0], 20), 3)

    inlet = np.round(line_split([6e3, 2e3], [6e3, 3e3], 20), 3)
    inlet_left = np.round(line_split([5e3, 2e3], [5e3, 3e3], 20), 3)

    # Convert our lines to LineStrings
    L0 = shapely.geometry.LineString(xy_0)
    L1 = shapely.geometry.LineString(xy_1)
    L2 = shapely.geometry.LineString(xy_2)
    L3 = shapely.geometry.LineString(xy_3)
    L4 = shapely.geometry.LineString(xy_4)
    L5 = shapely.geometry.LineString(xy_5)
    L6 = shapely.geometry.LineString(xy_6)
    L7 = shapely.geometry.LineString(xy_7)
    L8 = shapely.geometry.LineString(xy_8)
    L9 = shapely.geometry.LineString(xy_9)
    L10 = shapely.geometry.LineString(xy_10)
    L11 = shapely.geometry.LineString(xy_11)
    L_divider = shapely.geometry.LineString(inlet)
    L_divider_2 = shapely.geometry.LineString(inlet_left)

    # Combinations for preparation of mesh
    # Let's create the polygons for the inner and outer domain

    # 1 -  outer
    create_shapefile([L0, L1, L2, L_divider, L8, L9, L10, L11],schema_line, name="outer.shp")
    outer_line = shapely.geometry.MultiLineString([L0,L1,L2,L_divider,L8,L9,L10,L11])
    outer_polygon = list(polygonize(outer_line))[0]
    create_shapefile([outer_polygon], schema_polygon, name="outer_polygon.shp", physID=[0])

    create_shapefile([L3, L4, L5, L6, L7, L8, L_divider], schema_line, name="inner.shp")
    inner_line = shapely.geometry.MultiLineString([L3, L4, L5, L6, L7, L_divider])
    inner_polygon = list(polygonize(inner_line))[0]

    # 2 - inner
    create_shapefile([inner_polygon], schema_polygon, name="inner_polygon.shp", physID=[1])

    # 3 - Create a shapefile with both polygons, and all lines - avoid duplicate lines, and lines in both subdomains
    # Should have more than 2 coordinates.
    create_shapefile([inner_polygon, outer_polygon], schema_polygon, name="all_polygons.shp", physID=[0,1])
    create_shapefile([L0, L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11, L_divider], schema_line, name="outline.shp")

    # Below we create a patch for refinement within our inlet
    inlet_line = shapely.geometry.MultiLineString([L_divider, L8, L_divider_2, L2])
    inlet_polygon = list(polygonize(inlet_line))[0]
    create_shapefile([inlet_polygon], schema_polygon, name="resolution_patch.shp")

