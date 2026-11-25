# Idealised Headland

Idealised headland example with a refinement region around the headland.

## Run Order

1. Regenerate the source geometry shapefiles:
   `cd shapefiles && python3 shapefiles.py`
2. Optionally regenerate the example bathymetry raster:
   `python3 bathymetry.py`
3. Return to the example folder and generate the mesh with `qmesh3`:
   `cd .. && ~/qmesh3/qmesh/bin/python idealised_mesh_generation.py`

## Notes

- `shapefiles/shapefiles.py` writes the outline and `resolution_headland.shp`.
- `shapefiles/bathymetry.py` creates `bathy.nc`; it is a helper dataset and is not required by the mesh script itself.
- `idealised_mesh_generation.py` is the main mesh-generation script.
