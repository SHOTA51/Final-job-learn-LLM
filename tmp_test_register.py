import json
from urllib import request, error

data = json.dumps({'username':'tester1','password':'secret123'}).encode('utf-8')
req = request.Request('http://127.0.0.1:8000/register', data=data, headers={'Content-Type':'application/json'})
try:
	with request.urlopen(req) as resp:
		body = resp.read().decode('utf-8')
		print('STATUS', resp.status)
		print('TEXT', body)
except error.HTTPError as e:
	body = e.read().decode('utf-8')
	print('STATUS', e.code)
	print('TEXT', body)
