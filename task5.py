class Notifier:
    def notify(self, user, message):
        raise NotImplementedError
    

class EmailNotifier(Notifier):
    def notify(self, user, message):
        print(f'Отправка email для {user.email}: {message}.')

class SMSNotifier(Notifier):
    def notify(self, user, message):
        print(f'Отправка SMS на номер {user.phone}: {message}.')

class NotificationService:
    def __init__(self, notifier):
        self.notifier = notifier

    def notify_user(self, user, message):
        self.notifier.notify(user, message)

class User:
    def __init__(self, email = '', phone = ''):
        self.email = email
        self.phone = phone
    

user1 = User(email = 'check.2026@gmail.com')
user2 = User(phone = '+7-996-321-21-11')
email_ni = EmailNotifier()
sms_ni = SMSNotifier()
service_1 = NotificationService(email_ni)
service_2 = NotificationService(sms_ni)
service_1.notify_user(user1, 'привет по email')  
service_2.notify_user(user2, 'привет по sms')
