# Names that vulture reports as unused but are intentional.
# Used with: vulture . vulture_whitelist.py --min-confidence 80

# vendors/cas_to_hspip/HSPiP_CLI_v7.py is a vendored copy of the HSPiP CLI glue script;
# its unused shutil import is left unchanged.
shutil  # noqa: F821, B018
