"""
Provides a convenient wrapper for the cmdstanpy interface of the Stan sampling
library's NUTS sampler.
"""

import cmdstanpy as stan
import pandas as pd
import numpy as np
from dotenv import load_dotenv

def instantiate_stan_model(model_file):
    """Compiles a Stan model from a given piece of Stan model source code"""
    # load env variable pointing cmdstanpy to cmdstan
    load_dotenv()
    # compile the model or locate previous compilation
    model = stan.CmdStanModel(
        stan_file=model_file,
        cpp_options={'STAN_THREADS':'true'},
    )
    return model

def blr_data(deg, n_data, d, feats, signed_labels):
    """Constructs a Stan data dictionary for Bayesian logistic regression with
        isotropic multivariate t-prior
    """
    data = {
        'deg': deg,
        'n_data': n_data,
        'd': d,
        'feats': feats,
        'labels': (signed_labels+1)//2,
    }
    return data

def bclr_data(scale, n_core, d, coreset_weights, coreset_vecs):
    """Constructs a Stan data dictionary for Bayesian coreset logistic
        regression with isotropic multivariate t-prior
    """
    data = {
        'scale': scale,
        'n_core': n_core,
        'd': d,
        'coreset_weights': coreset_weights,
        'coreset_vecs': coreset_vecs,
    }
    return data

def stan_nuts(
        model,
        data,
        n_chains,
        n_burn,
        n_its,
        x_0s,
        mass_type="dense",
    ):
    """Wraps Stan's NUTS sampler with certain prescribed settings

        Args:
            model: an instance of CmdStanModel, created e.g. by a call to this
                module's instantiate_stan_model function
            data: a pure python dictionary providing the data underlying the
                specified model
            n_chains: number of parallel chains to run, must be positive integer
            n_burn: number of burn-in / warmup iterations to use for adjusting
                the NUTS parameters
            n_its: number of iterations per chain to perform after the warmup
                iterations
            x_0s: initial values for the parallel chains, must be 2d np array of 
                shape (n_chains,d)
            mass_type: type of mass matrix to use within NUTS, should be "diag"
                for a diagonal matrix, or "dense" for a dense one
    """
    stan_returns = model.sample(
        data = data,
        chains = n_chains,
        parallel_chains = n_chains,
        threads_per_chain = 1,
        inits = [{'x': x_0} for x_0 in x_0s],
        iter_warmup = n_burn,
        iter_sampling = n_its,
        save_warmup = True,
        metric = mass_type,
    )
    d = x_0s.shape[-1]
    samples_and_stats = stan_returns.draws(inc_warmup=True, concat_chains=False)
    samples = samples_and_stats[:,:,-d:]
    tde_cnts = samples_and_stats[:,:,4]
    samples_df = stan_returns.draws_pd(inc_warmup=True)
    inv_metrics = stan_returns.inv_metric
    return samples, tde_cnts, samples_df, inv_metrics

