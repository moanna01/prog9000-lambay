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



            # 2a - download the CSV
    def download(self):
        response = requests.get(self.url)
        with open(self.raw_csv, "wb") as file:
            file.write(response.content)



             # 2b-i - project WGS84 to ITM
    def project_to_itm(self):
        df = pd.read_csv(self.raw_csv, encoding="utf-8-sig")
        geometry = gpd.points_from_xy(df["longitude"], df["latitude"])
        gdf = gpd.GeoDataFrame(df, geometry=geometry, crs="EPSG:4326")
        gdf = gdf.to_crs("EPSG:2157")
        gdf["x_itm"] = gdf.geometry.x
        gdf["y_itm"] = gdf.geometry.y
        gdf.to_csv(self.itm_csv, index=False)
        self.gdf = gdf



           # 2b-ii - summary table to Excel
    def summarise_coverage(self):
        counts = self.gdf["coverage"].value_counts()
        summary = gpd.GeoDataFrame({
            "Coverage level": counts.index,
            "Frequency": counts.values,
            "Percentage": (counts / counts.sum() * 100).round(2).values,
            "Hectares": (counts * 400 / 10000).values,
        })
        summary.to_excel(self.summary_xlsx, index=False)


        

    # 2b-iii - pie chart to SVG
    def plot_pie_chart(self):
        counts = self.gdf["coverage"].value_counts()
        colour_of = self.gdf.groupby("coverage")["color"].first()
        colours = [colour_of[level] for level in counts.index]

        fig, ax = plt.subplots()
        ax.pie(counts, labels=counts.index, colors=colours,
               wedgeprops={"edgecolor": "black"})
        fig.savefig(self.pie_svg)
        plt.close(fig)

    # 2c-i - XY Table To Point
    def create_points(self):
        arcpy.env.overwriteOutput = True
        arcpy.CheckOutExtension("Spatial")
        arcpy.management.XYTableToPoint(
            self.itm_csv, self.points_shp, "x_itm", "y_itm",
            coordinate_system=arcpy.SpatialReference(2157))

    # 2c-ii - Extract Values to Points
    def extract_heights(self):
        arcpy.sa.ExtractValuesToPoints(self.points_shp, self.dtm_path, self.heights_shp)

    # 2c-iii - Point to Raster
    def points_to_raster(self):
        arcpy.conversion.PointToRaster(
            self.heights_shp, "coverage", self.coverage_tif, cellsize=20)


        

    # 2c-iv - Select by Attribute + Raster to Polygon
    def no_coverage_polygons(self):
        query = "coverage = 'no_coverage'"
        arcpy.management.MakeRasterLayer(self.coverage_tif, "no_coverage_lyr", query)
        arcpy.management.SelectLayerByAttribute("no_coverage_lyr", "NEW_SELECTION", query)
        arcpy.conversion.RasterToPolygon(
            "no_coverage_lyr", self.no_coverage_shp, "SIMPLIFY", "coverage")

    def steps(self):
        return [
            ("Downloading dataset", self.download),
            ("Projecting WGS84 to ITM", self.project_to_itm),
            ("Summarising coverage levels", self.summarise_coverage),
            ("Drawing pie chart", self.plot_pie_chart),
            ("Creating point shapefile", self.create_points),
            ("Extracting heights from DTM", self.extract_heights),
            ("Converting points to raster", self.points_to_raster),
            ("Extracting no-coverage polygons", self.no_coverage_polygons),
        ]


