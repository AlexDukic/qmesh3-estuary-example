"""
script to create a function that can be called to make shapefiles
for varying inlet geometries by just inserting w and l.
Used in the shapefiles.py script
"""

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


"""
Creating co-ordinates
"""
def coords(w, l):
    #ocean geometry
    wo = 5000
    lo = 3000
    #lagoon geometry
    # ll = 3873
    ll = 4000
    wl = ll

    A = [0, (wo / 2 - wl / 2)]
    B = [ll, (wo / 2 - wl / 2)]
    C = [ll, (wo / 2 - w / 2)]
    D = [(ll + l), (wo / 2 - w / 2)]
    E = [(ll + l), 0]
    F = [(ll + l + lo), 0]
    G = [(ll + l + lo), wo]
    H = [(ll + l), (wo)]
    I = [(ll + l), (wo / 2 + w / 2)]
    J = [ll, (wo / 2 + w / 2)]
    K = [ll, wo / 2 + wl / 2]
    L = [0, wo / 2 + wl / 2]

    return(A, B, C, D, E, F, G, H, I, J, K, L)

"""
Creating lines
"""
def lines(A, B, C, D, E, F, G, H, I, J, K, L):

    xy_0 = np.round(line_split(A, B, 20), 3)
    xy_1 = np.round(line_split(B, C, 20), 3)
    xy_2 = np.round(line_split(C, D, 20), 3)
    xy_3 = np.round(line_split(D, E, 20), 3)
    xy_4 = np.round(line_split(E, F, 20), 3)
    xy_5 = np.round(line_split(F, G, 20), 3)
    xy_6 = np.round(line_split(G, H, 20), 3)
    xy_7 = np.round(line_split(H, I, 20), 3)
    xy_8 = np.round(line_split(J, I, 20), 3)
    xy_9 = np.round(line_split(J, K, 20), 3)
    xy_10 = np.round(line_split(K, L, 20), 3)
    xy_11 = np.round(line_split(L, A, 20), 3)

    inlet = np.round(line_split(D, I, 20), 3)
    inlet_left = np.round(line_split(C, J, 20), 3)

    return(xy_0, xy_1, xy_2, xy_3, xy_4, xy_5, xy_6, xy_7, xy_8, xy_9, xy_10, xy_11, inlet, inlet_left)

"""
Stringing lines together
"""
def linestring(xy_0, xy_1, xy_2, xy_3, xy_4, xy_5, xy_6, xy_7, xy_8, xy_9, xy_10, xy_11, inlet, inlet_left):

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

    return(L0, L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11, L_divider, L_divider_2)

"""
Callable function to create shapes
Insert inlet width (w) and length (l)
"""
def all_funcs(w, l):
    A, B, C, D, E, F, G, H, I, J, K, L = coords(w, l)
    xy_0, xy_1, xy_2, xy_3, xy_4, xy_5, xy_6, xy_7, xy_8, xy_9, xy_10, xy_11, inlet, inlet_left = lines(A, B, C, D, E, F, G, H, I, J, K, L)
    L0, L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11, L_divider, L_divider_2 = linestring(xy_0, xy_1, xy_2, xy_3, xy_4, xy_5, xy_6,
                                                                                          xy_7, xy_8, xy_9, xy_10, xy_11, inlet, inlet_left)
    return(L0, L1, L2, L3, L4, L5, L6, L7, L8, L9, L10, L11, L_divider, L_divider_2)


if __name__ == '__main__':
    os.chdir(Path(__file__).resolve().parent)


    print("running function.py as PF_connected_subdomains_example file")


    print(all_funcs(200, 1300))
