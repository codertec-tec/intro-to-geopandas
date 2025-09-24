import geopandas as gpd
import matplotlib.pyplot as plt  

#load shapefile (replace with your path)
shapefile_path="counties/counties.shp"
gdf= gpd.read_file(shapefile_path)


#plot
gdf.plot(figsize=(8,6), edgecolor="black", facecolor="lightblue")
plt.title("kenya boundaries", fontsize=14, fontweight="bold")
plt.xlabel("longitude")
plt.ylabel("latitude")
plt.show()