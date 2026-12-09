"""Check the running Compose stack without writing to its database."""

import http.client
import json
import os
import socket
import ssl
import time
from contextlib import closing

import django
from django.core.management import call_command
from django.db import connection


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def https_get(path):
    context = ssl.create_default_context(cafile='/test-ca.crt')
    # The local certificate omits an authority key identifier.
    context.verify_flags &= ~ssl.VERIFY_X509_STRICT
    with closing(http.client.HTTPConnection('localhost', 3443, timeout=3)) as client:
        with socket.create_connection(('frontend', 443), timeout=3) as raw_socket:
            client.sock = context.wrap_socket(raw_socket, server_hostname='localhost')
            client.request('GET', path)
            with client.getresponse() as response:
                return response.status, response.read()


def wait_for_api(path):
    deadline = time.monotonic() + 30
    while True:
        try:
            status, body = https_get(path)
        except (ConnectionError, TimeoutError):
            if time.monotonic() >= deadline:
                raise
        else:
            if status not in (502, 503, 504) or time.monotonic() >= deadline:
                return status, body
        time.sleep(1)


def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
    django.setup()

    with closing(http.client.HTTPConnection('frontend', 80, timeout=3)) as client:
        client.request('GET', '/?smoke=1')
        with client.getresponse() as response:
            require(response.status == 308, f'Expected HTTP redirect, got {response.status}')
            require(
                response.getheader('Location') == 'https://localhost:3443/?smoke=1',
                'HTTP redirect did not preserve the path and query',
            )
    print('PASS HTTP redirects to HTTPS')

    status, body = https_get('/')
    require(status == 200 and b'id="root"' in body, f'Expected React page, got HTTP {status}')
    print('PASS React page served over verified HTTPS')

    status, body = wait_for_api('/api/random-number/')
    require(status == 200, f'Random number API returned HTTP {status}')
    number = json.loads(body).get('number')
    require(type(number) is int and 1 <= number <= 100, f'Invalid random number: {number!r}')
    print('PASS random number API')

    status, body = https_get('/api/random-message/')
    require(status == 200, f'Random message API returned HTTP {status}')
    message = json.loads(body).get('message')
    require(isinstance(message, str) and message.strip(), f'Invalid random message: {message!r}')
    print('PASS random message API')

    require(connection.vendor == 'postgresql', 'Django is not configured to use PostgreSQL')
    call_command('migrate', check_unapplied=True, verbosity=0)
    print('PASS PostgreSQL connection and Django migrations')


if __name__ == '__main__':
    main()
