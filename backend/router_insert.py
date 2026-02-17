import re

# def to_component_name(raw):
#     raw = raw.replace(".js", "").replace(".jsx", "")
#     raw = raw.strip().capitalize()
#     return raw

def insert_route_in_appjs(file_content, component_name, component_path, route_path):
    # component_name = to_component_name(component_name)

    # Ensure correct path format
    if not component_path.endswith(".js"):
        component_path += ".js"

    import_line = f'import {component_name} from "{component_path}";'

    # -------------------------------
    # Insert import ONLY once
    # -------------------------------
    if import_line not in file_content:
        imports = re.findall(r"^import .*?;$", file_content, flags=re.MULTILINE)
        if imports:
            last_import = imports[-1]
            file_content = file_content.replace(last_import, last_import + "\n" + import_line)
        else:
            file_content = import_line + "\n" + file_content

    # Build valid JSX
    route_line = f'        <Route path="{route_path}" element={{<{component_name} />}} />'

    # -------------------------------
    # CASE 1: React Router exists
    # -------------------------------
    match_routes = re.search(r"<Routes[^>]*>(.*?)</Routes>", file_content, re.DOTALL)
    if match_routes:
        block = match_routes.group(1)
        new_block = block + "\n" + route_line
        return file_content.replace(block, new_block)

    # -------------------------------
    # CASE 2: CREATE ROUTER STRUCTURE automatically
    # -------------------------------
    # Insert BrowserRouter import if missing
    if "BrowserRouter" not in file_content:
        file_content = file_content.replace(
            "import React",
            'import React\nimport { BrowserRouter, Routes, Route } from "react-router-dom";'
        )

    # Find return block
    match_return = re.search(r"return\s*\((.*?)\);", file_content, re.DOTALL)
    if not match_return:
        # fallback: append at top
        router_block = (
            f"<BrowserRouter>\n"
            f"  <Routes>\n"
            f"{route_line}\n"
            f"  </Routes>\n"
            f"</BrowserRouter>"
        )
        return file_content + "\n" + router_block

    original_return = match_return.group(1)

    # Wrap the ENTIRE return with BrowserRouter + Routes
    new_return = (
        "<BrowserRouter>\n"
        "  <Routes>\n"
        f"{route_line}\n"
        "  </Routes>\n"
        f"{original_return}\n"
        "</BrowserRouter>"
    )

    updated_content = file_content.replace(original_return, new_return)
    return updated_content
