# qr import (check terminal to confirm proper install): python3 -m pip install qrcode pillow
import qrcode

# Ricks back at it again
website_link = 'https://www.youtube.com/watch?v=dQw4w9WgXcQ'

# Form the phyical qr
qr = qrcode.QRCode(version = 1, box_size = 5, border = 5)
qr.add_data(website_link)
qr.make()

# Save in an img
img = qr.make_image(fill_color = 'black', back_color = 'white')
img.save('youtube_qr.png')


