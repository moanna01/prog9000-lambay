# Name: Lambay Island Coverage Analysis
# File: coverage_analysis.py
# Author: Moanna Mokarram Urmi
# Student No: A00083296
# Module: PROG 9000 Introduction to Programming

"""
Analyses 4G network coverage around Lambay Island
for flights approaching Dublin Airport.

Downloads, processes and visualises coverage data
using GeoPandas and ArcPy to identify areas
without network coverage.
"""


import os
import requests
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
import arcpy



class Analysis:


    def __init__(self, url, output_folder, dtm_path):
        self.url = url
        self.output_folder = output_folder
        self.dtm_path = dtm_path
        os.makedirs(output_folder, exist_ok=True)
                self.raw_csv = os.path.join(output_folder, "lambay_island_dataset.csv")
        self.itm_csv = os.path.join(output_folder, "lambay_island_itm.csv")
        self.summary_xlsx = os.path.join(output_folder, "coverage_summary.xlsx")
        self.pie_svg = os.path.join(output_folder, "coverage_pie.svg")
        self.points_shp = os.path.join(output_folder, "coverage_points.shp")
        self.heights_shp = os.path.join(output_folder, "coverage_points_heights.shp")
        self.coverage_tif = os.path.join(output_folder, "coverage_raster.tif")
        self.no_coverage_shp = os.path.join(output_folder, "no_coverage_areas.shp")
