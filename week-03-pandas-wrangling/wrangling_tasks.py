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
STUDENT_USN = "01FE25BCS085"  # e.g., "01FE25BCS122"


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
    before = df.memory_usage(deep=True).sum()
    out = df.copy()

    out[["temperature", "voltage"]] = out[["temperature", "voltage"]].astype("float32")
    out["error_code"] = out["error_code"].astype("int16")
    out[["status", "operating_mode"]] = out[["status", "operating_mode"]].astype("category")

    after = out.memory_usage(deep=True).sum()
    reduction = (before - after) / before * 100
    return out, round(reduction, 2)
    # raise NotImplementedError("Task 1: Implement optimize_memory")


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
    #raise NotImplementedError("Task 2: Implement clean_and_impute")
    df = df.copy()

    df["timestamp"] = pd.to_datetime(df["timestamp"], format="mixed")
    # normalize BEFORE dropping duplicates so "online" and "ONLINE" rows collapse
    df["status"] = df["status"].astype(str).str.strip().str.upper()
    df = df.drop_duplicates().reset_index(drop=True)

    # temperature: ffill per device in time order, then overall median for leading NaNs
    overall_median = df["temperature"].median()
    filled = (
        df.sort_values("timestamp")
          .groupby("device_id")["temperature"]
          .ffill()
    )
    df["temperature"] = filled.fillna(overall_median)  # aligns back on index

    # voltage: per-device median (fallback to global median if a device is all-NaN)
    dev_med = df.groupby("device_id")["voltage"].transform("median")
    df["voltage"] = df["voltage"].fillna(dev_med).fillna(df["voltage"].median())

    assert df.isna().sum().sum() == 0, df.isna().sum()
    return df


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
    # raise NotImplementedError("Task 3: Implement build_device_pivot")
    return pd.pivot_table(
        df,
        index="operating_mode",
        columns="status",
        values="temperature",
        aggfunc="mean",
        fill_value=0.0
    ).round(2)
