# -*- coding: utf-8 -*-

"""Does the bit matching algo from "Fast Large Scale..."(Wang, et al)"""

# author: Neha Gupta, Duke University
# Copyright Duke University 2020
# License: MIT

from operator import itemgetter
import numpy as np
from . import flame_group_by

def algo2_GroupedMR(df_all, df_unmatched, covs_match_on, all_covs, treatment_column_name,
                    outcome_column_name, return_groups):
    '''
    Input:
        df_all: The dataframe of all of the data
        df_unmatched: The dataframe ofjust hte unmatched data, a subset of df
        covs_match_on (array): List of strs with name of columns of df.
            A subset of indexes of all covariates.
        all_covs (array): list of all covariates.
    Output:
        matched_rows: newly matched units using covs indexed by Js. Type df
        return_groups: The df of unit id and covar values matched on, with '*"
            for the irrelevant ones.
        all_units_in_g: list of unit ids for all matched groups created

    '''
    pass
