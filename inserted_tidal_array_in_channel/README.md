# Inserted Tidal Array In Channel

Idealised channel example with an inserted tidal-array subregion.

## Run Order

1. Regenerate the source geometry shapefiles:
   `cd shapefiles && python3 shapefiles.py`
2. Return to the example folder and generate the mesh with `qmesh3`:
   `cd .. && ~/qmesh3/qmesh/bin/python idealised_mesh_generation_3.py`

## Notes

- `shapefiles/shapefiles.py` writes the domain outline, inserted-region lines, and the polygon used for mesh refinement.
- `idealised_mesh_generation_3.py` inserts the marked region into the domain before meshing.
