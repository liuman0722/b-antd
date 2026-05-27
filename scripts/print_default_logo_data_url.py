from pathlib import Path
import base64

logo_path = Path(__file__).resolve().parents[1] / 'assets' / 'default-logo.png'
logo_bytes = logo_path.read_bytes()
print('data:image/png;base64,' + base64.b64encode(logo_bytes).decode('ascii'))
