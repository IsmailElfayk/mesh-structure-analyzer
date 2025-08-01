## Usage Guide (Python Version)

### Step 1: Generate Triangle Mesh Files

First, generate mesh files using the [Triangle](https://www.cs.cmu.edu/~quake/triangle.html) program, which takes a `.poly` file as input.

**Example Triangle command:**

```bash
triangle -p -D -q30a0.01ne square.poly
```

**Common Triangle options:**

* `-p`: Reads a .poly file
* `-D`: Conforming Delaunay triangulation
* `-q`: Quality mesh generation with minimum angle constraint
* `-a`: Maximum triangle area constraint
* `-e`: Outputs edge list
* `-n`: Outputs neighbor list

### Step 2: Place Files in Triangle\_Files Directory

Move all Triangle-generated files to the `Triangle_Files/` directory:

* `*.node`: Node coordinates
* `*.ele`: Element connectivity
* `*.edge`: Edge information
* `*.neigh`: Element neighbors

**Example structure:**

```
Triangle_Files/
├── square.1.node
├── square.1.ele
├── square.1.edge
├── square.1.neigh
└── square.poly
```

### Step 3: Run the Main Python Script

1. Open your Python environment (e.g., Google Colab, Jupyter, or terminal).
2. Navigate to the `Main/` directory.
3. Run the main Python script:

```python
python main.py
```

### Step 4: Check Output

The script will:

* Create a new directory (e.g., `../square_1/`)
* Generate structured mesh files:

  * `Node_square_1.txt`
  * `Center_square_1.txt`
  * `Edge_square_1.txt`
  * `Readme_square.txt`

---

## Output File Descriptions

### Node File

Contains coordinates of the mesh vertices.

* Format: One node per row (X, Y)
* Purpose: Geometric mesh definition

### Center File

Contains barycenters (centroids) of each triangle.

* Computed from triangle vertices
* Used in finite volume schemes and integration

### Edge File

Detailed geometric and topological data for each edge:

| Column | Description                                      |
| ------ | ------------------------------------------------ |
| 1      | Start node index                                 |
| 2      | End node index                                   |
| 3      | Left element index (K)                           |
| 4      | Right element index (L), 0 if boundary           |
| 5      | Edge length                                      |
| 6      | Distance center(K) to edge                       |
| 7      | Distance center(L) to edge (if L \u2260 0)       |
| 8      | Distance between centers K and L (if L \u2260 0) |
| 9-12   | Sub-triangle areas using edge and centers        |
| 13-14  | Outward normal vector components                 |
| 15-16  | Vector xK to xL (if L \u2260 0)                  |
| 17     | Marker (e.g., boundary type)                     |

---

## Python Program Structure

```
MeshStructGen/
├── Program/
│   ├── main.py
│   └── Functions/
│       ├── center_generator.py
│       ├── edge_matrix.py
│       ├── file_readers.py
│       ├── admissibility_check.py
│       └── utils.py
└── Triangle_Files/
    └── *.node, *.ele, *.edge, *.neigh
```

### Core Python Modules

* `center_generator.py`: Barycentric center calculations
* `edge_matrix.py`: Constructs edge properties matrix
* `file_readers.py`: Parses Triangle `.node`, `.ele`, `.edge`, `.neigh` files
* `admissibility_check.py`: Validates mesh structure
* `utils.py`: Miscellaneous helpers and I/O operations

---

## Validation and Checks

* **Admissibility**: Ensures orthogonality between cell centers and edges
* **File Integrity**: Checks for presence and correctness of all Triangle output files
* **Geometry Consistency**: Verifies correctness of mesh structure

---

## Example Workflow

1. Create a `.poly` file (e.g., `square.poly`)
2. Generate mesh:

   ```bash
   triangle -p -D -q30a0.01ne square.poly
   ```
3. Copy generated files to `Triangle_Files/`
4. Run:

   ```bash
   cd Program
   python main.py
   ```
5. Review output directory (e.g., `../square_1/`)

---

## Troubleshooting

| Problem                | Solution                                  |
| ---------------------- | ----------------------------------------- |
| "No .neigh file found" | Ensure `-n` option was used with Triangle |
| "File not found"       | Check file paths and names                |
| Admissibility errors   | Refine mesh or check Triangle options     |

---

## Applications

Useful for structured preprocessing in:

* Finite Volume and Finite Element Methods
* CFD and heat transfer simulations
* Academic mesh analysis and research

---

## Contributing

1. Fork the repository
2. Create a new branch
3. Make improvements
4. Submit a pull request

## License

Open-source (see individual files for licensing terms)

## Support

For questions or issues:

* Check the Troubleshooting section
* Verify Triangle documentation
* Ensure compatibility with Python >= 3.7

---

**Note**: This Python version is tailored for 2D triangular meshes. For 3D or other formats, additional adaptations are needed.

