"""Check the offline dashboard builder with fictional data."""

import base64
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "skills" / "web-kpi-system" / "scripts"
sys.path.insert(0, str(SCRIPTS))
import build_dashboard as builder

ITEM = dict(id="A1", version="1", name="Arrivals", category="Demand", unit="visits",
            rule="Count each visit once.", source="Register", action="Check staffing.",
            period="Monday", value="0", check="Match", approval="Pending")
DATA = dict(title="Visits", scope="Front desk", audience="Manager", period="Monday",
            asOf="Tuesday", fictional=True, layout="rows", items=[ITEM])


class DashboardTests(unittest.TestCase):
    def test_script_policy(self):
        html = builder.TEMPLATE.read_text(encoding="utf-8")
        scripts = re.findall(r"<script>(.*?)</script>", html, re.S)
        self.assertEqual(len(scripts), 1)
        digest = base64.b64encode(hashlib.sha256(scripts[0].encode("utf-8")).digest()).decode()
        self.assertIn("script-src 'sha256-" + digest + "';", html)
        self.assertIn("default-src 'none'", html)

    def test_only_json_changes(self):
        template = builder.TEMPLATE.read_bytes()
        before, _, tail = template.partition(builder.START)
        sample, _, after = tail.partition(builder.END)
        builder.validate(json.loads(sample))
        data = dict(DATA, title="</script><script>alert('&')</script>\u2028\u2029")
        page = builder.render(data, template)
        payload = page.split(builder.START)[1].split(builder.END)[0]
        self.assertEqual(page, before + builder.START + payload + builder.END + after)
        self.assertEqual(json.loads(payload), data)
        self.assertNotIn(sample, page)
        for unsafe in ("<", ">", "&", "\u2028", "\u2029"):
            self.assertNotIn(unsafe.encode(), payload)

    def test_invalid_template(self):
        block = builder.START + b"{}" + builder.END
        for template in (b"", block * 2, builder.START + b"{}<script>code()</script>"):
            with self.assertRaises(ValueError):
                builder.render(DATA, template)

    def test_invalid_fields(self):
        for patch in (dict(title=" "), dict(scope="a" * 501), dict(layout=[]), dict(fictional=1),
                      dict(extra="x"), dict(items=[]), dict(items=[ITEM] * 101), dict(items=[ITEM] * 2)):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                builder.validate(dict(DATA, **patch))
        for patch in (dict(value=0), dict(value="1e2"), dict(value="7\n"), dict(value="0" * 25),
                      dict(value="Unknown"), dict(value="Late data"), dict(entered=None),
                      dict(value="No eligible records", entered="0"), dict(hidden=True),
                      dict(hidden=0), dict(note="a" * 301), dict(label="a" * 101),
                      dict(approval="Yes"), dict(check=None), dict(extra="x"), dict(id="\ud800")):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                builder.validate(dict(DATA, items=[dict(ITEM, **patch)]))
        with self.assertRaises(ValueError):
            builder.validate(dict(DATA, items=[{}]))

    def test_distinct_states_and_versions(self):
        items = [ITEM, dict(ITEM, version="2", hidden=True, value="Unknown", check="Unverified"),
                 dict(ITEM, version="3", value="No eligible records", entered=""),
                 dict(ITEM, version="4", value="Late data", entered="-2.5", check="Difference")]
        builder.validate(dict(DATA, items=items))

    def test_cli_rejects_duplicates_and_preserves_files(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "in.json"
            page = Path(directory) / "out.html"
            command = [sys.executable, str(SCRIPTS / "build_dashboard.py"), str(source), str(page)]
            valid = json.dumps(DATA)
            for key in ("title", "id"):
                source.write_text(valid.replace(f'"{key}":', f'"{key}":"private","{key}":'))
                result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
                self.assertNotEqual(result.returncode, 0)
                self.assertNotIn(b"private", result.stdout)
                self.assertFalse(page.exists())
            source.write_text(valid)
            subprocess.run(command, check=True)
            original = page.read_bytes()
            source.write_text(json.dumps(dict(DATA, title="Changed")))
            result = subprocess.run(command, stderr=subprocess.PIPE)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(page.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()
