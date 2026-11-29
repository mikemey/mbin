#!/usr/local/bin/python
import os
import requests
import sys

sys.path.append(os.environ['MBIN'])
import mail_sender as mails

url = f'https://{os.environ['MSMSERVER']}/workout-records/api/version'
version_fname = f'{os.environ['LOGDIR']}/workout-records/is_online.ts'


def check_server_time(current_version):
    with open(version_fname, 'r') as fin:
        previous_version = fin.readline()
    if previous_version != current_version:
        notify(current_version)
        update_server_time(current_version)


def update_server_time(current_version):
    with open(version_fname, 'w') as f:
        f.write(current_version)


def notify(msg):
    if isinstance(msg, Exception):
        print(f'error: {msg}')
        mails.send('[workout-records] Server check error', f'An error occurred:\n{msg}')
    else:
        print(f'restarted: {msg}')
        mails.send('[workout-records] Server restarted', f'Start time: {msg}')


try:
    print('checking...')
    resp = requests.get(url)
    resp.raise_for_status()
    serverTime = resp.text
    check_server_time(serverTime)
    print('done')
except Exception as ex:
    print('error: {}'.format(ex))
    notify(ex)
