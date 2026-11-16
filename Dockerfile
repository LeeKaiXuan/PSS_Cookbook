FROM zensical/zensical:0.1.1

# zensical.toml imports the badge extension by module name, so install it into
# the image; rebuild the image after changing extensions/ or pyproject.toml.
COPY pyproject.toml /tmp/pss-cookbook/
COPY extensions /tmp/pss-cookbook/extensions
RUN pip install --no-cache-dir /tmp/pss-cookbook && rm -rf /tmp/pss-cookbook
