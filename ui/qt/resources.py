import os

# ==========================================
# PROJECT ROOT
# ==========================================

PROJECT_ROOT = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "..",
        ".."
    )
)

# ==========================================
# ASSET PATHS
# ==========================================

ASSETS = os.path.join(PROJECT_ROOT, "assets")

ANIMATIONS = os.path.join(
    ASSETS,
    "animations"
)

ICONS = os.path.join(
    ASSETS,
    "icons"
)

# ==========================================
# HELPERS
# ==========================================

def animation(name: str):

    return os.path.join(
        ANIMATIONS,
        name
    )


def icon(name: str):

    return os.path.join(
        ICONS,
        name
    )


def asset(name: str):

    return os.path.join(
        ASSETS,
        name
    )

# ==========================================
# DEBUG
# ==========================================

if __name__ == "__main__":

    print("=" * 50)
    print("PROJECT ROOT :", PROJECT_ROOT)
    print("ASSETS       :", ASSETS)
    print("ANIMATIONS   :", ANIMATIONS)
    print("ICONS        :", ICONS)
    print("=" * 50)