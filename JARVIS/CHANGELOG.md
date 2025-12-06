# Changelog

All notable changes to the JARVIS project will be documented in this file.

## [Unreleased] - 2024-12-06

### Changed
- **Voice**: Changed default voice from Male (David) to Female (Zira)
  - Updated `JARVIS.py` line 49: `voices[0]` → `voices[1]`
  - Updated `JarvisWithoutGUI.py` line 38: `voices[0]` → `voices[1]`
  - Updated `config.template.py` default setting
  - Updated all documentation to reflect female voice as default

### Removed
- **COVID-19 Tracking Feature**: Removed all COVID-19 related functionality from the project
  - Deleted `state.py` module (Indian state mappings)
  - Removed `Covid()` function from `JARVIS.py`
  - Removed `Covid()` function from `JarvisWithoutGUI.py`
  - Removed COVID-19 command handlers from both main files
  - Removed `from state import state` import statements
  - Updated README.md to remove COVID-19 feature mentions
  - Updated README.md modules list to remove `covid-india` package reference
  - Updated project motivation section in README.md

### Changed
- Cleaned up import statements in both main files
- Updated documentation to reflect current feature set

### Technical Details
- Files Modified:
  - `JARVIS.py`
  - `JarvisWithoutGUI.py`
  - `README.md`
- Files Deleted:
  - `state.py`

### Notes
- All code passes syntax validation
- No breaking changes to other features
- Project remains fully functional without COVID-19 tracking
