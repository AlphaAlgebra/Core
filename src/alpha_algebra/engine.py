import numpy as np

class WorldModel:
    def __init__(self, grid):
        self.grid = np.array(grid)
        self.height, self.width = self.grid.shape

    def apply_gravity(self, color_to_move=None):
        """
        Simulates Newton's 2nd Law (Gravity).
        Objects fall until they hit the bottom or another object.
        """
        new_grid = np.zeros_like(self.grid)
        # Identify "particles" to move (exclude background 0)
        particles = []
        for r in range(self.height):
            for c in range(self.width):
                if self.grid[r, c] != 0:
                    if color_to_move is None or self.grid[r, c] == color_to_move:
                        particles.append((r, c, self.grid[r, c]))
                    else:
                        new_grid[r, c] = self.grid[r, c]

        # Sort particles by row (bottom-up) to prevent overlapping during fall
        particles.sort(key=lambda x: x[0], reverse=True)

        for r, c, val in particles:
            curr_r = r
            # Newton's 1st Law Logic: Move until an external force (collision) acts
            while curr_r + 1 < self.height and new_grid[curr_r + 1, c] == 0:
                curr_r += 1
            new_grid[curr_r, c] = val
        
        return new_grid

    def simulate_inertia(self, obj_coords, velocity_vector):
        """
        Moves a set of coordinates by (dr, dc) until a collision.
        Discrete Newton's 1st Law.
        """
        dr, dc = velocity_vector
        new_coords = []
        for r, c in obj_coords:
            nr, nc = r + dr, c + dc
            # Collision Detection (Boundary check)
            if 0 <= nr < self.height and 0 <= nc < self.width:
                new_coords.append((nr, nc))
            else:
                return obj_coords # Stay put if hitting boundary
        return new_coords

# --- EXAMPLE USAGE ---
# A 5x5 grid with a single 'object' (color 1) at the top
initial_grid = [
    [0, 1, 1, 0, 0],
    [0, 1, 1, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 2, 2], # Static obstacle (color 2)
    [0, 0, 0, 0, 0]
]

sim = WorldModel(initial_grid)
# Apply gravity to the blue object (1)
final_state = sim.apply_gravity(color_to_move=1)

print("Grid After Gravity Simulation:")
print(final_state)
