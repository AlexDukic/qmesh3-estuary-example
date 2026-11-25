# Idealised Meshes

Collection of idealised mesh-generation examples built around `qmesh3`.

These cases are small, self-contained examples for generating 2D meshes from
line and polygon shapefiles. Each example folder contains:

- one main Python script that drives the mesh generation
- supporting shapefile-construction scripts where the input geometry is created
  programmatically
- a local `README.md` describing the expected run order for that case

## qmesh3

These examples are intended to be run with `qmesh3` rather than the older
`qmesh` package.

Upstream `qmesh3` repository:

- <https://github.com/qmesh3/qmesh3>

Typical usage in this repository looks like:

```bash
~/qmesh3/qmesh/bin/python circular_mesh/idealised_mesh_generation_3.py
```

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
