import pathlib

def get_directory_structure(root_dir: str, depth: int | float = float("inf")) -> dict:
    """Liest die Struktur ein (wie zuvor)."""
    root = pathlib.Path(root_dir)
    structure = {"name": root.name, "type": "directory", "children": []}
    try:
        for path in sorted(root.iterdir(), key=lambda x: (x.is_file(), x.name.lower())):
            if path.is_dir() and depth > 0:
                structure["children"].append(get_directory_structure(path, depth=depth-1))
            else:
                structure["children"].append({"name": path.name, "type": "file", "suffix": path.suffix.lower()})
    except PermissionError:
        structure["children"].append({"name": "Permission Denied", "type": "error"})
    return structure


def get_icon(item):
    """
    Mapping-Funktion für Icons. 
    Hier kannst du problemlos weitere Endungen hinzufügen.
    """
    # Standard-Icons
    if item.get("type") == "directory":
        return "📁"
    
    suffix = item.get("suffix", "")
    
    # Mapping-Tabelle für Dateitypen
    icon_mapping = {
        ".py": "🐍",
        ".pyc": "❄️",
        ".ipynb": "📓",
        ".js": "🟨",
        ".md": "📝",
        ".txt": "📄",
        ".tex": "⚛️",
        ".pdf": "📕",
        ".jpg": "🖼️",
        ".png": "🖼️",
        ".zip": "📦",
        ".csv": "📊",
        ".json": "⚙️",
        ".exe": "⚙️",
        ".yaml": "⚙️",
        ".html": "🌐",
        # Hier einfach weitere hinzufügen...
    }
    
    # Rückgabe des Icons oder eines Standard-Icons, falls Endung unbekannt
    return icon_mapping.get(suffix, "📄")

def export_to_markdown_tree(structure, column_width=40):
    """
    Erstellt einen Baum mit vorbereitetem Platz für manuelle Beschreibungen.
    'column_width' definiert den Startpunkt der Kommentarspalte.
    """
    def build_tree(data, prefix=""):
        lines = []
        children = data.get("children", [])
        for i, child in enumerate(children):
            is_last = (i == len(children) - 1)
            connector = "└── " if is_last else "├── "
            icon = get_icon(child)
            
            # Zeile ohne Beschreibung bauen
            content = f"{prefix}{connector}{icon} {child['name']}"
            
            # Padding berechnen: Füllt die Zeile bis zur column_width mit Leerzeichen auf
            # Mindestens 4 Leerzeichen Abstand, falls der Name zu lang ist.
            padding = " " * max(4, (column_width - len(content)))
            
            # Zeile mit Platzhalter für Beschreibung hinzufügen
            lines.append(f"{content}{padding}# ")
            
            if child["type"] == "directory":
                new_prefix = prefix + ("    " if is_last else "│   ")
                lines.extend(build_tree(child, new_prefix))
        return lines

    md_output = [
        f"### Projektstruktur: {structure['name']}",
        "```text",
        f"📁 {structure['name']}".ljust(column_width) + "# Root"
    ]
    md_output.extend(build_tree(structure))
    md_output.append("```")
    
    return "\n".join(md_output)