# -*- coding: utf-8 -*-
"""Generate data for examples"""

# author: Neha Gupta, Tianyu Wang, Duke University; Awa Dieng, Yameng Liu
# Copyright Duke University 2020
# License: MIT

import pandas as pd
import numpy as np

def generate_uniform_given_importance(num_control=1000, num_treated=1000,
                                      num_cov=4, min_val=0,
                                      max_val=3, covar_importance=[4, 3, 2, 1],
                                      bi_mean=2, bi_stdev=1):
    """
    This generates data according to the discrete uniform distribution
    """
    pass

def generate_binomial_given_importance(num_control=1000, num_treated=1000,
                                       num_cov=5, bernoulli_param=0.5,
                                       bi_mean=2, bi_stdev=1,
                                       covar_importance=[4, 3, 2, 1, 0.01]):
    '''
    This function generates data where the covariates exponentially decay with
    importance. The x's are all binary.
    '''
    pass


def generate_binomial_decay_importance(num_control=1000, num_treated=1000,
                                       num_cov=5, bernoulli_param=0.5,
                                       bi_mean=2, bi_stdev=1):
    '''
    This function generates data where the covariates exponentially decay with
    importance. The x's are all binary.
    '''
    pass
