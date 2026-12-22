## Overview

The purpose of this repository is to publish the numerical experiments for the paper **Dimension-independent spectral gap of Gibbsian polar slice sampling** by Rudolf \& Schär (2026), available as [arXiv:2612.33243](https://arxiv.org/abs/2612.33243). To this end, we provide the implementations of all python-native samplers, various auxiliary scripts for testing, postprocessing and plotting, as well as Jupyter notebooks containing all the experiments described in the paper. To enable running the latter on your own machine, we recommend following the installation guide below.

Note that the code base provided here is derived from an earlier one that accompanied the paper **Parallel affine transformation tuning of Markov chain Monte Carlo** by Schär, Habeck and Rudolf (2024), see [here](https://github.com/microscopic-image-analysis/patt_mcmc) for the original code base and [here](https://proceedings.mlr.press/v235/schar24a.html) for the paper itself.

The correspondence between the experiments described in the paper and the Jupyter notebooks contained in the `code/` directory of this repository is as follows:
- Dimension-independence of GPSS for light-tailed targets: `dim-indep_light-tailed.ipynb`
- Dimension-independence of GPSS for heavy-tailed targets: `dim-indep_heavy-tailed.ipynb`
- Bayesian coreset logistic regression with CoverType data: `BCLR_cover_type.ipynb`
- Heavy-tailed Bayesian logistic regression with well-separated data: `BLR_synth_lin_sep_v1.ipynb`
- Heavy-tailed Bayesian logistic regression with barely separable data: `BLR_synth_lin_sep_v2.ipynb`

The CoverType data set used for the BCLR experiment is due to J. Blackard (1998) (see [https://doi.org/10.24432/C50K5N](https://doi.org/10.24432/C50K5N)). To simplify the reproduction of our results, we provide a copy of the data set in the `data/` directory of this repository. Note that this is done in accordance with the CC BY 4.0 license under which the data was released.


## Installation Guide / Recommended Setup for Reproduction

**Note**: The following guide presupposes working on a relatively up-to-date linux system.

Open a terminal in the directory you want to clone this repo into. Proceed by sequentially executing the following commands in it.  

1. Install pyenv:  
    `curl -fsSL https://pyenv.run | bash`
2. Use pyenv to safely install python 3.14.10 alongside whatever version the system normally uses:  
    `pyenv install 3.14.10`
3. Create a venv for the GPSS dim.-indep. experiments, based on the local python 3.14 installation:  
    `~/.pyenv/versions/3.14.10/bin/python -m venv ~/.venvs/gpss_experiments`
4. Clone this repo and move into its `code/` directory:  
    `git clone git@github.com:Philip-Schaer/GPSS_dim-indep_experiments.git GPSS_experiments`  
    `cd GPSS_experiments/code/`
5. Install the python packages required to run the experiments with the venv's pip:  
    `~/.venvs/gpss_experiments/bin/pip install -r requirements.txt`
6. Install cmdstan to make cmdstanpy work (keep the cmdstan installation within the venv directory to avoid conflicts with other installations):  
    `~/.venvs/gpss_experiments/bin/install_cmdstan -d ~/.venvs/gpss_experiments/ -v 2.38.0`
7. Save the global path of the cmdstan installation in a local .env file using the following script:  
    `~/.venvs/gpss_experiments/bin/python set_cmdstan_path.py`  
8. Append your .bashrc by a convenient shortcut for launching the venv's jupyter notebook installation, then restart the terminal to make the alias available:  
    `echo 'alias gpss_experiments_nb=~/.venvs/gpss_experiments/bin/jupyter-notebook' >> ~/.bashrc`  
    `exec $SHELL`

After completing the above steps once, you should be able to navigate and run the experiments through jupyter, specifically by executing
    `gpss_experiments_nb`  
in the directory `GPSS_experiments/code/` to launch the `gpss_experiments` venv's jupyter client.

