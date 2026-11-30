# Estuary Mesh

Severn Estuary example using the shapefiles already checked into `shapefiles/`.

## Run Order

1. Use the bundled source shapefiles in `shapefiles/`.
2. Generate the mesh with `qmesh3`:
   `~/qmesh3/qmesh/bin/python estuary_mesh_generation_3.py`

## Notes

- There is no geometry-construction script in this folder at the moment; the example uses the existing `Extented_BCM.shp` and gradation shapefiles directly.
- `estuary_mesh_generation_3.py` is the main script to run for this case.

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
