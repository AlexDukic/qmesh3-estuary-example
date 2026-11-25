"""
Mesh generation example for an idealised channel with inserted array regions;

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
                  inserted_regions,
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
    loopShapes = qmesh.vector.identifyLoops(boundaries,isGlobal=False, defaultPhysID=1000, fixOpenLoops=True)
    polygonShapes = qmesh.vector.identifyPolygons(loopShapes, smallestNotMeshedArea=300, meshedAreaPhysID=1)

    inserted_region_ID = 2
    inserted_region_loops, inserted_region_polygons = [], []
    for i in range(len(inserted_regions)):
        inserted_region_lines = qmesh.vector.Shapes()
        inserted_region_lines.fromFile(inserted_regions[i])
        inserted_region_loops.append(qmesh.vector.identifyLoops(inserted_region_lines, fixOpenLoops=True, extraPointsPerVertex=10))
        inserted_region_polygons.append(qmesh.vector.identifyPolygons(inserted_region_loops[-1],meshedAreaPhysID = inserted_region_ID))
        inserted_region_ID += 1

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

    # Insert marked area
    for i in range(len(inserted_regions)):
        loopShapes, polygonShapes = qmesh.vector.insertRegions(loopShapes, polygonShapes,
                                                               inserted_region_loops[i],
                                                               inserted_region_polygons[i])

    # Set geometry polylines and polygons
    domain.setGeometry(loopShapes, polygonShapes)

    # Specify gradation metric gor gmsh
    domain.setMeshMetricField(meshMetricRaster)

    # Specify coordinate system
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
    In this example we generate a mesh for an idealised channel with inserted array regions.
    """
    print(os.getcwd())
    # Change working directory to folder that contains
    os.chdir("shapefiles/")

    # Name of mesh files
    name = "idealised"

    # Specify model outline
    outline = "outline.shp"

    # Inserted regions
    inserted_regions = ['turbines.shp']

    # Shapefiles that indicate resolution
    resolution_shapefiles = ['turbines_polygon.shp']

    # Specifying the mesh resolution parameters we seek for each of the above shapefiles
    gradation_params = [(50.0, 200.0, 1000.0, 60)]

    # Raster boundary coordinates - can be consistent for all rasters, maximum will be used when these need to
    # be collated for a single mesh metric
    raster_boundaries = [(-100., 2.e5, -100.0, 5e3)]

    # Call mesh generation function.
    generate_mesh(name, outline, inserted_regions, resolution_shapefiles,gradation_params,raster_boundaries,raster_resolution=(300,300))

    # Convert the gmsh *.msh file to a *.shp file for visualisation in qGIS
    convertMesh(name)
