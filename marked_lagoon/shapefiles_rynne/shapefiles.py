"""
Script to create shapefiles for idealised geometry
Change inlet width (w) and length (l)
Change output directory
"""

import shapely.geometry
import fiona.crs
from shapely.ops import polygonize, linemerge
import os
from pathlib import Path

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
    import shape_func_edit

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

    """
    Inlet dimensions
    """

    w_array = np.array([100, 200, 600, 200, 50, 1000, 1300, 200, 200, 200, 200])
    l_array = np.array([1300, 1300, 1300, 2600, 1300, 1300, 1300, 200, 800, 5200, 7800])

    dir = []
    for i in range(w_array.shape[0]):
        dir.append(str(w_array[i])+"x"+str(l_array[i]))

    for i in range(11):
        w = w_array[i]
        l = l_array[i]

        dr = dir[i]
        outputdir = dr
        if not os.path.exists(outputdir): os.makedirs(outputdir)

        os.chdir(outputdir)
        print('making shapefiles')
        print(outputdir)

        L0, L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11, L_divider, L_divider_2 = shape_func_edit.all_funcs(w, l)

        """       
        Combinations in preparation of mesh generation, 
        creating the polygons for the inner and outer domain
        """

        create_shapefile([L0, L1, L2, L_divider, L8, L9, L10, L11], schema_line, name="inner.shp")
        inner_line = shapely.geometry.MultiLineString([L0, L1, L2, L_divider, L8, L9, L10, L11])
        inner_polygon = list(polygonize(inner_line))[0]
        create_shapefile([inner_polygon], schema_polygon, name="inner_polygon.shp", physID=[0])

        create_shapefile([L3, L4, L5, L6, L7, L_divider], schema_line, name="outer.shp")
        outer_line = shapely.geometry.MultiLineString([L3, L4, L5, L6, L7, L_divider])
        outer_polygon = list(polygonize(outer_line))[0]

        # 2 - outer
        create_shapefile([outer_polygon], schema_polygon, name="outer_polygon.shp", physID=[1])

        # 3 - Create a shapefile with both polygons, and all lines - avoid duplicate lines, and lines in both subdomains
        # Should have more than 2 coordinates.
        create_shapefile([inner_polygon, outer_polygon], schema_polygon, name="all_polygons.shp", physID=[0,1])
        create_shapefile([L0, L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11, L_divider], schema_line, name="outline.shp")

        # Below we create a patch for refinement within our inlet
        inlet_line = shapely.geometry.MultiLineString([L_divider, L8, L_divider_2, L2])
        inlet_polygon = list(polygonize(inlet_line))[0]
        create_shapefile([inlet_polygon], schema_polygon, name="resolution_patch.shp")
        os.chdir('../')
