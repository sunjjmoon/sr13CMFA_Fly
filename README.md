# Spatially resolved <sup>13</sup>C metabolic flux analysis for adult _Drosophila_

**Associated manuscript:** Moon, S.J., Huang, K., Blum, J.L.E., New, C., Park, Y., Chen, Y., Nishida, H., Pister, V., Nahid, M.A., Hu, Y., Tennessen, J., Fraenkel, E., Asara, J.M., Davidson, S.M., and Perrimon, N. (2026). Spatial isotope tracing maps compartmentalized nutrient use across the adult fruit fly. bioRxiv. https://doi.org/10.64898/2026.10.06.757091

**Interactive atlas:** The spatial metabolic atlas described in the manuscript is available as a web portal at https://sunjjmoon.github.io/spatial-fly-metabolic-atlas/ (under construction); its source files are in [spatial-fly-metabolic-atlas](https://github.com/sunjjmoon/spatial-fly-metabolic-atlas). This repository contains only the code for the spatial <sup>13</sup>C-metabolic flux analysis.

The goal of this repository is to perform <sup>13</sup>C-metabolic flux analysis (MFA) using spatially-resolved mass-isotopomer distribution (MID) data obtained from Drosophila samples. Isotopic labeling patterns were simulated using the elementary metabolite unit (EMU) framework based on the atom transitions within a defined reaction network. The optimization problem is then formulated and the resulting solutions represent a set of metabolic fluxes that best fit the experimental MID data for each spatial pixel under the specified reaction network and constraints. This repository is based on the [MFA-Collaboration-2024](https://github.com/LocasaleLab/MFA-Collaboration-2024) framework. It contains modified scripts that adapt the original MFA workflow for spatially resolved datasets.

## Requirements
The pipeline was tested with Python 3.13 and the following packages:

| Package | Version |
|---|---:|
| h5py | 3.15.1 |
| matplotlib | 3.8.4 |
| numpy | 2.2.6 |
| pandas | 2.3.2 |
| scikit-learn | 1.7.1 |
| scipy | 1.16.1 |
| tqdm | 4.67.1 |
| xlsxwriter | 3.2.5 |
| numba (optional) | 0.61.2 |


## Key modifications
* **Spatial data processing:** Updated the data loader to handle spatially-resolved MID inputs.
* **Coordinate mapping:** Added parsing of X and Y coordinate information (e.g., `x100_y16`) into the data structure.
* **Metabolic model:** Added `base_model_full_v14` and updated the metabolite dictionary.
* **Batch optimization:** Adjusted configuration settings to allow for batch processing of large spatial datasets.
* **Data storage:** Modified the storage format to save all spatial spot results, including fluxes, loss values, and metadata into a single HDF5 (`.h5`) file


## Model
`base_model_full_v14` is located in the `scripts/model` folder. This model focuses on reactions in the TCA cycle. Glycolytic and pentose phosphate pathway reactions were simplified.

## Data
An example spatial MID dataset is included in the `scripts/data` folder for demonstration and testing purposes. Full datasets are not included in this repository.

## Algorithm and Solver
As in the original `MFA-Collaboration-2024` framework, the algorithm and solver components are located in the `scripts/src/core` folder. The EMU algorithm is implemented in `model/emu_analyzer_functions.py`. Optimization in this workflow was performed using `slsqp_solver`.

## Output
The pipeline generates a single HDF5 file containing spatial flux results, loss values, and reaction indices.
* **File path:** `scripts/output/experimental_data_analysis/[dataset_name]/raw_flux_analysis.h5`
* **Data access:** Data can be accessed using `h5py`. 
* **Downstream analysis:** Data can be converted to AnnData objects for spatial analysis and visualization using Scanpy or Squidpy.

## Getting started
1. Clone the original repository:
```bash
git clone https://github.com/LocasaleLab/MFA-Collaboration-2024
```

2. Clone this repository:
```bash
git clone https://github.com/sunjjmoon/sr13CMFA_Fly
```
3. Copy the contents of the `scripts_to_replace/` folder of this repository into the `MFA-Collaboration-2024` folder, keeping the same folder structure and replacing files that already exist. For example, from the folder that contains both repositories:
```bash
cp -r sr13CMFA_Fly/scripts_to_replace/. MFA-Collaboration-2024/
```
The files that are replaced or added are:

* `scripts/src/experimental_data_analysis/`: 
  * `experimental_data_analysis_main.py`, `common_functions.py`, `config.py`, `inventory.py`, and the `model_data_combination/` folder, which contains `common_data_model_loader.py`, and `fly_data.py`
* `scripts/data/`: 
  * `common_functions.py`, `config.py`, `dataset_inventory.py`, and the `fly_data/` folder, which contains `data_metabolite_to_standard_name_dict.py`, `fly_specific_data_parameters.py`, and `13C_labeling_data_fly.csv`
* `scripts/model`:
  * `model_loader.py`, `model_metabolite_to_standard_name_dict.py`, and the `base_model/` folder, which contains `base_model_full_v14.py`
* `common_and_plotting_functions/`:
  * `functions.py`

4. After switching to the source directory, add the repository to PYTHONPATH and run main.py:
```bash
cd MFA-Collaboration-2024
export PYTHONPATH=$PYTHONPATH:`pwd`
python main.py
```
5. Run flux analysis. For example:
```bash
python main.py flux_analysis fly_data --parallel_num 4
```
Note: Using --parallel_num allows for concurrent processing of spatial spots. Adjust based on your available CPU cores (e.g., --parallel_num 19). Additional argument details can be found by running `python main.py --help` and in the original MFA-Collaboration-2024 repository.

## Contributors
* Sun Jin Moon ([@sunjjmoon](https://github.com/sunjjmoon))

## Acknowledgement
If you use this code, please cite the associated manuscript above and acknowledge the original MFA framework.