# Inserted Tidal Array Line

Idealised channel example with a marked line-style tidal-array region.

## Run Order

1. Regenerate the source geometry shapefiles:
   `cd shapefiles && python3 shapefiles.py`
2. Return to the example folder and generate the mesh with `qmesh3`:
   `cd .. && ~/qmesh3/qmesh/bin/python idealised_mesh_generation_marked_3.py`

## Notes

- `shapefiles/shapefiles.py` writes the outline, subdomain polygons, and the refinement line shapefile.
- `idealised_mesh_generation_marked_3.py` is the main mesh-generation script for this case.
