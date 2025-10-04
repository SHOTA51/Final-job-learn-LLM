import json, urllib.request, urllib.error
# assume tester1 exists from previous test
try:
    req = urllib.request.Request('http://127.0.0.1:8001/token', data='username=tester1&password=secret123'.encode(), headers={'Content-Type':'application/x-www-form-urlencoded'})
    with urllib.request.urlopen(req) as r:
        tok = json.loads(r.read().decode())['access_token']
        print('TOKEN', tok)
        # create chat
        data = json.dumps({'title':'My first chat'}).encode()
        req2 = urllib.request.Request('http://127.0.0.1:8001/chat/new', data=data, headers={'Content-Type':'application/json','Authorization':f'Bearer {tok}'})
        with urllib.request.urlopen(req2) as r2:
            print('CREATE CHAT', r2.read().decode())
        # list chats
        req3 = urllib.request.Request('http://127.0.0.1:8001/chats', headers={'Authorization':f'Bearer {tok}'})
        with urllib.request.urlopen(req3) as r3:
            print('LIST CHATS', r3.read().decode())
except urllib.error.HTTPError as e:
    print('ERROR', e.code, e.read().decode())
except Exception as e:
    print('EX', e)
