# Semi-Idealised Setup

Semi-idealised channel example using the source shapefiles already stored in `shapefiles/`.

## Run Order

1. Use the checked-in source shapefiles in `shapefiles/`.
2. If you need to rebuild the helper polygon shapefiles from the line inputs, run:
   `cd shapefiles && ~/qmesh3/qmesh/bin/python correcting_order.py`
3. Return to the setup folder and generate the mesh with `qmesh3`:
   `cd .. && ~/qmesh3/qmesh/bin/python idealised_mesh_generation_marked.py`

## Notes

- There is no single geometry-construction script here; the base outline and polygon shapefiles are already included.
- `shapefiles/correcting_order.py` is only needed when the left, array, or right polygon helpers need to be regenerated.
