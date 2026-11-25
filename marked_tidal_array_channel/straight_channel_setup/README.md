# Straight Channel Setup

Straight-channel example with a marked central tidal-array region.

## Run Order

1. Regenerate the source geometry shapefiles:
   `cd shapefiles && python3 shapefiles.py`
2. Return to the setup folder and generate the mesh with `qmesh3`:
   `cd .. && ~/qmesh3/qmesh/bin/python idealised_mesh_generation_marked.py`

## Notes

- `shapefiles/shapefiles.py` writes the left, array, and right polygons plus `outline.shp` and `all_polygons.shp`.
- `idealised_mesh_generation_marked.py` is the main mesh-generation script for this setup.
