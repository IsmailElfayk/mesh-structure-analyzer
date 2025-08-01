## Usage

### Step 1: Generate Triangle Mesh Files

First, you need to create mesh files using the Triangle program. Triangle requires a `.poly` file as input.

**Example Triangle command:**
```bash
triangle -p -D -q30a0.01ne square.poly
```

**Common Triangle options:**
- `-p`: Reads a .poly file
- `-D`: Conforming Delaunay triangulation
- `-q`: Quality mesh generation with minimum angle constraint
- `-a`: Maximum triangle area constraint
- `-e`: Outputs edge list
- `-n`: Outputs neighbor list

### Step 2: Place Files in Triangle_Files Directory

Copy all generated Triangle files to the `Triangle_Files/` directory:
- `*.node` - Node coordinates
- `*.ele` - Element connectivity
- `*.edge` - Edge information
- `*.neigh` - Element neighbors

**Example file structure:**
```
Triangle_Files/
├── square.1.node
├── square.1.ele
├── square.1.edge
├── square.1.neigh
└── square.poly
```

### Step 3: Run the Main Script

1. Open MATLAB
2. Navigate to the `Main/` directory
3. Run the main script:
```matlab
main
```

### Step 4: Check Output

The program will automatically:
1. Create a new output directory (e.g., `../square_1/`)
2. Generate structured mesh files:
   - `Node_square_1` - Node coordinates
   - `Center_square_1` - Element centers
   - `Edge_square_1` - Detailed edge information
   - `Readme_square.txt` - Documentation

## Output Files

### Node File
Contains the coordinates of mesh nodes (vertices):
- Format: Each row represents a node with X and Y coordinates
- Used for: Geometric representation of the mesh

### Center File
Contains barycentric coordinates (centers) of each triangular element:
- Format: Each row corresponds to a triangle center
- Computed from the three vertices of each triangle
- Used for: Finite volume methods, numerical integration

### Edge File
Contains detailed information about each mesh edge (17 columns per edge):

| Column | Description |
|--------|-------------|
| 1 | Start node number (DEB) |
| 2 | End node number (FIN) |
| 3 | Left element number (K) |
| 4 | Right element number (L) - 0 if boundary edge |
| 5 | Edge length |
| 6 | Distance from center K to edge |
| 7 | Distance from center L to edge (if L ≠ 0) |
| 8 | Distance between centers K and L (if L ≠ 0) |
| 9 | Area of triangle (x_D, x_K, x_DEB) |
| 10 | Area of triangle (x_D, x_K, x_FIN) |
| 11 | Area of triangle (x_D, x_L, x_DEB) (if L ≠ 0) |
| 12 | Area of triangle (x_D, x_L, x_FIN) (if L ≠ 0) |
| 13-14 | Components of outward normal to edge |
| 15-16 | Components of vector from x_K to x_L (if L ≠ 0) |
| 17 | Marker (boundary type indicator) |

## Program Structure

```
MeshStructGen/
├── Program/
│   ├── main.m                    # Main execution script
│   └── Functions/                # Utility functions
│       ├── center_generator.m    # Generate element centers
│       ├── center_generator_gravity.m # Generate centers using gravity method
│       ├── edge_matrix.m         # Create edge matrix
│       ├── edge_matrix2.m        # Enhanced edge matrix creation
│       ├── find_file_with_extension.m # Find files by extension
│       ├── read_*.m              # File reading functions
│       ├── check_admissibility.m # Validate mesh admissibility
│       └── write_readme.m        # Generate documentation
└── Triangle_Files/               # Input mesh files
    └── *.node, *.ele, *.edge, *.neigh
```

## Key Functions

### Main Processing Functions
- **`center_generator_gravity`**: Computes element centers using barycentric coordinates
- **`edge_matrix2`**: Creates comprehensive edge information matrix
- **`check_admissibility`**: Validates mesh orthogonality and quality

### File I/O Functions
- **`read_node_file`**: Reads node coordinates
- **`read_ele_file`**: Reads element connectivity
- **`read_edge_file`**: Reads edge information
- **`read_neigh_file`**: Reads element neighbors
- **`find_file_with_extension`**: Locates files by extension

## Validation

The program includes automatic validation:
- **Admissibility Check**: Verifies orthogonality of edges with respect to element centers
- **File Integrity**: Ensures all required Triangle files are present
- **Data Consistency**: Validates mesh connectivity and geometry

## Example Workflow

1. **Create a .poly file** (Triangle input):
   ```
   # square.poly
   4 2 0 1
   1 0 0 1
   2 1 0 1
   3 1 1 1
   4 0 1 1
   4 1
   1 2 1
   2 3 1
   3 4 1
   4 1 1
   0
   ```

2. **Generate mesh with Triangle**:
   ```bash
   triangle -p -D -q30a0.01ne square.poly
   ```

3. **Copy files to Triangle_Files/**

4. **Run MATLAB script**:
   ```matlab
   cd Program
   main
   ```

5. **Check output in generated directory**

## Troubleshooting

### Common Issues

1. **"No file with extension .neigh found"**
   - Ensure Triangle generated all required files
   - Check file extensions match exactly

2. **"Failed to open file"**
   - Verify file permissions
   - Check file paths are correct

3. **Admissibility warnings**
   - Mesh may need refinement
   - Consider adjusting Triangle quality parameters

### Triangle File Format

Triangle generates these file types:
- **.node**: Node coordinates and attributes
- **.ele**: Element connectivity and attributes  
- **.edge**: Edge list with boundary markers
- **.neigh**: Element neighbor information

## Applications

This structured mesh data is suitable for:
- Finite volume methods
- Finite element methods
- Computational fluid dynamics (CFD)
- Heat transfer simulations
- Structural analysis
- Any numerical simulation requiring structured mesh data

## Contributing

To contribute to this project:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source. Please check individual file headers for specific licensing information.

## Support

For issues and questions:
1. Check the troubleshooting section
2. Review Triangle program documentation
3. Verify MATLAB compatibility
4. Check file formats and permissions

---

**Note**: This program is designed to work with 2D triangular meshes generated by the Triangle program. For 3D meshes or other mesh generators, modifications may be required. 
