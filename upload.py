import streamlit as st
from arcgis.gis import GIS
import tempfile
import os
import os

# Ambil username & password dari GitHub Secrets (via environment variable)
ARCGIS_USERNAME = os.environ.get("ARCGIS_USERNAME")
ARCGIS_PASSWORD = os.environ.get("ARCGIS_PASSWORD")

st.title("📤 Upload Shapefile ke ArcGIS Online")

# Input nama layer di AGOL
layer_name = st.text_input("Nama Layer di ArcGIS Online", "Layer Baru")

# Upload file ZIP
uploaded_file = st.file_uploader("Upload Shapefile (ZIP)", type=["zip"])

if st.button("Upload & Publish"):
    if not uploaded_file:
        st.error("Upload file shapefile dalam format ZIP.")
    else:
        try:
            # Simpan file ZIP ke folder sementara
            with tempfile.NamedTemporaryFile(delete=False, suffix=".zip") as tmp:
                tmp.write(uploaded_file.read())
                zip_path = tmp.name

            # Login ke ArcGIS Online
            st.info("🔑 Login ke ArcGIS Online...")
            gis = GIS("https://www.arcgis.com", ARCGIS_USERNAME, ARCGIS_PASSWORD)

            # Upload shapefile
            st.info("📤 Mengunggah shapefile...")
            shp_item = gis.content.add(
                {"title": layer_name, "type": "Shapefile"},
                zip_path
            )

            # Publish menjadi hosted feature layer
            st.info("🛠️ Mem-publish menjadi Hosted Feature Layer...")
            published_item = shp_item.publish()

            # Tampilkan hasil
            st.success(f"✅ Berhasil diunggah dan dipublish sebagai: {layer_name}")
            st.write("🌍 URL Layer:", published_item.url)

            # Bersihkan file sementara
            os.remove(zip_path)

        except Exception as e:
            st.error(f"Terjadi kesalahan: {e}")
