# Numerical-Modelling-of-the-Atmospheric-Boundary-Layer

The project and all code were contributed by:
> George Taylor

## Dependencies
|Package|Purpose|Installation|
|-------|-------|------------|
|`numpy`|Used for vector calculations and random function|Third party library|
|`matplotlib`|Plotting graphs|Third party library|
|`scipy`|An extension to numpy used for optimisation and constants|Third party library|

## Installation

Ensure your version of python is up to date or newer than
- Python 3.11.9


### Cloning from git


## Usage


### `MSE.py`

Calculates the Mean Squared Error for LES data (LESdata.nc) against the 1D Model (scm_output_arm.nc) and absolute error for boundary layer height. Returns MSE plots for various parameters and absolute error plots.

### `getInitialData.py`

Cycles through LES data set selecting matching timestamps with 1D model to collect data from. This allows for direct comparison at the same simulation time between the models. Takes a variety of parameters from LES data as well as calculating predicted cloud base height and boundary layer height.
