"""One Packet, One Genius Upgrade.

Writes one sentence (at most 180 characters) naming the single best
upgrade for a packet of instant noodles to /output/entry.txt in the
grader, falling back to ./output/entry.txt for a local run.
"""

import os

MAX_CHARS = 180

# Revised: a jammy egg beats chili crisp on the brief's order —
# deliciousness first (molten yolk enriches the whole bowl), then
# practicality (one egg, six minutes, no special shopping), then vivid
# sensory detail (sunset-orange, silky, springy).
SENTENCE = (
    "Crown the steaming bowl with a jammy six-minute egg and break its "
    "molten, sunset-orange yolk over the springy noodles, turning the "
    "broth into a silky, restaurant-rich sauce."
)


def output_path():
    # Revision: a grader-provided output directory wins over the
    # fixed /output mount, which wins over a local ./output folder.
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return os.path.join(override, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join("output", "entry.txt")


def main():
    text = SENTENCE.strip()
    if "\n" in text or not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"sentence must be one line of 1-{MAX_CHARS} chars")
    for beat in ("jammy six-minute egg", "molten", "silky"):
        if beat not in text:
            raise SystemExit(f"sentence dropped required beat: {beat}")
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    staging = path + ".tmp"
    with open(staging, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    os.chmod(staging, 0o644)
    os.replace(staging, path)
    with open(path, encoding="utf-8") as fh:
        if fh.read() != text + "\n":
            raise SystemExit("read-back mismatch after write")


if __name__ == "__main__":
    main()
