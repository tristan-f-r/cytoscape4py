from datetime import datetime
from pathlib import Path
import shutil
import tempfile

def create_session(output: str):
    with tempfile.TemporaryDirectory() as parent_tmpdir:
        # Top-level wrapping folder of the format `CytoscapeSession-YYYY_MM_DD-HH_MM`.
        current_dir = Path(parent_tmpdir, "CytoscapeSession-{:%Y_%m_%d-%H_%M}".format(datetime.now()))

        # Make the version file
        (current_dir / "3.0.0.version").touch()

        shutil.make_archive(output, 'zip', parent_tmpdir)
