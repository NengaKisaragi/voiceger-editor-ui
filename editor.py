"""同梱の Voiceger Editor のコマンド（TUI・環境チェック・規約の同意）を実行する。

Voicegerの仮想環境のPythonで実行する。例: python editor.py --check
"""

import sys

from voiceger_editor.entrypoint import main

if __name__ == "__main__":
    sys.exit(main())
