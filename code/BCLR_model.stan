data {
    // hyperparameter (scale of Gaussian prior):
    real<lower=0> scale;
    // actual data:
    int<lower=1> n_core;
    int<lower=1> d;
    vector<lower=0>[n_core] coreset_weights;
    matrix[n_core,d] coreset_vecs;
}
parameters {
    vector[d] x;
}
model {
    x ~ normal(0, scale);
    target += dot_product(coreset_weights, log_inv_logit(coreset_vecs * x));
}
