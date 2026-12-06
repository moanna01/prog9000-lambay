# prog9000-lambay



**Lambay Island Network Coverage Analysis**
Analyses eir 4G coverage around Lambay Island, where flights approaching Dublin Airport from Scotland and the Nordic countries have had communication problems. The program downloads the coverage dataset, projects it from WGS84 to ITM, summarises the coverage levels, draws a pie chart, and uses ArcPy to create points with DTM heights, a 20 m coverage raster, and polygons of the areas with no coverage.


**Instructions:**
Put the data folder (with the DTM) in the same folder as the two .py files
Open the ArcGIS Python Command Prompt with the environment above active
cd to the project folder
Run python coverage_analysis_gui.py
Click Browse to choose an output folder, then click Run
A pop-up says when the analysis is finished, or which step failed



**DEVELOPMENT LOG**
Some commit descriptions didn't save when uploading through the GitHub
website, so this log explains what I did in each commit.

Initial commit
  Set up the GitHub repository to record my progress.

Create coverage_analysis.py / Create coverage_analysis_gui.pyi
  Split the program into two files: coverage_analysis.py for the
  Analysis class, because the brief asks for a module with a class,
  and a GUI file, to keep the interface separate from the processing.

header and information
  Added headers to both files with the project title, author and
  module, plus a short description of what the program does.

add imports and initialise file paths in analysis class
  Added the imports and the Analysis class. __init__ stores the URL,
  output folder and DTM path, creates the output folder, and sets up
  every output file path in one place so all the methods can use them.

indendation
  One of the file path lines wasn't lined up with the others, which
  caused an indentation error. Fixed the spacing.

methods for downloading and summarising coverage data
  Added the download method. Added the WGS84 to ITM conversion with GeoPandas, so the
  points match the DTM and are in metres. Added the summary table,
  counting each coverage level and working out the percentage and
  hectares. Tested each one and checked the totals added up.

rename coverage_analysis_gui.pyi to coverage_analysis_gui.py
  The GUI file had been created with the wrong extension, so Python
  couldn't run it. While setting up on my Windows PC, the local files
  were also empty, so I re-downloaded them from GitHub. PyCharm
  wouldn't work with the ArcGIS environment, so I cloned the
  environment, installed GeoPandas, and tested from the ArcGIS Python
  Command Prompt instead.

adding methods for pie chart plotting and point conversion
  Added the pie chart using the colours from the dataset, with black
  outlines so the white no-coverage slice is visible. Got an
  AttributeError because I was testing an old copy of the file; fixed
  by updating it from GitHub. Added XY Table To Point; the first try
  failed with a FileNotFoundError because of a relative path, fixed by
  using the full folder path.



 ** References**
 Lecture materials
- PROG 9000 lecture notes and notebooks, Weeks 2–10 (Dr Santos Fernández Noguerol)

Python
- os: https://docs.python.org/3/library/os.html
- os.path: https://docs.python.org/3/library/os.path.html
- tkinter: https://docs.python.org/3/library/tkinter.html
- tkinter file dialogs: https://docs.python.org/3/library/dialog.html
- tkinter message boxes: https://docs.python.org/3/library/tkinter.messagebox.html
- utf-8-sig encoding (BOM): https://docs.python.org/3/library/codecs.html
- requests: https://requests.readthedocs.io/en/latest/

pandas / GeoPandas / Matplotlib
- pandas value_counts: https://pandas.pydata.org/docs/reference/api/pandas.Series.value_counts.html
- pandas groupby: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.groupby.html
- pandas to_excel: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.to_excel.html
- GeoPandas points_from_xy: https://geopandas.org/en/stable/docs/reference/api/geopandas.points_from_xy.html
- GeoPandas to_crs: https://geopandas.org/en/stable/docs/reference/api/geopandas.GeoDataFrame.to_crs.html
- Matplotlib pie chart: https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.pie.html

ArcGIS Pro (Esri)
- ArcPy CheckOutExtension: https://pro.arcgis.com/en/pro-app/latest/arcpy/functions/checkoutextension.htm
- XY Table To Point: https://pro.arcgis.com/en/pro-app/latest/tool-reference/data-management/xy-table-to-point.htm
- Extract Values to Points: https://pro.arcgis.com/en/pro-app/latest/tool-reference/spatial-analyst/extract-values-to-points.htm
- Point to Raster: https://pro.arcgis.com/en/pro-app/latest/tool-reference/conversion/point-to-raster.htm
- Make Raster Layer: https://pro.arcgis.com/en/pro-app/latest/tool-reference/data-management/make-raster-layer.htm
- Select Layer By Attribute: https://pro.arcgis.com/en/pro-app/latest/tool-reference/data-management/select-layer-by-attribute.htm
- Raster to Polygon: https://pro.arcgis.com/en/pro-app/latest/tool-reference/conversion/raster-to-polygon.htm
