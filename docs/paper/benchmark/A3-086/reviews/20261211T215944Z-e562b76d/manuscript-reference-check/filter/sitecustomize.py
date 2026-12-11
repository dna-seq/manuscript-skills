import httpx
send=httpx.Client._send_single_request
def limited(self,request):
 if request.url.host not in ('api.crossref.org','doi.org'):
  raise httpx.ConnectError("Blind run: external route disabled",request=request)
 return send(self,request)
httpx.Client._send_single_request=limited
