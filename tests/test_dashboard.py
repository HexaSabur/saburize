"""Exercise dashboard data without generating or publishing a site."""
import json
import unittest
from unittest.mock import patch

import app


class DashboardTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        history = [{"job_id": "first"}, {"job_id": "last"}]
        files = {"first": {"index.html": "Merhaba"}}
        for name, value in (("is_gecmisi", history), ("job_dosyalari", files)):
            context = patch.object(app, name, value)
            context.start()
            self.addCleanup(context.stop)

    async def test_newest_first_without_mutating_history(self):
        result = await app.is_gecmisini_getir()
        self.assertEqual([x["job_id"] for x in result["gecmis"]], ["last", "first"])
        self.assertEqual(app.is_gecmisi[0]["job_id"], "first")

    async def test_job_file_list(self):
        result = await app.is_detayi("first")
        self.assertEqual(result["dosya_isimleri"], ["index.html"])
        self.assertEqual((await app.is_detayi("last"))["dosya_isimleri"], [])

    async def test_unknown_job(self):
        self.assertEqual((await app.is_detayi("missing")).status_code, 404)

    async def test_file_contents(self):
        result = await app.dosya_icerik("first", "index.html")
        self.assertEqual(result, {"icerik": "Merhaba", "dosya_adi": "index.html"})

    async def test_files_are_scoped_to_job(self):
        response = await app.dosya_icerik("last", "index.html")
        self.assertEqual(response.status_code, 404)

    def test_unicode_event_framing(self):
        data = {"mesaj": "İşlem tamamlandı\nçığ"}
        event = app.sse_mesaj(data)
        self.assertTrue(event.startswith("data: "))
        self.assertTrue(event.endswith("\n\n"))
        self.assertEqual(event.count("\n"), 2)
        self.assertEqual(json.loads(event[6:]), data)
