"""
wrangling_tasks.py — Production Data Wrangling with Pandas at Scale
Data Science Club (DSC KLE) — Sprint Challenge Week 3

Instructions for Recruits:
1. Update STUDENT_USN with your KLE USN.
2. Complete the functions marked with # TODO:
   - optimize_memory(df)
   - clean_and_impute(df)
   - build_device_pivot(df)
3. Verify your solution locally:
   python verify_submission.py
   or
   pytest test_wrangling.py -v
"""

from typing import Tuple
import pandas as pd
import numpy as np

# ==============================================================================
# RECRUIT IDENTIFIER
# ==============================================================================
STUDENT_USN = "01FEXXXXXXXX"  # e.g., "01FE25BCS122"


def optimize_memory(df: pd.DataFrame) -> Tuple[pd.DataFrame, float]:
    """
    Downcast numerical types and convert low-cardinality strings to 'category'
    to achieve at least 40% memory reduction.
    
    Operations required:
    - Downcast float64 columns ('temperature', 'voltage') to 'float32'
    - Downcast int64 column ('error_code') to 'int16'
    - Convert object string columns ('status', 'operating_mode') to 'category'
    
    Args:
        df (pd.DataFrame): Raw unoptimized DataFrame
        
    Returns:
        Tuple[pd.DataFrame, float]: (optimized_dataframe, percentage_memory_reduction)
    """
    # TODO: Calculate initial memory, apply astype downcasting, calculate reduction percentage
    raise NotImplementedError("Task 1: Implement optimize_memory")


def clean_and_impute(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and impute dirty telemetry records without data leakage:
    1. Parse 'timestamp' into datetime64 objects using pd.to_datetime(..., format='mixed').
    2. Normalize 'status' column to uppercase (e.g. 'online' -> 'ONLINE').
    3. Drop exact duplicate records.
    4. Impute missing 'temperature' by forward-filling (ffill) within each device_id group.
       Any remaining leading NaNs should be filled with the overall temperature median.
    5. Impute missing 'voltage' using the median voltage per device_id.
    
    Args:
        df (pd.DataFrame): Input DataFrame
        
    Returns:
        pd.DataFrame: Cleaned DataFrame with 0 missing values and no duplicates.
    """
    # TODO: Implement cleaning and groupby imputation
    raise NotImplementedError("Task 2: Implement clean_and_impute")


def build_device_pivot(df: pd.DataFrame) -> pd.DataFrame:
    """
    Construct a summary pivot table:
    - Index: 'operating_mode'
    - Columns: 'status'
    - Values: 'temperature'
    - Aggregation function: 'mean' (rounded to 2 decimal places)
    - Fill any missing combinations with 0.0
    
    Args:
        df (pd.DataFrame): Cleaned telemetry DataFrame
        
    Returns:
        pd.DataFrame: Pivot table DataFrame
    """
    # TODO: Implement pd.pivot_table with mean aggregation
    raise NotImplementedError("Task 3: Implement build_device_pivot")
