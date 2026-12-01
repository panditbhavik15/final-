"""Run every worked NMLT answer and write nmlt/verification_nmlt.txt.

    python verify_nmlt.py

Pure stdlib + numpy + sympy. Nothing is hardcoded: every number printed
is produced by the routines in methods.py at run time.
"""
import pathlib
import sys

import part1
import part2
import part3

OUT = []


def say(line=""):
    OUT.append(line)


def hdr(title):
    say("")
    say("=" * 78)
    say(title)
    say("=" * 78)


def main():
    hdr("NMLT 2BTBS301 - EXECUTED ANSWER VERIFICATION")
    say("Every worked value in the answer key comes from this run.")
    part1.run(say, hdr)
    part2.run(say, hdr)
    part3.run(say, hdr)
    part3.errata(say, hdr)
    hdr("END")
    text = "\n".join(OUT) + "\n"
    path = pathlib.Path(__file__).with_name("verification_nmlt.txt")
    path.write_text(text, encoding="utf-8", newline="\n")
    errata = [ln for ln in OUT if "PRINTED KEY DIFFERS" in ln]
    bad = [ln for ln in OUT if "False" in ln]
    print("wrote %s (%d lines, %d bytes)" % (path, len(OUT), len(text.encode("utf-8"))))
    print("engine failures (lines reporting False): %d" % len(bad))
    for ln in bad:
        print("  " + ln.strip())
    print("printed-answer findings (PRINTED KEY DIFFERS): %d" % len(errata))
    for ln in errata:
        print("  " + ln.strip())
    return 0


if __name__ == "__main__":
    sys.exit(main())
