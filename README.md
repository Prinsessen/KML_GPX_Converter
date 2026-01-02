# KML_GPX_Converter

A Python script to convert KML (Keyhole Markup Language) files to GPX (GPS Exchange Format) files.

## Features

- Converts KML waypoints to GPX waypoints
- Converts KML LineStrings to GPX tracks
- Preserves names, descriptions, and elevation data
- No external dependencies (uses only Python standard library)

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only Python standard library)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Prinsessen/KML_GPX_Converter.git
cd KML_GPX_Converter
```

2. Make the script executable (optional):
```bash
chmod +x kml_to_gpx.py
```

3. The script is ready to use! No additional packages need to be installed.

## Usage

```bash
python3 kml_to_gpx.py input.kml output.gpx
```

### Example

```bash
python3 kml_to_gpx.py myroute.kml myroute.gpx
```

## Features Supported

- **Points**: KML Placemarks with Point geometry are converted to GPX waypoints
- **Tracks**: KML Placemarks with LineString geometry are converted to GPX tracks
- **Metadata**: Names and descriptions are preserved
- **Elevation**: Elevation data is preserved when available

## License

MIT License