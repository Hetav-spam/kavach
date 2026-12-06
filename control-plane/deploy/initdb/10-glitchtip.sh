#!/bin/sh
# Separate database for GlitchTip, so crash data never mixes with business records.
set -e
psql -v ON_ERROR_STOP=1 -U "$POSTGRES_USER" -d "$POSTGRES_DB" -c "CREATE DATABASE glitchtip"
