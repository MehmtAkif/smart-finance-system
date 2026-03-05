from datetime import datetime


class Notification:
    def __init__(self, message, created_at=None):
        self.message = message
        self.created_at = created_at or datetime.now()

    def is_valid(self):
        return self.message != ""

    def send(self):
        if not self.is_valid():
            print("Boş mesaj gönderilemez")
            print("Bildirim gitmedi")
            return False
        return True

    def __str__(self):
        return f"'{self.message}' adlı mesaj {self.created_at} tarihinde oluşturuldu."


class EmailNotification(Notification):
    def send(self):
        if super().send():
            print(f"'{self.message}' email olarak gönderildi.")


class SmsNotification(Notification):
    def send(self):
        if super().send():
            print(f"'{self.message}' SMS olarak gönderildi.")


class PushNotification(Notification):
    def send(self):
        if super().send():
            print(f"'{self.message}' push bildirimi olarak gönderildi.")