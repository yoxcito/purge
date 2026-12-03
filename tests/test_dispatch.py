import asyncio
import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from purge import Bot, filter


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        self.rfile.read(int(self.headers['Content-Length']))
        body = json.dumps({'ok': True, 'result': [
            {'update_id': 1, 'callback_query': {'id': 'callback', 'from': {'id': 2}}}
        ]}).encode()
        self.send_response(200)
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


class DispatchTests(unittest.TestCase):
    def test_callback_query_dispatch(self):
        server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            bot = Bot('token', api_url=f'http://127.0.0.1:{server.server_port}')
            seen = []
            @bot.on_update(filter.callback_query())
            async def callback(update):
                seen.append(update.callback_query['id'])
                bot.stop()
            async def run():
                await asyncio.wait_for(bot.run_polling(timeout=1), 3)
            asyncio.run(run())
            self.assertEqual(seen, ['callback'])
        finally:
            server.shutdown()
            server.server_close()
            thread.join()
