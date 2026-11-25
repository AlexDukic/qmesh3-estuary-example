# Idealised Estuary Triangular

Triangular idealised estuary example.

## Run Order

1. Regenerate the source geometry shapefiles:
   `cd shapefiles && python3 shapefiles_triangular.py`
2. Return to the example folder and generate the mesh with `qmesh3`:
   `cd .. && ~/qmesh3/qmesh/bin/python idealised_mesh_generation.py`

## Notes

- `shapefiles/shapefiles_triangular.py` writes the triangular outline and refinement patch.
- `idealised_mesh_generation.py` is the main `qmesh3` mesh script for this example.
