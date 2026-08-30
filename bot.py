import os,smtplib,feedparser
from email.mime.text import MIMEText
feed=feedparser.parse('https://www.marketingdive.com/feeds/news/')
entry=feed.entries[0]
body=f"{entry.title}\n\n{entry.link}"
msg=MIMEText(body)
msg['Subject']='Daily Marketing Article'
msg['From']=os.environ['SMTP_USER']
msg['To']='pratyush.tapmimpl2025@learner.manipal.edu'
with smtplib.SMTP(os.environ.get('SMTP_HOST','smtp.office365.com'),587) as s:
 s.starttls(); s.login(os.environ['SMTP_USER'],os.environ['SMTP_PASSWORD']); s.send_message(msg)
