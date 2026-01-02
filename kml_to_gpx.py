#!/usr/bin/env python3
"""
KML to GPX Converter
This script converts KML files to GPX format.
"""

import argparse
import sys
from xml.etree import ElementTree as ET
from datetime import datetime
from tqdm import tqdm


def parse_kml_coordinates(coord_string):
    """Parse KML coordinate string into list of (lon, lat, ele) tuples."""
    coordinates = []
    coord_string = coord_string.strip()
    
    for coord in coord_string.split():
        parts = coord.split(',')
        if len(parts) >= 2:
            lon = parts[0]
            lat = parts[1]
            ele = parts[2] if len(parts) > 2 else '0'
            coordinates.append((lon, lat, ele))
    
    return coordinates


def kml_to_gpx(kml_file, gpx_file):
    """Convert a KML file to GPX format."""
    
    # Parse KML file
    tree = ET.parse(kml_file)
    root = tree.getroot()
    
    # Handle KML namespace
    namespace = {'kml': 'http://www.opengis.net/kml/2.2'}
    if root.tag.startswith('{'):
        ns = root.tag[1:].split('}')[0]
        namespace = {'kml': ns}
    
    # Create GPX root element
    gpx = ET.Element('gpx', {
        'version': '1.1',
        'creator': 'KML to GPX Converter',
        'xmlns': 'http://www.topografix.com/GPX/1/1',
        'xmlns:xsi': 'http://www.w3.org/2001/XMLSchema-instance',
        'xsi:schemaLocation': 'http://www.topografix.com/GPX/1/1 http://www.topografix.com/GPX/1/1/gpx.xsd'
    })
    
    # Add metadata
    metadata = ET.SubElement(gpx, 'metadata')
    time_elem = ET.SubElement(metadata, 'time')
    time_elem.text = datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')
    
    # Process Placemarks
    placemarks = root.findall('.//kml:Placemark', namespace)
    if not placemarks:
        # Try without namespace
        placemarks = root.findall('.//Placemark')
    
    print(f"Processing {len(placemarks)} placemarks...")
    for placemark in tqdm(placemarks, desc="Converting", unit="placemark"):
        # Get name
        name_elem = placemark.find('kml:name', namespace)
        if name_elem is None:
            name_elem = placemark.find('name')
        name = name_elem.text if name_elem is not None else 'Unnamed'
        
        # Get description
        desc_elem = placemark.find('kml:description', namespace)
        if desc_elem is None:
            desc_elem = placemark.find('description')
        description = desc_elem.text if desc_elem is not None else ''
        
        # Check for Point
        point = placemark.find('.//kml:Point/kml:coordinates', namespace)
        if point is None:
            point = placemark.find('.//Point/coordinates')
        
        if point is not None:
            coords = parse_kml_coordinates(point.text)
            if coords:
                wpt = ET.SubElement(gpx, 'wpt', {
                    'lat': coords[0][1],
                    'lon': coords[0][0]
                })
                if coords[0][2] != '0':
                    ele = ET.SubElement(wpt, 'ele')
                    ele.text = coords[0][2]
                name_tag = ET.SubElement(wpt, 'name')
                name_tag.text = name
                if description:
                    desc_tag = ET.SubElement(wpt, 'desc')
                    desc_tag.text = description
        
        # Check for LineString (track)
        linestring = placemark.find('.//kml:LineString/kml:coordinates', namespace)
        if linestring is None:
            linestring = placemark.find('.//LineString/coordinates')
        
        if linestring is not None:
            coords = parse_kml_coordinates(linestring.text)
            if coords:
                trk = ET.SubElement(gpx, 'trk')
                trk_name = ET.SubElement(trk, 'name')
                trk_name.text = name
                if description:
                    trk_desc = ET.SubElement(trk, 'desc')
                    trk_desc.text = description
                
                trkseg = ET.SubElement(trk, 'trkseg')
                for lon, lat, ele in coords:
                    trkpt = ET.SubElement(trkseg, 'trkpt', {
                        'lat': lat,
                        'lon': lon
                    })
                    if ele != '0':
                        ele_tag = ET.SubElement(trkpt, 'ele')
                        ele_tag.text = ele
    
    # Write GPX file
    tree = ET.ElementTree(gpx)
    ET.indent(tree, space='  ')
    tree.write(gpx_file, encoding='utf-8', xml_declaration=True)
    
    print(f"Successfully converted {kml_file} to {gpx_file}")


def main():
    """Main function to handle command line arguments."""
    parser = argparse.ArgumentParser(
        description='Convert KML files to GPX format',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 kml_to_gpx.py input.kml output.gpx
  python3 kml_to_gpx.py myroute.kml myroute.gpx
        """
    )
    
    parser.add_argument('input', help='Input KML file')
    parser.add_argument('output', help='Output GPX file')
    
    args = parser.parse_args()
    
    try:
        kml_to_gpx(args.input, args.output)
    except FileNotFoundError:
        print(f"Error: Input file '{args.input}' not found", file=sys.stderr)
        sys.exit(1)
    except ET.ParseError as e:
        print(f"Error: Failed to parse KML file: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
