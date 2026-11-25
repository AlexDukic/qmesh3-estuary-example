# Marked Lagoon

Lagoon examples with marked subdomains. This folder contains a standard setup and a Rynne-parameterised setup.

## Standard Setup

1. Regenerate the standard source shapefiles:
   `cd shapefiles && python3 shapefiles.py`
2. Return to the example folder and run:
   `cd .. && ~/qmesh3/qmesh/bin/python idealised_mesh_generation_marked.py`

## Rynne Setup

1. Regenerate the parameterised shapefiles:
   `cd shapefiles_rynne && python3 shapefiles.py`
2. Return to the example folder and run:
   `cd .. && ~/qmesh3/qmesh/bin/python idealised_mesh_generation_marked_rynne.py`

## Notes

- `shapefiles_rynne/shapefiles.py` creates the family of geometry folders such as `200x1300/`.
- `idealised_mesh_generation_marked_rynne.py` currently uses `shapefiles_rynne/200x1300/` unless you change the `dimensions` setting in the script.
