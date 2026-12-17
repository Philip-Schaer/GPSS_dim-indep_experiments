data {
    // hyperparameter (degrees of freedom):
    real<lower=0> deg;
    // actual data:
    int<lower=1> n_data;
    int<lower=1> d;
    matrix[n_data,d] feats;
    array[n_data] int labels;
}
parameters {
    vector[d] x;
}
model {
    x ~ multi_student_t(deg, zeros_vector(d), identity_matrix(d));
    labels ~ bernoulli_logit_glm(feats, 0.0, x);
}
