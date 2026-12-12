import os,sys
if os.path.basename(sys.argv[0]) in ('scan.py','check_availability.py','check_findings.py'):
    import httpx, re, urllib.parse
    refs = open('paper.md').read().split('## References')[-1]
    allowed = {d.lower() for d in re.findall(r'doi.org/(\S+)',refs)}
    send = httpx.HTTPTransport.handle_request
    def guard(self, request):
        u=request.url
        key=urllib.parse.unquote(u.path).lower()
        match = any(key in ["/"+d, "/works/"+d, "/dois/"+d, "/application/vnd.citationstyles.csl+json/"+d] for d in allowed)
        search = u.host=="api.crossref.org" and key=="/works" and u.params.get("query.bibliographic","")[:40] in refs and len(u.params.get("query.bibliographic",""))>20
        if not (search or (match and u.host in ('api.crossref.org','doi.org','api.datacite.org','api.crossref.org','data.crosscite.org'))):
            print("Blind scope excluded host",u.host,file=sys.stderr)
            raise httpx.ConnectError("Outside permitted citation resolution",request=request)
        response=send(self,request)
        print(u.host,key,response.status_code,file=sys.stderr)
        return response
    httpx.HTTPTransport.handle_request=guard
    print("Cited DOI and Crossref search filter active",file=sys.stderr)
