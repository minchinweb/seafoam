# Test site for the "Open in Obsidian" link.
#
# This folder is the Obsidian vault too, so PATH is "." as in a real vault.
# Build from this folder:
#   uv run --no-project --with-editable ../.. --with markdown pelican -s pelicanconf.py
from pelican.plugins import seafoam

PATH = "."
OUTPUT_PATH = "output"

SITENAME = "Obsidian link test site"
SITEURL = ""
AUTHOR = "William Minchin"
TIMEZONE = "America/Edmonton"
DEFAULT_LANG = "en"
DEFAULT_DATE = "fs"
DEFAULT_PAGINATION = False

ARTICLE_PATHS = ["journal", "Notes"]
PAGE_PATHS = []
DISPLAY_SOURCE_PATH = True

PLUGINS = ["pelican.plugins.seafoam"]
# name of the vault as Obsidian shows it; enables the "Open in Obsidian" link
SEAFOAM_OBSIDIAN_VAULT = "obsidian-vault"
