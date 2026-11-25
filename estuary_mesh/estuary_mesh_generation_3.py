"""
Mesh generation example for the Severn Estuary;

To be adapted for other examples

the folder shapefiles containes all the necessary files from qGIS to describe the geometry we wish to model
the function generate_mesh calls qmesh; we feed into the necessary inputs based on the mesh characteristics
as described below

"""

import sys
import os
from pathlib import Path

import qmesh3 as qmesh

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from mesh_utils import write_compatible_gmsh_mesh

def generate_mesh(name,
                  outline,
                  resolution_shapefiles,
                  gradation_params,
                  raster_boundaries=(-5.2, 1.73, 48.4, 51.2),
                  raster_resolution=(800.,800.),
                  raster_file=None,
                  coordinate_system='EPSG:32630',):
    """
    Mesh generation

    :param outline: Shapefile for outline file destination.
    :param resolution_arrays: Shapefiles that specify resolution characteristics
    :param raster_boundaries: Boundaries for raster generated that is used to specify resolution - this is based on the
                              input file projection
    :param raster_resolution: Resolution of raster, the larger the value, the greater the computational time
                              units are pixels
    :param raster_file: Specify a raster_file rather than generate from scratch
    :return:
    """

    # Initialising qgis API
    qmesh.initialise()

    # Reading outline, and converting to polylines and polygon shapes to communicate with qGIS
    boundaries = qmesh.vector.Shapes()
    boundaries.fromFile(outline)
    boundaries.changeCoordRefSystem(coordinate_system)
    loopShapes = qmesh.vector.identifyLoops(boundaries,isGlobal=False, defaultPhysID=1000, fixOpenLoops=True)
    polygonShapes = qmesh.vector.identifyPolygons(loopShapes, smallestNotMeshedArea=300, meshedAreaPhysID=1)

    # Create raster for mesh gradation for increased resolution around regions of interest highlighted by shapefiles
    # Iteratively create these rasters and store the associated qmesh objects in a list
    gradation = []
    if raster_file is None:
        for i in range(len(resolution_shapefiles)):
            print(raster_boundaries[i],raster_resolution,gradation_params[i])
            boundary_shapefiles = qmesh.vector.Shapes()
            boundary_shapefiles.fromFile(resolution_shapefiles[i])
            gradation.append(qmesh.raster.meshMetricTools.gradationToShapes())
            gradation[-1].setShapes(boundary_shapefiles)
            gradation[-1].setRasterBounds(*raster_boundaries[i])
            gradation[-1].setRasterResolution(*raster_resolution)
            gradation[-1].setGradationParameters(*gradation_params[i])
            gradation[-1].calculateLinearGradation()
            # gradation[-1].writeNetCDF('grad_'+str(i)+'.nc') # Output netCDF4 format raster

        if len(gradation) == 1:
            # If we only have one shapefile that defines the resolution, then use only that one to define our raster
            meshMetricRaster = gradation[0]
        else:
            # Mix all the information from multiple shapefiles to create a single raster that encompasses all
            # information
            meshMetricRaster = qmesh.raster.meshMetricTools.minimumRaster(gradation) #grad_0

        # Export raster that defines the resolution; this can be used directly later instead of being regenerated
        meshMetricRaster.writeNetCDF('meshMetric.nc')

    else:
        # Read in existing mesh gradation raster
        meshMetricRaster =qmesh.raster.meshMetricTools.gradationToShapes()
        meshMetricRaster.fromFile(raster_file)

    # Create domain object and write gmsh files.
    domain = qmesh.mesh.Domain()

    # Set geometry polylines and polygons
    domain.setGeometry(loopShapes, polygonShapes)

    # Specify gradation metric gor gmsh
    domain.setMeshMetricField(meshMetricRaster)

    # Spefify coordinate system
    domain.setTargetCoordRefSystem(coordinate_system, fldFillValue=1000.0)

    geo_filename = name + '.geo'
    fld_filename = name + '.fld'
    msh_filename = name + '.msh'

    write_compatible_gmsh_mesh(domain, geo_filename, fld_filename, msh_filename)


def convertMesh(name):
    """
    Generates a shapefile based on the mesh. Useful for visualisation in QGIS
    :param name: Name of mesh file that needs to be converted to *.shp
    :return:
    """
    mesh = qmesh.mesh.Mesh()
    mesh.readGmsh( name + '.msh', 'EPSG:32630')
    mesh.writeShapefile(name)


if __name__ == '__main__':
    os.chdir(Path(__file__).resolve().parent)
    """
    In this example we generate a mesh for the Severn Estuary.
    """
    print(os.getcwd())
    # Change working directory to folder that contains
    os.chdir("shapefiles/")

    # Name of mesh files
    name = "severn_mesh"

    # Specify model outline
    outline = "Extented_BCM.shp"

    # Shapefiles that indicate resolution
    resolution_shapefiles = ['grad_isl.shp',
                             'grad_100.shp',
                             'grad_200.shp',
                             'grad_500.shp',]

    # Specifying the mesh resolution parameters we seek for each of the above shapefiles
    gradation_params = [(150.0, 10000.0, 3.0),
                        (250.0, 10000.0, 1.75,0.002),
                        (600.0, 10000.0, 1.5, 0.001),
                        (2000.0, 10000.0, 0.5)]

    # Raster boundary coordinates - can be consistent for all rasters, maximum will be used when these need to
    # be collated for a single mesh metric
    raster_boundaries = [(-8.0, -2.0, 50.0, 53.0),
                         (-8.0, -2.0, 50.0, 53.0),
                         (-8.0, -2.0, 50.0, 53.0),
                         (-8.0, -2.0, 50.0, 53.0)]
    # Call mesh generation function.
    generate_mesh(name,outline, resolution_shapefiles,gradation_params,raster_boundaries,raster_resolution=(800,800))

    # Convert the gmsh *.msh file to a *.shp file for visualisation in qGIS
    # convertMesh(name)
