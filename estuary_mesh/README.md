# Estuary Mesh

Severn Estuary example using the shapefiles already checked into `shapefiles/`.

## Run Order

1. Use the bundled source shapefiles in `shapefiles/`.
2. Generate the mesh with `qmesh3`:
   `~/qmesh3/qmesh/bin/python estuary_mesh_generation_3.py`

## Notes

- There is no geometry-construction script in this folder at the moment; the example uses the existing `Extented_BCM.shp` and gradation shapefiles directly.
- `estuary_mesh_generation_3.py` is the main script to run for this case.

