#!/usr/bin/env python3
"""Local GitHub-style README preview; needs Markdown from requirements-preview.txt."""
import argparse
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import re
import markdown
ROOT=Path(__file__).resolve().parents[1]
STYLE='''*{box-sizing:border-box}html{color-scheme:dark}body{margin:0;background:#0d1117;color:#e6edf3;font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Arial,sans-serif}.preview-note{max-width:1012px;margin:18px auto;color:#9198a1;font-size:12px;padding:0 24px}.preview-note a{color:#79c0ff}.markdown-body{max-width:1012px;margin:0 auto 35px;padding:32px;border:1px solid #30363d;border-radius:6px;overflow-wrap:break-word}h2{font-size:24px;line-height:1.3;margin:32px 0 16px;padding-bottom:10px;border-bottom:1px solid #30363d}h3{font-size:20px;margin:28px 0 16px}p{margin:0 0 16px}a{color:#79c0ff;text-decoration:none}a:hover{text-decoration:underline}img{max-width:100%;height:auto;vertical-align:middle}picture{max-width:100%}li{margin:6px 0}code{background:#6e768133;border-radius:6px;padding:3px 6px;font-size:85%;font-family:ui-monospace,Consolas,monospace}table{border-collapse:collapse;display:block;overflow:auto;max-width:100%;margin:16px 0}td,th{border:1px solid #30363d;padding:8px 13px;text-align:left}tr:nth-child(even){background:#161b22}blockquote{margin:0 0 16px;padding:0 1em;color:#b1bac4;border-left:4px solid #3d444d}summary{cursor:pointer;margin-bottom:16px}details{margin-bottom:16px}sub{font-size:12px}a:focus-visible,summary:focus-visible{outline:2px solid #a995e9;outline-offset:4px}::selection{background:#4f3e75;color:#fff}@media(max-width:600px){body{font-size:15px}.markdown-body{padding:16px;margin:0 8px 16px}.preview-note{padding:0 16px;font-size:10px;margin:12px auto}h2{font-size:23px}h3{font-size:19px}}'''
LIGHT='''html{color-scheme:light}body{background:#fff;color:#1f2328}.markdown-body{border-color:#d1d9e0}h2,td,th{border-color:#d1d9e0}a,.preview-note a{color:#0969da}tr:nth-child(even){background:#f6f8fa}blockquote{color:#59636e;border-color:#d1d9e0}'''
class Preview(SimpleHTTPRequestHandler):
 def __init__(self,*args,**kwargs):super().__init__(*args,directory=str(ROOT),**kwargs)
 def do_GET(self):
  if self.path.split('?')[0] in ['/','/light']:
   body=markdown.markdown((ROOT/'README.md').read_text(),extensions=['fenced_code','tables','sane_lists'])
   # Python Markdown leaves h2/h3 IDs to GitHub; mirror its simple heading anchors for this README.
   body=re.sub(r'<h([23])>(.*?)</h\1>',lambda m:f'<h{m[1]} id="'+re.sub(r'[^\w\- ]','',re.sub('<[^>]+>','',m[2])).lower().replace(' ','-')+'">'+m[2]+f'</h{m[1]}>',body)
   light=self.path.startswith('/light');style=STYLE+(LIGHT if light else '')
   page=f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Pranjhi Singh · README preview</title><style>{style}</style><div class="preview-note">Local GitHub-style preview · <a href="/">Dark</a> / <a href="/light">Light</a> · GitHub controls the final Markdown styling.</div><article class="markdown-body">{body}</article></html>'
   data=page.encode();self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
  elif self.path.startswith(('/assets/','/projects/')):super().do_GET()
  else:self.send_error(404)
 def log_message(self,*args):pass
if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--port',type=int,default=8766);args=parser.parse_args()
 print(f'README preview http://127.0.0.1:{args.port}',flush=True)
 ThreadingHTTPServer(('127.0.0.1',args.port),Preview).serve_forever()
