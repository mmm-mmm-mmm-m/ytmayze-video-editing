#!/usr/bin/env python3
"""Report EffectCraft layer spread and verify a timeline-only cleanup."""
import argparse
import json
from collections import defaultdict
from itertools import combinations
from pathlib import Path

TICKS = 254_016_000_000


def load_project(path):
    project = json.loads(path.read_bytes())
    if project.get("schema") != 2:
        raise ValueError(f"{path.name}: expected EffectCraft project schema 2")
    return project


def active_comp(project):
    return project["items"][str(project["activeComp"])]["kind"]


def media_channels(project, layer):
    source = layer["source"]
    if source["type"] == "Footage":
        footage = project["items"][str(source["item"])]["kind"]
        return footage.get("has_video", True), footage.get("has_audio", True)
    return True, source["type"] == "Comp"


def playing_channels(project, layer):
    picture, sound = media_channels(project, layer)
    switches = layer["switches"]
    return picture and switches["video"], sound and switches["audio"]


def channel_rows(project, start, end):
    events = defaultdict(list, {start: [], end: []})
    layers = active_comp(project)["layers"]
    solo = any(layer["switches"].get("solo") for layer in layers)
    for row, layer in enumerate(layers, 1):
        if solo and not layer["switches"].get("solo"):
            continue
        if not any(playing_channels(project, layer)):
            continue
        left = max(start, layer["in_point"])
        right = min(end, layer["out_point"])
        if left < right:
            events[left].append((row, True))
            events[right].append((row, False))
    current = set()
    points = sorted(events)
    for left, right in zip(points, points[1:]):
        for row, entering in events[left]:
            if entering:
                current.add(row)
            else:
                current.remove(row)
        if current:
            yield left, right, sorted(current)


def describe(project, at, limit):
    comp = active_comp(project)
    layers = comp["layers"]
    start, end = comp["work_area"]
    spans = [
        (rows[-1] - rows[0] + 1, a, b, rows)
        for a, b, rows in channel_rows(project, start, end) if len(rows) > 1
    ]
    print(f"{len(layers)} layers | work area {start / TICKS:.3f}–{end / TICKS:.3f}s")
    if spans:
        total = sum(b - a for _, a, b, _ in spans)
        average = sum(width * (b - a) for width, a, b, _ in spans) / total
        maximum = max(width for width, *_ in spans)
        print(f"Row span with 2+ playing layers: {average:.1f} average (time-weighted), {maximum} max")
        # Measure empty rows inside a live stack, so a genuinely dense moment
        # does not automatically rank worse than scattered companions.
        widest = sorted(spans, key=lambda s: (s[0] - len(s[3]), s[2] - s[1]), reverse=True)
        for width, a, b, rows in widest[:limit]:
            print(f"  {a / TICKS:7.3f}–{b / TICKS:7.3f}s: rows {rows[0]}–{rows[-1]}"
                  f" ({len(rows)} playing, {width - len(rows)} intervening)")
            print(f"    {layers[rows[0] - 1]['name']} → {layers[rows[-1] - 1]['name']}")
    if at is not None:
        tick = round(at * TICKS)
        print(f"Playing at {at:.3f}s composition time")
        for _, _, rows in channel_rows(project, tick, tick + 1):
            for row in rows:
                layer = layers[row - 1]
                video, audio = playing_channels(project, layer)
                print(f"  {row:4} {'V' if video else ' '}{'A' if audio else ' '}  {layer['name']}")


def settings_without_layers(project):
    comp_id = str(project["activeComp"])
    item = project["items"][comp_id]
    comp = active_comp(project)
    comp_settings = {key: value for key, value in comp.items() if key != "layers"}
    return {**project, "items": {**project["items"], comp_id: {**item, "kind": comp_settings}}}


def has_index_reference(node):
    if isinstance(node, list):
        return any(has_index_reference(child) for child in node)
    if not isinstance(node, dict):
        return False
    if node.get("expression"):
        return True
    if any(str(node.get(tag, "")).lower() in {"layer", "layerref", "layerindex"}
           for tag in ("kind", "t")):
        return True
    return any(has_index_reference(value) for value in node.values()
               if isinstance(value, (dict, list)))


def requires_special_review(layer):
    switches = layer["switches"]
    return (
        layer["parent"] is not None or layer["track_matte"] is not None
        or layer["source"]["type"] in {"Camera", "Light", "Comp"}
        or any(switches.get(flag) for flag in ("solo", "three_d", "collapse"))
        or switches.get("frame_blend") not in (None, "Off")
        or has_index_reference(layer["props"])
    )


def verify(before, after):
    if settings_without_layers(before) != settings_without_layers(after):
        raise ValueError("Project, media, other compositions, or active composition settings changed")
    comp = active_comp(before)
    original = comp["layers"]
    revised = active_comp(after)["layers"]
    by_id = {layer["id"]: layer for layer in revised}
    if len(original) != len(revised) or len(by_id) != len(revised):
        raise ValueError("Layer count changed or a layer ID is duplicated")
    for layer in original:
        l_id = layer["id"]
        updated = by_id.get(l_id, {})
        if {k: v for k, v in layer.items() if k not in {"name", "label"}} != {
            k: v for k, v in updated.items() if k not in {"name", "label"}
        }:
            raise ValueError(f"Layer {l_id} ({layer['name']}) changed outside name and label")

    positions = {layer["id"]: row for row, layer in enumerate(revised)}
    flags = [layer["name"] for layer in original if requires_special_review(layer)]
    reordered = [layer["id"] for layer in original] != list(positions)
    renamed = any(layer["name"] != by_id[layer["id"]]["name"] for layer in original)
    if flags and (reordered or renamed):
        raise ValueError("Layer-index, matte, parent, nested composition, 3D, frame-blend,"
                         f" or solo dependencies need separate review ({', '.join(flags[:5])})")

    rate = comp["frame_rate"]
    shutter_frames = max(abs(comp["shutter_phase"]), abs(comp["shutter_phase"] + comp["shutter_angle"])) / 360
    shutter_guard = max(1, 2 * shutter_frames)
    blur_margin = round(TICKS * rate["den"] / rate["num"] * shutter_guard)
    picture = {}
    sound = {}
    for layer in original:
        layer_id = layer["id"]
        has_picture, has_sound = media_channels(before, layer)
        switches = layer["switches"]
        picture[layer_id] = has_picture and (switches["video"] or not switches["audio"])
        sound[layer_id] = has_sound and switches["audio"]

    protected = 0
    for upper, lower in combinations(original, 2):
        u, l = upper["id"], lower["id"]
        left = max(upper["in_point"], lower["in_point"])
        right = min(upper["out_point"], lower["out_point"])
        blurred = comp.get("enable_motion_blur", True) and (
            upper["switches"]["motion_blur"] or lower["switches"]["motion_blur"]
        )
        needs_picture_order = picture[u] and picture[l] and (
            left < right or blurred and left <= right + blur_margin
        )
        needs_audio_order = sound[u] and sound[l] and left < right
        if needs_picture_order or needs_audio_order:
            protected += 1
            if positions[u] > positions[l]:
                raise ValueError(f"Overlapping layer order changed: {upper['name']} / {lower['name']}")
    print(f"Verified all {len(original)} layer payloads and {protected} protected layer pairs")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--before", type=Path, help="Saved source for a sort, name and label only pass")
    parser.add_argument("--at", type=float, help="Also list playing rows at this composition second")
    parser.add_argument("--limit", type=int, default=5, help="Maximum scattered spans to list")
    args = parser.parse_args()
    try:
        project = load_project(args.project)
        if args.before:
            before = load_project(args.before)
            print("Source")
            describe(before, args.at, 0)
            print("Revision")
        describe(project, args.at, max(0, args.limit))
        if args.before:
            verify(before, project)
    except (ValueError, KeyError, OSError) as error:
        parser.exit(1, f"Timeline check: {error}\n")


if __name__ == "__main__":
    main()
