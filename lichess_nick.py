import itertools
import json
import random
import string
import sys
import time
import urllib.error
import urllib.request

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

LETTERS = string.ascii_lowercase
CHARS = LETTERS + string.digits
BATCH_SIZE = 100


def lookup(names):
    request = urllib.request.Request(
        'https://lichess.org/api/users',
        data=','.join(names).encode('ascii'),
        headers={'Content-Type': 'text/plain', 'Accept': 'application/json',
                 'User-Agent': 'LichessNickFinder/1.0'},
        method='POST',
    )
    while True:
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                users = json.load(response)
            if not isinstance(users, list) or any(
                not isinstance(user, dict) or not isinstance(user.get('id'), str)
                for user in users
            ):
                raise ValueError('Неожиданный ответ API')
            return {user['id'].lower() for user in users}
        except urllib.error.HTTPError as error:
            if error.code != 429:
                raise
            print('Лимит запросов: жду 60 секунд...', flush=True)
            time.sleep(60)


def main():
    print('Поиск коротких ников Lichess. Остановка: Ctrl+C.', flush=True)
    print('Отсутствие профиля не гарантирует возможность регистрации.', flush=True)
    for length in (2, 3):
        names = [a + ''.join(b) for a in LETTERS
                 for b in itertools.product(CHARS, repeat=length - 1)]
        if length == 3:
            random.shuffle(names)
            names = names[:1000]
        print(f'Проверка ников из {length} символов: {len(names)} вариантов.', flush=True)
        for start in range(0, len(names), BATCH_SIZE):
            batch = names[start:start + BATCH_SIZE]
            found = lookup(batch)
            missing = [name for name in batch if name not in found]
            print(f'Проверено {start + len(batch)} из {len(names)}.', flush=True)
            if missing:
                print('Профиль не найден: ' + ', '.join(missing), flush=True)
                print('Проверьте регистрацию: https://lichess.org/signup', flush=True)
                return
            time.sleep(1)
    print('Подходящий вариант не найден. Попробуйте запустить ещё раз.')


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('\nПоиск остановлен.')
    except (urllib.error.URLError, TimeoutError, ValueError, json.JSONDecodeError) as error:
        print(f'Ошибка проверки: {error}')
