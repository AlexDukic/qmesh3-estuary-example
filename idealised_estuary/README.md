# Idealised Estuary

Idealised estuary example with one local resolution patch.

## Run Order

1. Regenerate the source geometry shapefiles:
   `cd shapefiles && python3 shapefiles.py`
2. Return to the example folder and generate the mesh with `qmesh3`:
   `cd .. && ~/qmesh3/qmesh/bin/python idealised_mesh_generation_v3.py`

## Notes

- `shapefiles/shapefiles.py` writes `outline.shp` and `resolution_patch.shp`.
- `idealised_mesh_generation_v3.py` is the current mesh-generation entry point for this case.
