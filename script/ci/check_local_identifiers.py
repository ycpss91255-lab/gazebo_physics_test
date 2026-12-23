from pathlib import Path
import re
import subprocess


FAKE_HOME_USERS = {"alice", "bob", "user"}
DOCKER_HUB_NAMESPACES = {"gzws", "jrottenberg", "library", "local", "osrf", "ros"}
PUBLIC_REGISTRIES = {"ghcr.io", "quay.io", "registry.k8s.io"}
TEMP_PATH = re.compile(r"/tmp/" r"claude-")
HOME_PATH = re.compile(r"/home/(?P<user>[\w.-]+)")
COMPONENT = r"[a-z0-9]+(?:[._-]+[a-z0-9]+)*"
REGISTRY = rf"(?:localhost|{COMPONENT}(?=:[0-9]+/)|[a-z0-9-]+(?:\.[a-z0-9-]+)+)"
IMAGE = (
    rf"(?:(?P<registry>{REGISTRY}(?::[0-9]+)?)/)?"
    rf"(?P<namespace>{COMPONENT})/(?:{COMPONENT}/)*{COMPONENT}"
)
TAG = r":[\w][\w.-]*"
DIGEST = r"@sha256:[a-fA-F0-9]{64}"
VERSION = rf"(?:{TAG}(?:{DIGEST})?|{DIGEST})"
IMAGE_START = r"(?<![\w./:@<>-])"
IMAGE_END = r"(?![\w./:@-])"
TAGGED_IMAGE = re.compile(IMAGE_START + IMAGE + VERSION + IMAGE_END)
IMAGE_VALUE = re.compile(
    r"""(?ix)
    (?: ^\s*(?:-\s*)?(?:export\s+)?["']?[a-z_]*image["']?\s*[:=]\s* |
        ^\s*FROM\s+(?:--platform=\S+\s+)? )
    ["']?
    """ + IMAGE + IMAGE_END
)
DOCKER_COMMAND = re.compile(
    r"\b(?:docker|podman)\s+(?:image\s+)?(?:pull|push|tag|run|create)\s+([^\n`]+)"
)
UNTAGGED_IMAGE = re.compile(IMAGE_START + IMAGE + IMAGE_END)


def image_namespaces(line):
    matches = {match.start("namespace"): match for match in TAGGED_IMAGE.finditer(line)}
    value = IMAGE_VALUE.match(line)
    if value:
        matches.setdefault(value.start("namespace"), value)
    for command in DOCKER_COMMAND.finditer(line):
        for match in UNTAGGED_IMAGE.finditer(line, *command.span(1)):
            matches.setdefault(match.start("namespace"), match)
    for match in matches.values():
        registry = match["registry"]
        if registry in PUBLIC_REGISTRIES:
            continue
        if registry in {None, "docker.io", "index.docker.io"} and (
            match["namespace"] in DOCKER_HUB_NAMESPACES
        ):
            continue
        yield match


def findings(line):
    line = line.replace(r"\/", "/")
    return (
        ["temporary path" for _ in TEMP_PATH.finditer(line)]
        + ["home path" for match in HOME_PATH.finditer(line) if match["user"] not in FAKE_HOME_USERS]
        + ["image namespace" for _ in image_namespaces(line)]
    )


def main():
    root = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
    paths = subprocess.check_output(
        ["git", "ls-files", "-z", "--", ".", ":(exclude,top).base"], cwd=root
    )
    failed = False
    for name in filter(None, paths.split(b"\0")):
        path = root / name.decode(errors="surrogateescape")
        if path.is_symlink():
            data = str(path.readlink()).encode(errors="surrogateescape")
        elif path.is_file():
            data = path.read_bytes()
        else:
            continue
        if b"\0" in data:
            continue
        for number, line in enumerate(data.decode(errors="replace").splitlines(), 1):
            for finding in findings(line):
                print(f"{path.relative_to(root)}:{number}: {finding}")
                failed = True
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
