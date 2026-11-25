# Cylinder

Flow-past-a-cylinder example with a local refinement region.

## Run Order

1. Regenerate the source geometry shapefiles:
   `cd shapefiles && python3 shapefiles_cylinder.py`
2. Return to the example folder and generate the mesh with `qmesh3`:
   `cd .. && ~/qmesh3/qmesh/bin/python idealised_mesh_generation_3.py`

## Notes

- `shapefiles/shapefiles_cylinder.py` writes the outline, cylinder, and refinement shapefiles used by the mesh script.
- `idealised_mesh_generation_3.py` generates the final mesh in the current `qmesh3` workflow.
