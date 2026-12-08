from functools import partial

from common.attachments import weld
from common.cli import main


if __name__ == "__main__":
    raise SystemExit(main("C-221", partial(weld, isaac_matched=True, artic=True)))
