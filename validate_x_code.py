"""
简单的 X 语言语法检查脚本。

用法一（直接在本文件里填入待检查代码）：
    1. 修改下面 CODE 变量，把三引号中的内容替换成你的 X 语言代码。
    2. 在终端运行（与 validator.py 同级目录）：
         python validate_x_code.py

用法二（从 .x 文件读取，可选）：
    python validate_x_code.py your_file.x
"""

import sys
from pathlib import Path

from validator import XCodeValidator


# ====== 方式一：直接在这里粘贴待检查的 X 代码 ======
CODE = """
discrete ExampleSystem
  port:
    event input bool start;
    event output real result;
  state:
    initial state Idle
    when entry() then
      statehold(0.1);
    end;
    when receive(start) then
      transition(Run)
    end;
    end;

    state Run
    when entry() then
      statehold(1.0);
    end;
    when timeover() then
      transition(Idle);
    end;
    end;

end;
""".strip()


def load_code_from_file(path: str) -> str:
    """从文件读取代码内容（如果指定了文件路径）"""
    p = Path(path)
    if not p.exists():
        print(f"❌ 文件不存在: {p}")
        sys.exit(1)
    return p.read_text(encoding="utf-8")


def main():
    # 如果命令行传入参数，则优先从文件读取
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
        print(f"📄 从文件读取待检查代码: {file_path}")
        code_content = load_code_from_file(file_path)
    else:
        print("✏️ 使用脚本内置的 CODE 变量作为待检查代码。")
        code_content = CODE

    print("\n========== 待检查代码预览（前 30 行） ==========")
    lines = code_content.splitlines()
    for i, line in enumerate(lines[:30], start=1):
        print(f"{i:02d}: {line}")
    if len(lines) > 30:
        print(f"... (共 {len(lines)} 行，仅展示前 30 行)")
    print("============================================\n")

    validator = XCodeValidator()
    result = validator.validate(code_content)

    if result.get("is_valid"):
        print("✅ 语法检查通过：代码符合 XLanguage.g4 定义的语法。")
    else:
        print("❌ 语法检查未通过，错误信息如下：")
        errors = result.get("errors", [])
        if not errors:
            print("   （没有返回具体错误信息，但 is_valid 为 False）")
        else:
            for err in errors:
                print(f"   - {err}")


if __name__ == "__main__":
    main()


