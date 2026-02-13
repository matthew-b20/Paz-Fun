# qr import (check terminal to confirm proper install): python3 -m pip install qrcode pillow
import qrcode

# Love Song - Lana
website_link = 'https://www.youtube.com/watch?v=3-NTv0CdFCk'

# Form the phyical qr
qr = qrcode.QRCode(version = 1, box_size = 5, border = 5)
qr.add_data(website_link)
qr.make()

# Save in an img
img = qr.make_image(fill_color = 'black', back_color = 'white')
img.save('valentine_youtube_qr.png')


