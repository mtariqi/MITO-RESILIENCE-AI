# Data directories

- `raw/public`: immutable public-source inputs permitted for local storage.
- `raw/controlled`: controlled-access inputs; never commit contents.
- `external`: reference annotations and gene sets.
- `interim`: reproducible intermediate files.
- `processed`: analysis-ready de-identified derivatives.
- `metadata`: data dictionaries, manifests, checksums, and dataset registry.

Only small, non-sensitive demonstration data should be tracked by Git.
