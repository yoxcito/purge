import asyncio
import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from purge import Bot


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        self.rfile.read(int(self.headers['Content-Length']))
        message = {'message_id': 3, 'date': 4, 'chat': {'id': 5, 'type': 'private'}, 'text': 'hello'}
        results = {'sendMessage': message, 'sendPhoto': message,
                   'getMe': {'id': 1, 'is_bot': True, 'first_name': 'Bot'},
                   'getUpdates': [{'update_id': 2, 'message': message}]}
        body = json.dumps({'ok': True, 'result': results[self.path.rsplit('/', 1)[-1]]}).encode()
        self.send_response(200)
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


class ResponseShapeTests(unittest.TestCase):
    def test_native_and_generated_api_methods_return_dictionaries(self):
        server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            bot = Bot('token', api_url=f'http://127.0.0.1:{server.server_port}')
            async def run():
                text = await bot.send_message(5, 'hello')
                photo = await bot.send_photo('file-id', chat_id=5)
                self.assertIsInstance(text, dict)
                self.assertIsInstance(photo, dict)
                self.assertEqual(text, photo)
                self.assertEqual((await bot.get_me())['id'], 1)
                self.assertEqual((await bot.get_updates(timeout=0))[0]['message']['message_id'], 3)
            asyncio.run(run())
        finally:
            server.shutdown()
            server.server_close()
            thread.join()
