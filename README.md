# cytoscape4py

Python implementations of the newest [Cytoscape](https://cytoscape.org/) formats.
To generate Cytoscape files using Cytoscape, check out
[py4cytoscape](https://py4cytoscape.readthedocs.io) instead.

This library is useful if you want to avoid running Cytoscape to create Cytoscape files
(i.e. fast Cytoscape file generation). If you want more complicated uses out of Cytoscape,
this library may not be for you.

*Do not reference the Cytoscape source code when writing this software.*
This repository uses a weaker license than Cytoscape. We still reference the
[Cytoscape Wiki](https://wikiold.cytoscape.org/Welcome).

## .cys

`cytoscape4py` provides support for Cytoscape Session files.

Note that the `.cys` implementation here is reverse-engineered.
We provide a known description of it in `docs/cys.md`.

## .cx2

`.cx2` support is provided by [`ndex2`](https://ndex2.readthedocs.io).
