#!/usr/local/bin/python
import os
import requests
import sys

sys.path.append(os.environ['MBIN'])
import mail_sender as mails

url = f'https://{os.environ['MSMSERVER']}/api/metadata/schedule'
schedule_data_filename = f'{os.environ['LOGDIR']}/tantalus/scheduler.ts'


def check_metadata(current_metadata):
    with open(schedule_data_filename, 'r') as fin:
        previous_metadata = fin.readline()
    if previous_metadata == current_metadata:
        notify(current_metadata)


def update_metadata(current_metadata):
    with open(schedule_data_filename, 'w') as f:
        f.write(current_metadata)


def notify(msg):
    if isinstance(msg, Exception):
        print(f'error: {msg}')
        mails.send('[tantalus] Server metadata check error', f'An error occurred:\n{msg}')
    else:
        print(f'scheduler not running since: {msg}')
        mails.send('[tantalus] Scheduler down', f'Last metadata: {msg}')


try:
    print('checking...')
    resp = requests.get(url)
    resp.raise_for_status()
    metadata = resp.text
    check_metadata(metadata)
    update_metadata(metadata)
    print('done')
except Exception as ex:
    print('error: {}'.format(ex))
    notify(ex)
