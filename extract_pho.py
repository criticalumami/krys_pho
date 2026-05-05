import os
import json
import exifread

def convert_to_degrees(value):
    """Converts GPS coordinates to decimal degrees"""
    d, m, s = value.values
    return (d.num / d.den) + (m.num / m.den / 60.0) + (s.num / s.den / 3600.0)

def extract_photo_data(folder_path):
    photo_data = []
    
    for filename in os.listdir(folder_path):
        if filename.lower().endswith('.jpg'):
            file_path = os.path.join(folder_path, filename)
            
            with open(file_path, 'rb') as f:
                tags = exifread.process_file(f, details=False)
                
                # Check if GPS data exists
                if 'GPS GPSLatitude' in tags and 'GPS GPSLongitude' in tags:
                    lat = convert_to_degrees(tags['GPS GPSLatitude'])
                    if tags['GPS GPSLatitudeRef'].printable != 'N':
                        lat = -lat
                        
                    lng = convert_to_degrees(tags['GPS GPSLongitude'])
                    if tags['GPS GPSLongitudeRef'].printable != 'E':
                        lng = -lng
                        
                    # Extract direction if available (default to 0 if not)
                    direction = 0
                    if 'GPS GPSImgDirection' in tags:
                        dir_tag = tags['GPS GPSImgDirection'].values[0]
                        direction = dir_tag.num / dir_tag.den

                    photo_data.append({
                        "filename": f"photos/{filename}",
                        "lat": lat,
                        "lng": lng,
                        "direction": direction
                    })
                    print(f"Processed: {filename}")
                else:
                    print(f"No GPS data found in: {filename}")

    # Save to JSON
    with open('data.json', 'w') as outfile:
        json.dump(photo_data, outfile, indent=4)
    print(f"\nSuccess! Extracted data for {len(photo_data)} photos to data.json")

# Run the extraction on the photos folder
extract_photo_data('photos')