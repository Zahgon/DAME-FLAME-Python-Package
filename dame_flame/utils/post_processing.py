# -*- coding: utf-8 -*-
""" Find Treatment Effect Estimators, and Matched Groups, of matched units.
"""

# author: Neha Gupta, Tommy Howell, Duke University
# Copyright Duke University 2020
# License: MIT

import numpy as np
from .. import matching

def validate_matching_obj(matching_object):
    """ Check matching_object's type and that .fit(), .predict() done"""
    pass
            
def all_MGs(matching_object):
    '''
    This function returns all of the main matched groups, for every unit.
    It's slow! Use function "MG" instead if you want the matched group for
    only specific units.
    '''
    pass


def MG(matching_object, unit_ids, output_style=1, mice_iter=0):
    '''
    This function returns the main matched groups for all specified unit
    indices

    Args:
        matching_object (DAME or FLAME object)
        unit_ids (int, list): units for which MG will be returned

    Returns:
        MMGs: list of dataframes or singular dataframe containing the units
            in the main matched groups for the specified units

    '''
    pass


def CATE(matching_object, unit_ids, mice_iter=0):
    '''
    This function returns the CATEs for all specified unit indices

    Args:
        matching_object (DAME or FLAME object)
        unit_ids (int, list): units for which MG will be returned

    Returns:
        CATEs: list of floats or singular float containing the CATEs
            of the main matched groups for the specified units

    '''
    pass

def ATE(matching_object, mice_iter=0):
    '''
    This function returns the ATE for the matching data

    Args:
        matching_object (DAME or FLAME object)
    Returns:
        ATE: the average treatment effect for the matching data

    '''
    pass



def ATT(matching_object, mice_iter=0):
    '''
    This function returns the ATT for the matching data using
    balancing estimation

    Args:
        matching_object (DAME or FLAME object)
    Returns:
        ATT: the average treatment effect on the treated for the matching data
    '''
    pass

def var_ATE(matching_object):
    '''
    This is an EXPERIMENTAL function that implements the variance found in 
    Abadie, Drukker, Herr, and Imbens (The Stata Journal, 2004) assuming
    constant treatment effect and homoscedasticity. Note that the implemented 
    estimator is NOT asymptotically normal and so in particular, 
    asymptotically valid confidence intervals or hypothesis tests cannot be 
    conducted on its basis. In the future, the estimation procedure will be 
    changed.

    Returns
    -------
    variance: float
    ATE: float
    '''
    pass
