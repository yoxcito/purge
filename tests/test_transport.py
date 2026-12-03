import asyncio
import json
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from purge import Bot, NetworkError


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers['Content-Length'])
        self.rfile.read(length)
        time.sleep(0.25)
        body = json.dumps({'ok': True, 'result': []}).encode()
        self.send_response(200)
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


class TransportTests(unittest.TestCase):
    def test_poll_timeout_includes_network_timeout(self):
        server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            bot = Bot('secret', api_url=f'http://127.0.0.1:{server.server_port}', request_timeout=0.1)
            async def run():
                self.assertEqual(await bot.get_updates(timeout=1), [])
            asyncio.run(run())
        finally:
            server.shutdown()
            server.server_close()
            thread.join()

    def test_network_error_hides_token(self):
        bot = Bot('secret-token', api_url='http://127.0.0.1:1', request_timeout=0.1)
        async def run():
            with self.assertRaises(NetworkError) as error:
                await bot.get_me()
            self.assertNotIn('secret-token', str(error.exception))
        asyncio.run(run())

    def test_invalid_request_timeout(self):
        for timeout in (0, -1, float('inf'), float('nan')):
            with self.subTest(timeout=timeout), self.assertRaises(ValueError):
                Bot('secret', request_timeout=timeout)


if __name__ == '__main__':
    unittest.main()
