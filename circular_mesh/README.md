# Circular Mesh

Idealised circular domain example.

## Run Order

1. Regenerate the source geometry shapefile:
   `cd shapefiles && python3 shapefiles_circular.py`
2. Return to the example folder and generate the mesh with `qmesh3`:
   `cd .. && ~/qmesh3/qmesh/bin/python idealised_mesh_generation_3.py`

## Notes

- `shapefiles/shapefiles_circular.py` writes the `outline.shp` input used by the mesh script.
- `idealised_mesh_generation_3.py` builds the mesh and then converts it to a shapefile for inspection in QGIS.
