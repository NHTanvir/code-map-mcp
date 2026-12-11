import io
import json
import unittest

from code_map_mcp.server import serve


class ServerTest(unittest.TestCase):
    def run_lines(self, text):
        out = io.StringIO()
        serve(io.StringIO(text), out)
        return [json.loads(line) for line in out.getvalue().splitlines()]

    def test_ping(self):
        replies = self.run_lines('{"jsonrpc":"2.0","id":7,"method":"ping"}\n\n')
        self.assertEqual(replies, [{"jsonrpc": "2.0", "id": 7, "result": {}}])

    def test_bad_input(self):
        codes = [r["error"]["code"] for r in self.run_lines("oops\n[]\n")]
        self.assertEqual(codes, [-32700, -32600])


if __name__ == "__main__":
    unittest.main()
