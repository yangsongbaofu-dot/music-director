import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "song_audit.py"
sys.path.insert(0, str(ROOT / "scripts"))

import song_audit  # noqa: E402


class TestSongAuditUnit(unittest.TestCase):
    def test_time_signatures(self):
        _, t44 = song_audit.audit_timing(120.0, [("Intro", 4), ("Chorus", 8)], "4/4", quiet=True)
        self.assertEqual(t44["sec_per_bar"], 2.0)
        self.assertEqual(t44["total_duration_sec"], 24.0)

        _, t34 = song_audit.audit_timing(90.0, [("Intro", 4), ("Chorus", 8)], "3/4", quiet=True)
        self.assertEqual(t34["sec_per_bar"], 2.0)

        _, t68 = song_audit.audit_timing(120.0, [("Intro", 4), ("Chorus", 8)], "6/8", quiet=True)
        self.assertEqual(t68["sec_per_bar"], 1.5)

    def test_invalid_bpm_and_meter(self):
        with self.assertRaises(ValueError):
            song_audit.audit_timing(0, [("Intro", 4)], quiet=True)
        with self.assertRaises(ValueError):
            song_audit.parse_time_signature("4/3")

    def test_chorus_hook_window_warning(self):
        findings, _ = song_audit.audit_timing(
            120.0,
            [("Intro", 4), ("Verse1", 8), ("Chorus1", 4), ("Verse2", 8), ("Chorus2", 4), ("Outro", 40)],
            quiet=True,
        )
        self.assertTrue(any("15-25s" in f.message for f in findings))

    def test_lyrics_symmetry_english_and_chinese(self):
        en_lyrics = (
            "[Verse 1]\n"
            "Cold coffee sits beside the door\n"
            "[Verse 2]\n"
            "I remember every single little promise you whispered across the avenue\n"
            "[Chorus]\n"
            "Hold the light until we breathe again\n"
        )
        findings = song_audit.audit_lyrics(en_lyrics)
        self.assertTrue(any("Symmetry drift" in f.message for f in findings))

        zh_lyrics = (
            "[Chorus]\n"
            "把眼泪擦干吧\n"
            "这是我们一起走过的\n"
        )
        zh_findings = song_audit.audit_lyrics(zh_lyrics)
        self.assertTrue(any("weak particle" in f.message for f in zh_findings))

    def test_style_prompt_engine_limits_and_acronyms(self):
        clean_prompt = "Warm Mandopop R&B, 100 BPM, cozy mood, Rhodes Mk1, BGVS harmony, subtle ASMR vinyl crackle"
        self.assertEqual(song_audit.audit_style_prompt(clean_prompt, engine="suno-v5"), [])

        long_v4 = "Warm Mandopop R&B, 100 BPM, " + ("rhodes electric piano, " * 10)
        findings = song_audit.audit_style_prompt(long_v4, engine="suno-v4")
        self.assertTrue(any(f.severity == "CRITICAL" and ">200" in f.message for f in findings))

        copyright_findings = song_audit.audit_style_prompt("Mandopop ballad, 82 BPM, 模仿周杰伦唱腔", engine="suno-v5")
        self.assertTrue(any(f.severity == "CRITICAL" and "copyright" in f.message.lower() for f in copyright_findings))


class TestSongAuditCLI(unittest.TestCase):
    def test_self_test_exits_zero(self):
        proc = subprocess.run([sys.executable, str(SCRIPT), "--self-test"], capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        self.assertIn("Self-test PASSED", proc.stdout)

    def test_no_args_errors(self):
        proc = subprocess.run([sys.executable, str(SCRIPT)], capture_output=True, text=True)
        self.assertNotEqual(proc.returncode, 0)

    def test_mismatched_bpm_without_sections_errors(self):
        proc = subprocess.run([sys.executable, str(SCRIPT), "--bpm", "100"], capture_output=True, text=True)
        self.assertNotEqual(proc.returncode, 0)

    def test_json_output_mode(self):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", encoding="utf-8", delete=False) as tmp:
            tmp.write("[Verse 1]\n便利店热可可冒着白气\n[Chorus]\n把旧的烦恼全融化\n")
            tmp_path = Path(tmp.name)
        try:
            proc = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPT),
                    "--bpm",
                    "100",
                    "--sections",
                    "Intro:4,Verse1:8,PreChorus1:4,Chorus1:8,Verse2:8,PreChorus2:4,Chorus2:8,Bridge:8,FinalChorus:12,Outro:4",
                    "--lyrics-file",
                    str(tmp_path),
                    "--style-prompt",
                    "Warm Mandopop R&B, 100 BPM, Rhodes Mk1, female Mandarin vocal",
                    "--json",
                ],
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
            data = json.loads(proc.stdout)
            self.assertTrue(data["passed"])
            self.assertEqual(data["version"], "2.1.0")
            self.assertEqual(data["timing"]["total_duration_sec"], 163.2)
        finally:
            tmp_path.unlink(missing_ok=True)


if __name__ == "__main__":
    unittest.main()
