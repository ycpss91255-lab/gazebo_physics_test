import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest


ROOT = Path(__file__).resolve().parents[2]


class RecordDemoTest(unittest.TestCase):
    def test_each_mode_requests_fresh_law_footage(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            script = root / "script/ci/record_demo.sh"
            script.parent.mkdir(parents=True)
            shutil.copy(ROOT / "script/ci/record_demo.sh", script)
            docker = root / "docker"
            docker.write_text(
                '#!/usr/bin/env bash\n'
                'printf "%s\\n" "$@" > "$DOCKER_LOG"\n'
                'mkdir -p .demo-artifacts/law-videos\n'
                'for item in B-218 D1; do\n'
                '  printf "%s\\n" "$item" > ".demo-artifacts/law-videos/$item.mp4"\n'
                'done\n'
            )
            docker.chmod(0o755)
            log = root / "docker.log"
            env = dict(os.environ, PATH=f"{root}:{os.environ['PATH']}",
                       DOCKER_LOG=str(log), PHYSICS_VIDEO_IMAGE="fixture")
            for mode, item in (("carry", "B-218"), ("d1", "D1")):
                with self.subTest(mode=mode):
                    result = subprocess.run(["bash", script, mode], env=env, cwd=root,
                                            capture_output=True, text=True)
                    self.assertIn("record_law_videos.py", log.read_text())
                    self.assertIn(item, log.read_text().splitlines())
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertEqual((root / ".demo-artifacts/demo.mp4").read_text().strip(), item)
