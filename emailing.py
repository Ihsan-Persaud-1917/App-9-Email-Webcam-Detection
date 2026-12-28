import smtplib
import filetype
from email.message import EmailMessage


PASSWORD = ''
SENDER = ''
RECEIVER = ''

def send_email(image_path):
    print('send_email function started')
    # email_message = EmailMessage()
    # image_type = filetype.guess(image_path)
    
    # email_message['Subject'] = 'New customer showed up!'
    # email_message.set_content('Hey, we just saw a new customer!')
    
    # with open(image_path, 'rb') as file:
    #     content = file.read()
    # email_message.add_attachment(content, maintype='image', subtype=image_type.extension)
    
    # gmail = smtplib.SMTP('smtp.gmail.com', 587)
    # gmail.ehlo()
    # gmail.starttls()
    # gmail.login(SENDER, PASSWORD)
    # gmail.sendmail(SENDER, RECEIVER, email_message.as_string())
    # gmail.quit()
    
    print(f"Email was sent using {image_path}.")
    print('send_email function ended')
    
    
if __name__ == '__main__':
    send_email(image_path='images/10.png')