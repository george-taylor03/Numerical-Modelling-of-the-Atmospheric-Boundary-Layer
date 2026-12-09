# Numerical-Modelling-of-the-Atmospheric-Boundary-Layer

The project and all code were contributed by:
> George Taylor, Tom Rigby, Sam Hyatt, Bailey Hindom

## Dependencies
|Package|Purpose|Installation|
|-------|-------|------------|
|`numpy`|Used for vector calculations and random function|Third party library|
|`matplotlib`|Plotting graphs|Third party library|
|`scipy`|An extension to numpy used for optimisation and constants|Third party library|

## Installation

Ensure your version of python is up to date or newer than
- Python 3.11.9

## MSE and Data Collection Folder

### `MSE.py`

Calculates the Mean Squared Error for LES data (LESdata.nc) against the 1D Model (scm_output_arm.nc) and absolute error for boundary layer height. Returns MSE plots for various parameters and absolute error plots.

### `getInitialData.py`

Cycles through LES data set selecting matching timestamps with 1D model to collect data from. This allows for direct comparison at the same simulation time between the models. Takes a variety of parameters from LES data as well as calculating predicted cloud base height and boundary layer height.

## LCL Code - 1D and LES Model
This contains the two relevant files used in calculating and plotting the LCL either with or without the cloud base calculated from the LES data, or the 1DBL atmospheric boundary layer.

### `Rompsfunction.py`
Contains the formulae used in calculating the LCL height, temperature, and other relevant respective variables

### `analyselcl.py`
Contains the plotting code which takes the relevant model outputs from the 1DBL model, applies the functions defined in ‘Rompsfunction.py’, and plots the resulting LCL alongside other outputs if the user wishes (other outputs can be added by uncommenting them).
