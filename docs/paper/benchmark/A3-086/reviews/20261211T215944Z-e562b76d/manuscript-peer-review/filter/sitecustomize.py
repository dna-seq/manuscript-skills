import httpx
send=httpx.Client._send_single_request
def limited(self,request):
 if request.url.host not in ('api.crossref.org','doi.org'):
  raise httpx.ConnectError("Blind run: external route disabled",request=request)
 return send(self,request)
httpx.Client._send_single_request=limited
allowed=open('paper.md').read().split('## References')[-1].lower()
def cited(self,request):
 if request.url.path.split('/works/')[-1].lower() not in allowed: raise httpx.ConnectError("Only cited identifiers permitted",request=request)
 return limited(self,request)
httpx.Client._send_single_request=cited
