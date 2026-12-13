from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'data'/'sample_images'
p.mkdir(parents=True,exist_ok=True)
W,H=1200,700
im=Image.new('RGB',(W,H),'#f4f6f8'); d=ImageDraw.Draw(im)
try:
    f_title=ImageFont.truetype('DejaVuSans-Bold.ttf',34); f_head=ImageFont.truetype('DejaVuSans-Bold.ttf',25); f=ImageFont.truetype('DejaVuSans.ttf',23); f_small=ImageFont.truetype('DejaVuSans.ttf',18)
except: f_title=f_head=f=f_small=None
d.rectangle((0,0,W,72),fill='#243b53'); d.text((35,18),'ConnectTel Secure Access  |  VPN Client',font=f_title,fill='white')
d.rectangle((45,115,1155,640),fill='white',outline='#cbd5e0',width=3)
d.ellipse((90,165,145,220),fill='#d64545'); d.text((108,169),'!',font=f_head,fill='white')
d.text((175,165),'Unable to establish VPN connection',font=f_head,fill='#243b53')
d.text((95,265),'The remote connection was not made because the VPN tunnel could not be established.',font=f,fill='#334e68')
d.text((95,320),'Error code: 809',font=f_head,fill='#9b2c2c')
d.text((95,390),'Suggested check: Verify internet connectivity and try reconnecting once.',font=f,fill='#334e68')
d.text((95,465),'If the issue continues, contact your IT support team.',font=f,fill='#334e68')
d.text((95,585),'Screenshot generated for an academic demonstration. No real employee data.',font=f_small,fill='#627d98')
im.save(p/'vpn_error_809.png')
# second screenshot for MFA failure case
d.rectangle((0,0,W,H),fill='#f4f6f8'); d=ImageDraw.Draw(im)
d.rectangle((0,0,W,72),fill='#243b53'); d.text((35,18),'ConnectTel Identity Portal',font=f_title,fill='white')
d.rectangle((45,115,1155,640),fill='white',outline='#cbd5e0',width=3)
d.text((95,175),'Sign-in could not be completed',font=f_head,fill='#243b53')
d.text((95,265),'Your multi-factor authentication request was rejected.',font=f,fill='#334e68')
d.text((95,325),'Error code: AUTH-FAIL',font=f_head,fill='#9b2c2c')
d.text((95,405),'Please retry once. If the problem continues, contact IT support.',font=f,fill='#334e68')
d.text((95,585),'Synthetic test evidence for classroom use.',font=f_small,fill='#627d98')
im.save(p/'mfa_auth_fail.png')
print('created', list(x.name for x in p.glob('*.png')))
