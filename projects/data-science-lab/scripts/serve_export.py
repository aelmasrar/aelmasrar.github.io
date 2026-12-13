"""Serveur de prévisualisation uniquement, jamais requis sur GitHub Pages."""
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from pathlib import Path
import os
ROOT=Path(__file__).resolve().parents[1]
PREFIX=os.environ.get('NEXT_PUBLIC_BASE_PATH','/data-science-lab').rstrip('/')
class Handler(SimpleHTTPRequestHandler):
 def translate_path(self,path):
  from urllib.parse import urlsplit,unquote
  target=unquote(urlsplit(path).path)
  if PREFIX and target.startswith(PREFIX+'/'):target=target[len(PREFIX):]
  return str(ROOT/'out'/target.lstrip('/'))
 def log_message(self,*args):pass
 def copyfile(self,source,outputfile):
  try:super().copyfile(source,outputfile)
  except (BrokenPipeError,ConnectionResetError):pass
if __name__=='__main__':
 server=ThreadingHTTPServer(('127.0.0.1',4173),Handler)
 print(f'Preview http://127.0.0.1:4173{PREFIX}/',flush=True)
 server.serve_forever()
