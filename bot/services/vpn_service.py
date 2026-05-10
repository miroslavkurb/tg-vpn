import base64
from io import BytesIO
import qrcode


def build_vless_link(uuid: str, host: str, port: int, remark: str, transport: str = 'tcp') -> str:
    return f'vless://{uuid}@{host}:{port}?security=reality&type={transport}#{remark}'


def create_qr_png(data: str) -> bytes:
    img = qrcode.make(data)
    stream = BytesIO()
    img.save(stream, format='PNG')
    return stream.getvalue()


def as_text_file(data: str) -> bytes:
    return data.encode('utf-8')
