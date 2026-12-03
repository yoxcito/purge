import asyncio
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from purge import Bot, InputFile


class Handler(BaseHTTPRequestHandler):
    received = None
    def do_POST(self):
        body = self.rfile.read(int(self.headers['Content-Length']))
        type(self).received = (self.headers['Content-Type'], body)
        response = b'{"ok":true,"result":true}'
        self.send_response(200)
        self.send_header('Content-Length', str(len(response)))
        self.end_headers()
        self.wfile.write(response)

    def log_message(self, *args):
        pass


class UploadTests(unittest.TestCase):
    def test_top_level_and_nested_files_use_multipart(self):
        server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            bot = Bot('token', api_url=f'http://127.0.0.1:{server.server_port}')
            async def run():
                await bot.send_media_group(chat_id=1, media=[
                    {'type': 'photo', 'media': InputFile(b'photo-data', 'photo.jpg')},
                    {'type': 'photo', 'media': InputFile(b'other-data', 'other.jpg')},
                ])
                content_type, body = Handler.received
                self.assertTrue(content_type.startswith('multipart/form-data;'))
                for item in (b'attach://file0', b'attach://file1', b'photo-data', b'other-data', b'photo.jpg'):
                    self.assertIn(item, body)
                await bot.set_webhook(url='https://example.com', certificate=InputFile(b'cert', 'cert.pem'))
                self.assertIn(b'cert.pem', Handler.received[1])
            asyncio.run(run())
        finally:
            server.shutdown()
            server.server_close()
            thread.join()
