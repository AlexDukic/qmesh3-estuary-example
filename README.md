# qmesh3 Estuary Example

This repository contains the Severn Estuary mesh generation example adapted and tested using qmesh3 and Gmsh 4.12.1.

# Purpose

The original estuary example from the UoE HydroComputing mesh examples was run and verified using qmesh3. The objective of this repository is to demonstrate that the estuary workflow is compatible with qmesh3 and can successfully generate a mesh.

## qmesh3

The example is intended to be run with `qmesh3` rather than the older
`qmesh` package.

Upstream `qmesh3` repository:

- <https://github.com/qmesh3/qmesh3>

Typical usage in this repository looks like:

```bash
~/qmesh3/qmesh/bin/python circular_mesh/idealised_mesh_generation_3.py
```
# Generated Files

The workflow generates:

meshMetric.nc - mesh metric raster
severn_mesh.geo - Gmsh geometry file
severn_mesh.fld - Gmsh mesh-size field
severn_mesh.msh - final mesh

# Mesh Sensitivity Study

Two mesh configurations were generated:

Mesh	Description
severn_mesh_original.msh	Original mesh generated using the example gradation parameters
severn_mesh_fine.msh	Refined mesh generated using modified gradation parameters to increase mesh resolution by reducing to 1/2 over the coast 


## Test all examples

The test runner executes every mesh-generation example in an isolated temporary
copy of the repository, so generated mesh files do not alter your working tree.
Use the Python interpreter from your qmesh3 installation:

```bash
python3 tools/run_examples.py --python ~/qmesh3/qmesh/bin/python
```

Use `--case circular_mesh` to run one example, `--list` to see the available
names, or `--keep-workspace` to retain generated files for debugging.

The same end-to-end checks are available through pytest. They automatically
skip when qmesh3 is not installed; select them explicitly with:

```bash
QMESH_PYTHON=~/qmesh3/qmesh/bin/python pytest -m integration
```

## Repository Layout

- `circular_mesh/`, `cylinder/`, `idealised_estuary/`, and the other case
  folders contain individual example setups
- `mesh_utils/` contains shared helper code used by several examples to smooth
  over `gmsh` / `qmesh3` compatibility details

## Running An Example

1. Open the README for the example you want to run.
2. If the example has a shapefile-construction script, run that first.
3. Run the main mesh-generation script with the `qmesh3` interpreter.

For example:

```bash
cd circular_mesh/shapefiles
python3 shapefiles_circular.py
cd ..
~/qmesh3/qmesh/bin/python idealised_mesh_generation_3.py
```

## Notes

- Generated mesh outputs such as `.geo`, `.fld`, `.msh`, mesh-metric rasters,
  and converted mesh shapefiles are not treated as source files here.
- The shared helper in `mesh_utils/` writes meshes in a format that the local
  `qmesh3` workflow can read back reliably.
  # Current Configuration

The version of estuary_mesh_generation_3.py in this repository is configured to generate the refined mesh using:

gradation_params = [
(150.0, 10000.0, 3.0),
(250.0, 10000.0, 1.75, 0.002),
(600.0, 10000.0, 1.5, 0.001),
(2000.0, 10000.0, 0.5)
]
# Reproducing the Original Mesh

To regenerate the original mesh, replace the current gradation_params with the original parameter set used in the example and rerun:

python3 estuary_mesh_generation_3.py

