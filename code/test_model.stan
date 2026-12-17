data {
    int<lower=1> n_data;
    int<lower=1> d;
    array[n_data] vector[d] y;
}
parameters {
  vector[d] x;
}
model {
  x ~ multi_normal(zeros_vector(d), identity_matrix(d)); // standard Gaussian prior
  y ~ multi_normal(x, identity_matrix(d)); // simplest Gaussian likelihood
}
