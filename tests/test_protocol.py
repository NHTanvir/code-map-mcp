import unittest

from code_map_mcp import protocol


class ProtocolTest(unittest.TestCase):
    def setUp(self):
        @protocol.tool("Add one.", number="A number")
        def add_one(number: int):
            return number + 1

        self.addCleanup(protocol.TOOLS.pop, "add_one")

    def call(self, arguments):
        return protocol.handle({"id": 1, "method": "tools/call", "params": {
            "name": "add_one", "arguments": arguments}})["result"]

    def test_initialize(self):
        reply = protocol.handle({"id": 1, "method": "initialize"})
        self.assertEqual(reply["result"]["serverInfo"]["name"], "code-map-mcp")

    def test_call(self):
        self.assertEqual(self.call({"number": 2})["content"][0]["text"], "3")

    def test_bad_arguments(self):
        for arguments in ({}, {"number": "2"}, {"number": 2, "other": 1}):
            self.assertTrue(self.call(arguments)["isError"])

    def test_notification_has_no_reply(self):
        self.assertIsNone(protocol.handle({"method": "notifications/initialized"}))

    def test_unknown_method(self):
        reply = protocol.handle({"id": 1, "method": "nope"})
        self.assertEqual(reply["error"]["code"], -32601)


if __name__ == "__main__":
    unittest.main()
