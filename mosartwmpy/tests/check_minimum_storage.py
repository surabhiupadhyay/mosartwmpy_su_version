# test_minimum_storage.py
import numpy as np
from mosartwmpy.config.config import get_config
from mosartwmpy.config.parameters import Parameters
from mosartwmpy.grid.grid import Grid

# Load your config (update path to your config file)
config = get_config('C:/Users/upad558/Documents/develop/mosartwmpy_runs/config/config_Daymet_VIC4_prod.yaml')

# Update config to point to your modified NetCDF file
config['water_management.reservoirs.parameters.path'] = 'C:/Users/upad558/Documents/develop/mosartwmpy_runs/input/reservoirs/grand_reservoir_parameters_hybrid_9505v5_SU.nc'

# Add your new variable mappings to config
config['water_management.reservoirs.parameters.variables.reservoir_has_minimum_storage'] = 'reservoir_has_minimum_storage'
config['water_management.reservoirs.parameters.variables.reservoir_minimum_storage_mcm'] = 'reservoir_minimum_storage_mcm'

# Initialize parameters and grid
parameters = Parameters()
grid = Grid(config, parameters)

# Test that your new variables are loaded
print(f"Grid loaded with {len(grid.reservoir_id)}")

if hasattr(grid, 'reservoir_has_minimum_storage'):
    # NaN-safe count of reservoirs with custom minimum storage
    valid_mask = (grid.reservoir_has_minimum_storage == 1) & ~np.isnan(grid.reservoir_minimum_storage_mcm)
    custom_count = np.sum(valid_mask)
    print(f"Reservoirs with custom minimum storage: {custom_count}")

    # Show a few valid examples
    custom_indices = np.where(valid_mask)[0][:5]
    print("Examples of custom minimum storage:")
    for idx in custom_indices:
        grand_id = grid.reservoir_id[idx]
        mcm_val = grid.reservoir_minimum_storage_mcm[idx]
        print(f"  GRAND_ID {grand_id}: {mcm_val} MCM")
else:
    print("ERROR: reservoir_has_minimum_storage not found")