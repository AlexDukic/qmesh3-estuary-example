import os
from pathlib import Path

import qmesh3 as qmesh


def polygonise(line_input, polygon_output, physID=2):
    boundaries = qmesh.vector.Shapes()
    boundaries.fromFile(line_input+'.shp')
    loopShapes = qmesh.vector.identifyLoops(boundaries,
                                            isGlobal=False, defaultPhysID=1000,
                                            fixOpenLoops=True)

    polygonShapes = qmesh.vector.identifyPolygons(loopShapes, smallestNotMeshedArea=400,
                                                  meshedAreaPhysID=physID)
    loopShapes.writeFile(line_input+str("_fixed"))
    polygonShapes.writeFile(polygon_output)

if __name__ == '__main__':
    os.chdir(Path(__file__).resolve().parent)
    # Initialising qgis API
    qmesh.initialise()
    # Treating left section of the domain
    polygonise('left_outline','left_polygon',physID=1)
    # Treating central section of the domain
    polygonise('array_outline','array_polygon',physID=2)
    # Treating right section of the domain
    polygonise('right_outline','right_polygon', physID=1)
