Inference basics
=================

Vocabulary
----------

It is important to differentiate between the following terms that are useful to describe inference

- **query variable**: the variable we want to know
- **evidence**: the observed variables
- **hidden variables**: variables that are neither query nor evidence


What is inference ?
-------------------

A Bayesian network encodes what we know. **Inference** is the reverse operation:
given some **observed** variables (the **evidence**), compute the probability of
other variables (the **query**).

Methods of inference
--------------------

- **Exact inference**: compute the exact probability of the query given the evidence. This is usually done by summing over all possible values of the hidden variables, and this is why it can be computationally expensive.
- **Approximate inference**: compute an approximate probability of the query given the evidence. This is usually done by sampling from the distribution of the hidden variables. This is more efficient but less accurate than exact inference.

