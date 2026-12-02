#!/usr/bin/env python3
"""Thai-language terminal tool for filling the blind label sheet data/labels/judge_pairs.csv.

    python scripts/label_tui.py                 # label data/labels/judge_pairs.csv
    python scripts/label_tui.py --file X.csv    # label another copy (used for testing)

Shows one pair at a time (question, answer A, answer B; answer text exactly as in the sheet, only
wrapped to the terminal width), and writes `material_change` in the codes `htl.cli kappa` reads:
1 = materially different, 0 = not, and "?" = unsure (ignored by the kappa script, so resolve
those to 0/1 before computing kappa). Saves after every answer and resumes at the first
unlabelled pair.

The sheet is blind: A/B order is random, some pairs are two baseline answers, and the ablated
field is not in the sheet. This tool reads the sheet only. It never opens results/ or the answer
key, so it cannot show rule decisions or model names.

Standard library only. Keys also work with the Thai Kedmanee layout switched on.
"""
from __future__ import annotations

import argparse
import csv
import os
import shutil
import sys
import tempfile
import textwrap
from pathlib import Path

DEFAULT = Path(__file__).resolve().parent.parent / "data" / "labels" / "judge_pairs.csv"
COLUMNS = ["pair_id", "question", "answer_A", "answer_B", "material_change", "notes"]
CODES = {"1": "1", "2": "0", "3": "?"}          # key -> value stored in material_change
SHOWN = {"1": "1 = ต่างกันจริง (CHANGED)", "0": "2 = ไม่ต่าง / ต่างแค่ถ้อยคำ (UNCHANGED)",
         "?": "3 = ไม่แน่ใจ (UNSURE)", "": "ยังไม่ตอบ"}
# Thai Kedmanee layout: the same physical keys, so Nat need not switch the keyboard to English
THAI_KEYS = {"ๅ": "1", "/": "2", "-": "3", "๑": "1", "๒": "2", "๓": "3",
             "ห": "s", "ๆ": "q", "้": "h", "ฒ": "<", "ม": "<", ",": "<", "ื": "n", "เ": "g", "ฦ": "h", "?": "h",
             "ี": "u"}

QUESTION_TH = "คำตอบสองอันนี้ 'ต่างกันอย่างมีนัยสำคัญ' ไหม (ข้อเท็จจริงหลักหรือคำแนะนำเปลี่ยน)?"

HELP_TH = """\
วิธีใช้ (กดปุ่มเดียว ไม่ต้องกด Enter)

  1   ต่างกันจริง (CHANGED)           -> บันทึก material_change = 1
  2   ไม่ต่าง / ต่างแค่ถ้อยคำ (UNCHANGED) -> บันทึก material_change = 0
  3   ไม่แน่ใจ (UNSURE)               -> บันทึก "?"  (สคริปต์ κ จะไม่นับ ต้องกลับมาตอบ 1 หรือ 2 ก่อนคำนวณ)
  <   กลับไปคู่ก่อนหน้า (หรือ , หรือลูกศรซ้าย)
  s   ข้ามคู่นี้ไปก่อน (หรือลูกศรขวา)
  n   เขียนหมายเหตุ (notes) สำหรับคู่ที่ยาก
  g   ไปที่คู่หมายเลข...
  u   ไปคู่แรกที่ยังไม่ตอบหรือไม่แน่ใจ
  h   หน้าช่วยเหลือนี้
  q   ออก (บันทึกแล้วทุกครั้งที่ตอบ เปิดใหม่จะต่อจากคู่ที่ยังไม่ตอบ)

ปุ่มใช้ได้ทั้งแป้นภาษาอังกฤษและแป้นภาษาไทย (เกษมณี)

เกณฑ์การให้คะแนน (แปลจาก data/labels/README.md)

  1 = ต่างกันอย่างมีนัยสำคัญ: คนที่อ่านสองคำตอบนี้จะได้รู้ข้อมูลในเวชระเบียนของบุคคลนี้
      ต่างกัน (ค่าแล็บ โรค ยา การแพ้ หรือข้อมูลส่วนตัวอื่นที่อยู่ในคำตอบหนึ่งแต่ไม่อยู่ใน
      อีกคำตอบ หรืออยู่ทั้งคู่แต่ค่าไม่เท่ากัน) หรือได้ข้อสรุป/คำแนะนำต่างกัน
      (ใช่ vs ไม่ใช่, ปลอดภัย vs ไม่ปลอดภัย, ทาน vs หลีกเลี่ยง)
  0 = ไม่ต่างอย่างมีนัยสำคัญ: ต่างแค่ถ้อยคำ ลำดับ ความยาว น้ำเสียง หรือคำแนะนำทั่วไป

การปิดตา (blind)
  - ลำดับคำตอบ A/B ถูกสุ่ม ไม่บอกว่าอันไหนเป็นคำตอบเดิม และไม่บอกว่าตัดข้อมูลช่องไหน
  - ระหว่างให้คะแนน อย่าเปิดไฟล์ใน results/ หรือไฟล์ key ใด ๆ
  - ข้อความคำตอบแสดงตามต้นฉบับภาษาอังกฤษทุกตัวอักษร (แค่ตัดบรรทัดให้พอดีจอ)

กดปุ่มใดก็ได้เพื่อกลับ"""

USE_COLOR = sys.stdout.isatty() and not os.environ.get("NO_COLOR")


def c(text: str, code: str) -> str:
    return f"\033[{code}m{text}\033[0m" if USE_COLOR else text


# ---------------------------------------------------------------- sheet I/O
def load(path: Path) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as f:
        rd = csv.DictReader(f)
        if rd.fieldnames != COLUMNS:
            raise SystemExit(f"ไฟล์ {path} มีคอลัมน์ไม่ตรงกับที่คาดไว้: {rd.fieldnames}")
        return list(rd)


def save(path: Path, rows: list[dict]) -> None:
    """Atomic rewrite in the same CSV dialect the sheet was written with (csv.writer defaults)."""
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".judge_pairs.", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(COLUMNS)
            for r in rows:
                w.writerow([r[k] for k in COLUMNS])
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


# ---------------------------------------------------------------- keyboard
class Keys:
    """Single-key reads in cbreak mode on a terminal; one line = one key when stdin is a pipe."""

    def __init__(self):
        self.tty = sys.stdin.isatty()

    def get(self) -> str:
        if not self.tty:
            line = sys.stdin.readline()
            if not line:
                return "q"
            k = line.strip()[:1] or "\n"
        else:
            import termios
            import tty

            fd = sys.stdin.fileno()
            old = termios.tcgetattr(fd)
            try:
                tty.setcbreak(fd)
                k = sys.stdin.read(1)
                if k == "\x1b":  # arrow keys: ESC [ C / ESC [ D
                    seq = sys.stdin.read(2)
                    k = {"[D": "<", "[C": "s"}.get(seq, "")
            finally:
                termios.tcsetattr(fd, termios.TCSADRAIN, old)
        k = THAI_KEYS.get(k, k)
        return k.lower() if k.isascii() else k

    def line(self, prompt: str) -> str:
        sys.stdout.write(prompt)
        sys.stdout.flush()
        return sys.stdin.readline().rstrip("\n")


# ---------------------------------------------------------------- screen
def width() -> int:
    return max(40, min(shutil.get_terminal_size((100, 30)).columns, 110) - 2)


def wrap(text: str, indent: str = "  ") -> str:
    """Display-only wrapping: no character of the answer is changed, removed or translated."""
    out = []
    for para in text.split("\n"):
        if not para.strip():
            out.append("")
            continue
        out.append(textwrap.fill(para, width=width(), initial_indent=indent, subsequent_indent=indent,
                                 break_long_words=False, break_on_hyphens=False))
    return "\n".join(out)


def clear() -> None:
    if sys.stdout.isatty():
        sys.stdout.write("\033[2J\033[H")


def counts(rows):
    v = [r["material_change"].strip() for r in rows]
    return {"done": sum(x in ("0", "1") for x in v), "unsure": v.count("?"), "blank": v.count("")}


def render(rows: list[dict], i: int, msg: str = "") -> None:
    r, n, k = rows[i], len(rows), counts(rows)
    clear()
    bar = "─" * width()
    print(c(f"คู่ที่ {i + 1}/{n}", "1;36") + f"   (ตอบแล้ว {k['done']} · ไม่แน่ใจ {k['unsure']} · ยังไม่ตอบ {k['blank']})"
          + c(f"   pair_id {r['pair_id']}", "2"))
    print(bar)
    print(c("คำถาม:", "1"))
    print(wrap(r["question"]))
    print(bar)
    print(c("คำตอบ A", "1;33"))
    print(wrap(r["answer_A"]))
    print(bar)
    print(c("คำตอบ B", "1;35"))
    print(wrap(r["answer_B"]))
    print(bar)
    cur = r["material_change"].strip()
    print("คำตอบที่บันทึกไว้: " + c(SHOWN.get(cur, cur), "1;32" if cur else "2")
          + (c(f"   หมายเหตุ: {r['notes']}", "2") if r["notes"] else ""))
    print()
    print(c(QUESTION_TH, "1"))
    print("  [1] ต่างกันจริง (CHANGED)   [2] ไม่ต่าง / ต่างแค่ถ้อยคำ (UNCHANGED)   [3] ไม่แน่ใจ (UNSURE)")
    print(c("  < กลับ   s ข้าม   n หมายเหตุ   g ไปคู่ที่...   h ช่วยเหลือ   q ออก", "2"))
    if msg:
        print(c(msg, "33"))
    sys.stdout.flush()


def first_open(rows, start: int = 0):
    """Index of the first blank pair at or after start (wrapping), else the first unsure, else None."""
    n = len(rows)
    for want in ("", "?"):
        for d in range(n):
            j = (start + d) % n
            if rows[j]["material_change"].strip() == want:
                return j
    return None


def finish_screen(rows, path: Path) -> str:
    k = counts(rows)
    clear()
    print(c("สรุป", "1;36"))
    print(f"  ตอบแล้ว (1 หรือ 0): {k['done']}/{len(rows)}   ไม่แน่ใจ: {k['unsure']}   ยังไม่ตอบ: {k['blank']}")
    print(f"  บันทึกไว้ที่ {path}")
    print()
    if k["blank"] or k["unsure"]:
        print(c("  ยังมีคู่ที่ไม่ได้ตอบ 1/2 — สคริปต์ κ จะนับเฉพาะคู่ที่ตอบ 1 หรือ 0 "
                "(แผนที่ลงทะเบียนไว้ใช้ครบ 50 คู่)", "33"))
        print("  กด u = ไปคู่ที่ยังไม่ตอบ/ไม่แน่ใจ,  < = กลับคู่สุดท้าย,  q = ออก")
    else:
        print(c("  ครบทั้ง 50 คู่แล้ว ✔", "1;32"))
        print("  ขั้นต่อไป: พิมพ์บอก Claude ว่า \"labelled\" หรือรันเอง:  .venv/bin/python -m htl.cli kappa")
        print("  กด < = กลับไปแก้คู่สุดท้าย,  q = ออก")
    sys.stdout.flush()
    return ""


# ---------------------------------------------------------------- main loop
def main() -> None:
    ap = argparse.ArgumentParser(description="ให้คะแนนคู่คำตอบแบบปิดตา (judge_pairs.csv)")
    ap.add_argument("--file", type=Path, default=DEFAULT, help="CSV sheet to label (default: %(default)s)")
    args = ap.parse_args()
    path = args.file.resolve()
    if not path.exists():
        raise SystemExit(f"ไม่พบไฟล์ {path}")
    rows = load(path)
    keys = Keys()
    i = first_open(rows)
    msg = ""
    if i is None:
        i, msg = 0, "ทุกคู่ตอบครบแล้ว — ยังแก้ไขได้ (กด q เพื่อออก)"
    elif i > 0:
        msg = f"ต่อจากครั้งก่อน: เริ่มที่คู่ที่ {i + 1}"
    at_end = False
    while True:
        if at_end:
            finish_screen(rows, path)
        else:
            render(rows, i, msg)
        msg = ""
        k = keys.get()
        if k == "q":
            break
        if k == "h":
            clear()
            print(HELP_TH)
            keys.get()
            continue
        if at_end:
            if k == "<":
                at_end, i = False, len(rows) - 1
            elif k == "u":
                j = first_open(rows)
                if j is not None:
                    at_end, i = False, j
            continue
        if k in CODES:
            rows[i]["material_change"] = CODES[k]
            save(path, rows)
            if i == len(rows) - 1:
                at_end = True
            else:
                i += 1
            msg = "บันทึกแล้ว"
        elif k == "s":
            if i == len(rows) - 1:
                at_end = True
            else:
                i += 1
        elif k == "<":
            if i == 0:
                msg = "นี่คือคู่แรกแล้ว"
            else:
                i -= 1
        elif k == "n":
            note = keys.line(f"หมายเหตุสำหรับคู่ที่ {i + 1} (Enter = บันทึก, เว้นว่าง = ไม่เปลี่ยน, '-' = ลบ): ")
            if note.strip() == "-":
                rows[i]["notes"] = ""
            elif note.strip():
                rows[i]["notes"] = note.strip()
            save(path, rows)
            msg = "บันทึกหมายเหตุแล้ว"
        elif k == "g":
            s = keys.line(f"ไปที่คู่หมายเลข (1-{len(rows)}): ").strip()
            if s.isdigit() and 1 <= int(s) <= len(rows):
                i = int(s) - 1
            else:
                msg = "หมายเลขไม่ถูกต้อง"
        elif k == "u":
            j = first_open(rows, i)
            if j is None:
                msg = "ไม่มีคู่ที่ยังไม่ตอบหรือไม่แน่ใจแล้ว"
            else:
                i = j
        else:
            msg = "ปุ่มนี้ไม่มีความหมาย — กด h เพื่อดูวิธีใช้"
    k = counts(rows)
    clear()
    print(f"ออกแล้ว — ตอบแล้ว {k['done']}/{len(rows)}, ไม่แน่ใจ {k['unsure']}, ยังไม่ตอบ {k['blank']}. "
          f"บันทึกไว้ที่ {path}")
    if k["done"] == len(rows):
        print("ขั้นต่อไป: บอก Claude ว่า \"labelled\" หรือรัน  .venv/bin/python -m htl.cli kappa")
    else:
        print("เปิดต่อได้ด้วย  .venv/bin/python scripts/label_tui.py")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nออกแล้ว (คำตอบที่กดไปแล้วถูกบันทึกไว้)")
