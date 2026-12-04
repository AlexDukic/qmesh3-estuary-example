# qmesh3 Estuary Example

This repository contains the Severn Estuary mesh generation example adapted and tested using qmesh3 and Gmsh 4.12.1.

# Purpose

The original estuary example from the UoE HydroComputing mesh examples is verified its compatibility using qmesh3. The objective of this repository is to demonstrate that the estuary workflow is compatible with qmesh3 and can successfully generate a mesh.


# Generated Files

The workflow generates:

meshMetric.nc - mesh metric raster
severn_mesh.geo - Gmsh geometry file
severn_mesh.fld - Gmsh mesh-size field
severn_mesh.msh - final mesh

# Mesh Sensitivity Study

Two mesh configurations were generated:

Mesh	Description
severn_mesh_original.msh	Original mesh generated using the example gradation parameters
severn_mesh_fine.msh	Refined mesh generated using modified gradation parameters to increase mesh resolution by reducing to 1/2 over the coast 






## Notes

- Generated mesh outputs such as `.geo`, `.fld`, `.msh`, mesh-metric rasters,
  and converted mesh shapefiles are not treated as source files here.
- The shared helper in `mesh_utils/` writes meshes in a format that the local
  `qmesh3` workflow can read back reliably.
  
  # Current Configuration

The version of estuary_mesh_generation_3.py in this repository is configured to generate the refined mesh using:

gradation_params = [
(150.0, 10000.0, 3.0),
(250.0, 10000.0, 1.75, 0.002),
(600.0, 10000.0, 1.5, 0.001),
(2000.0, 10000.0, 0.5)
]
# Reproducing the Original Mesh

To regenerate the original mesh, replace the current gradation_params with the original parameter set used in the example and rerun:

python3 estuary_mesh_generation_3.py

