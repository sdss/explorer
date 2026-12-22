"""Theme helpers shared by dashboard components."""

import solara as sl


def use_dark() -> bool:
    """Return whether the dashboard is in dark mode, following the theme toggle.

    ipyvuetify 3 no longer syncs ``dark_effective`` back from the browser, so
    ``solara.lab.use_dark_effective`` stays at its page-load value. Prefer the
    toggle's explicit ``dark`` setting, falling back to ``dark_effective`` in auto mode.

    Returns
    -------
    bool
        True if the dark theme is active.
    """
    dark = sl.use_trait_observe(sl.lab.theme, "dark")
    dark_effective = sl.use_trait_observe(sl.lab.theme, "dark_effective")
    return bool(dark_effective) if dark is None else dark
