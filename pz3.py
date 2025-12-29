class CipherField:
    """Дескриптор для полей шифрования"""

    def __init__(self, cipher_type='caesar', shift=3, direction='encrypt'):
        """
        cipher_type: 'caesar' или 'atbash'
        shift: сдвиг для шифра Цезаря
        direction: 'encrypt' или 'decrypt'
        """
        self.cipher_type = cipher_type
        self.shift = shift
        self.direction = direction
        self.public_name = None
        self.private_name = None

    def __set_name__(self, owner, name):
        self.public_name = name
        self.private_name = f'_{name}'

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return getattr(obj, self.private_name, '')

    def __set__(self, obj, value):
        if not isinstance(value, str):
            raise ValueError("Значение должно быть строкой")

        if self.cipher_type == 'caesar':
            processed = self._caesar_cipher(value, self.shift, self.direction)
        elif self.cipher_type == 'atbash':
            processed = self._atbash_cipher(value, self.direction)
        else:
            raise ValueError("Неподдерживаемый тип шифра")

        setattr(obj, self.private_name, processed)

    def _caesar_cipher(self, text, shift, direction):
        """Шифр Цезаря"""
        result = []

        for char in text:
            if char.isalpha():
                # Определяем базовый код для сдвига
                base = ord('А') if char.isupper() and 'А' <= char <= 'Я' else ord('A')
                top = ord('Я') if char.isupper() and 'А' <= char <= 'Я' else ord('Z')

                if 'а' <= char <= 'я':
                    base = ord('а')
                    top = ord('я')
                elif 'a' <= char <= 'z':
                    base = ord('a')
                    top = ord('z')

                if direction == 'encrypt':
                    shifted = ord(char) + shift
                    if shifted > top:
                        shifted = base + (shifted - top - 1)
                else:  # decrypt
                    shifted = ord(char) - shift
                    if shifted < base:
                        shifted = top - (base - shifted - 1)

                result.append(chr(shifted))
            else:
                result.append(char)

        return ''.join(result)

    def _atbash_cipher(self, text, direction):
        """Шифр Атбаш (шифрование и дешифрование одинаковы)"""
        result = []

        for char in text:
            if 'А' <= char <= 'Я':
                # Русские заглавные буквы
                result.append(chr(ord('Я') - (ord(char) - ord('А'))))
            elif 'а' <= char <= 'я':
                # Русские строчные буквы
                result.append(chr(ord('я') - (ord(char) - ord('а'))))
            elif 'A' <= char <= 'Z':
                # Английские заглавные буквы
                result.append(chr(ord('Z') - (ord(char) - ord('A'))))
            elif 'a' <= char <= 'z':
                # Английские строчные буквы
                result.append(chr(ord('z') - (ord(char) - ord('a'))))
            else:
                result.append(char)

        return ''.join(result)


class SecretMessage:
    """Класс для работы с зашифрованными сообщениями"""

    # Шифрование Цезаря со сдвигом 3
    caesar_encrypted = CipherField('caesar', shift=3, direction='encrypt')

    # Дешифрование Цезаря со сдвигом 3
    caesar_decrypted = CipherField('caesar', shift=3, direction='decrypt')

    # Шифрование Атбаш
    atbash_encrypted = CipherField('atbash', direction='encrypt')

    # Дешифрование Атбаш
    atbash_decrypted = CipherField('atbash', direction='decrypt')

    def __init__(self, caesar_message='', atbash_message=''):
        if caesar_message:
            self.caesar_encrypted = caesar_message
        if atbash_message:
            self.atbash_encrypted = atbash_message

    def __str__(self):
        result = []
        if hasattr(self, '_caesar_encrypted'):
            result.append(f"Шифр Цезаря (зашифровано): {self._caesar_encrypted}")
        if hasattr(self, '_caesar_decrypted'):
            result.append(f"Шифр Цезаря (расшифровано): {self._caesar_decrypted}")
        if hasattr(self, '_atbash_encrypted'):
            result.append(f"Шифр Атбаш (зашифровано): {self._atbash_encrypted}")
        if hasattr(self, '_atbash_decrypted'):
            result.append(f"Шифр Атбаш (расшифровано): {self._atbash_decrypted}")
        return '\n'.join(result)


# Пример использования
def main():
    print("=" * 50)
    print("Пример 1: Шифр Цезаря")
    print("=" * 50)

    message1 = SecretMessage()
    message1.caesar_encrypted = "Привет, мир! Hello, World!"
    print(f"Исходное сообщение: Привет, мир! Hello, World!")
    print(f"Зашифрованное (Цезарь): {message1.caesar_encrypted}")

    # Для дешифровки используем зашифрованный текст
    message1.caesar_decrypted = message1.caesar_encrypted
    print(f"Расшифрованное (Цезарь): {message1.caesar_decrypted}")

    print("\n" + "=" * 50)
    print("Пример 2: Шифр Атбаш")
    print("=" * 50)

    message2 = SecretMessage()
    message2.atbash_encrypted = "Привет, мир! Hello, World!"
    print(f"Исходное сообщение: Привет, мир! Hello, World!")
    print(f"Зашифрованное (Атбаш): {message2.atbash_encrypted}")

    # Для дешифровки используем зашифрованный текст
    message2.atbash_decrypted = message2.atbash_encrypted
    print(f"Расшифрованное (Атбаш): {message2.atbash_decrypted}")

    print("\n" + "=" * 50)
    print("Пример 3: Одновременное использование")
    print("=" * 50)

    message3 = SecretMessage()
    original = "Секретная информация Secret information"

    # Шифруем Цезарем
    message3.caesar_encrypted = original
    caesar_enc = message3.caesar_encrypted

    # Шифруем Атбашем
    message3.atbash_encrypted = original
    atbash_enc = message3.atbash_encrypted

    print(f"Оригинал: {original}")
    print(f"Цезарь (зашифровано): {caesar_enc}")
    print(f"Атбаш (зашифровано): {atbash_enc}")

    # Дешифруем обратно
    message3.caesar_decrypted = caesar_enc
    message3.atbash_decrypted = atbash_enc

    print(f"Цезарь (расшифровано): {message3.caesar_decrypted}")
    print(f"Атбаш (расшифровано): {message3.atbash_decrypted}")

    print("\n" + "=" * 50)
    print("Проверка корректности:")
    print("=" * 50)

    # Проверяем, что дешифровка работает правильно
    if message3.caesar_decrypted == original:
        print("✓ Шифр Цезаря работает корректно")
    else:
        print("✗ Ошибка в шифре Цезаря")

    if message3.atbash_decrypted == original:
        print("✓ Шифр Атбаш работает корректно")
    else:
        print("✗ Ошибка в шифре Атбаш")


if __name__ == "__main__":
    main()