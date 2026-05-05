# Geolocated Photo Map

This project displays a set of geolocated photos on a Leaflet map. Each photo is represented by a marker that indicates the location and the direction the camera was pointing.

## How it Works

- The `index.html` file contains the Leaflet map.
- The map fetches photo metadata from `data.json`.
- Markers are placed on the map for each photo. Clicking a marker displays the photo.

## Updating the Data

To update the `data.json` file with new photos:

1.  Add your `.jpg` photos to the `photos/` directory.
2.  Install the necessary Python dependency:
    ```bash
    pip install -r requirements.txt
    ```
3.  Run the extraction script:
    ```bash
    python extract_pho.py
    ```

This will regenerate `data.json` with the latest photo information.
