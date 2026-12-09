# Numerical-Modelling-of-the-Atmospheric-Boundary-Layer

The project and all code were contributed by:
> Sam Hyatt, Cole Conklin, Bailey Hindom, Isaac Houldey, Millie Lewin, Nirmay Patel, Tom Rigby, Eddy Taylor, George Taylor

## Dependencies
|Package|Purpose|Installation|
|-------|-------|------------|
|`numpy`|Used for vector calculations and random function|Third party library|
|`matplotlib`|Plotting graphs|Third party library|
|`scipy`|An extension to numpy used for optimisation and constants|Third party library|
|`pandas`|Python library used for working with data sets|Third party library|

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


## Bowen Ratio Experiments

### `1d_nl.py`
Takes the original model, but changes need to be made depending on which version of the set fluxes are being run.

### `params.py`
Defines the Bowen ratio - taken into set_fluxes_bowen_ratio and defines initial moisture scale factor used in init_profile

### `Init_profile.py`
contains the changes for the initial moisture

### `set_fluxes_bowen_ratio.py`
Takes the bowen ratio defined in params, and redistributes the sensible and latent heat fluxes to the defined bowen ratio, keeping the original total turbulence. This allowed us to investigate the bowen ratio effects on the 1d_bl. Manually saving each .nc output with the corresponding Bowen ratio for use in plots later. 

### `set_fluxes_baseline.py`
The original set fluxes, that was used in the different initial moisture tests, which were also saved manually.

### `Rompsfunction.py` 
Taken directly from the code used alongside the anaylselcl.

### `analayselcl.py`
Another version of the analyselcl code, which is modified to produce some extra graphs used in our presentation and report.

### `LCL_Bowen_Ratio.py`
Takes the analyselcl code, and converts it into use with producing the lcl height for each of the Bowen ratios, aswell as producing figures for the report and presentation.

### `bowen_millie.py` 
Takes `milliebowen.py` and converts it to match the colours used with the other figures in the bowen ratio content, then also shows how the bowen ratio and surface fluxes are calculated throughout the ABL and LCL  calculations

### `plots.py` 
 Takes the results from the NetCDF files and gives the plots for the ABL development over the day, and Potential temperature and Water vapour mixing ratio at 4, 8, and 12 hours.

 ### `milliebowen.py`
Runs to get the time varying Bowen ratio against time and the correlating fluxes. Also gives a plot of the Bowen ratio after 12 hours where it becomes negative.

## `Moisture Experiments`

### `moisture_experiments_1.ipynb`
Takes the NetCDF output from the dry (x0.8), standard and moist (x1.2) runs and produces Figures 18 and 19 of the report: the difference in water vapour mixing ratio from standard run, and the ABL height for all three runs.


