from copy import deepcopy
from pathlib import Path

import folium
import gpx
from gpxplotter import (
    add_all_tiles,
    add_segment_to_map,
    create_folium_map,
    read_gpx_file,
)


def read_usr_gpx_file(fname: str) -> gpx.GPX:

    gpx_fpath = Path(".") / "input" / fname
    return gpx.read_gpx(gpx_fpath)


def remove_waypoints(gpx_in: gpx.GPX) -> gpx.GPX:

    gpx_out = deepcopy(gpx_in)
    gpx_out.wpt = []

    return gpx_out


def write_gpx(gpx_out: gpx.GPX, fname: str) -> bool:

    fpath = Path(".") / "output" / fname
    gpx_out.write_gpx(fpath)

    return True


def visualize_gpx(fname: gpx.GPX) -> bool:

    gpx_path = Path(".") / "output" / fname
    map_path = Path(".") / "output" / "visual.html"

    gpx_map = create_folium_map(tiles="kartverket_topo4")
    # Add pre-defined tiles
    add_all_tiles(gpx_map)

    for track in read_gpx_file(str(gpx_path)):
        for segment in track["segments"]:
            add_segment_to_map(gpx_map, segment)

    # Add layer control to change tiles
    folium.LayerControl(sortLayers=True).add_to(gpx_map)

    # Save as HTML page
    gpx_map.save(map_path)

    return True


if __name__ == "__main__":
    gpx_in = read_usr_gpx_file("COURSE_452049607.gpx")
    gpx_out = remove_waypoints(gpx_in)
    write_gpx(gpx_out, "output.gpx")
    visualize_gpx("output.gpx")
