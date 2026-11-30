"""Compare HTTP operations in two OpenAPI documents."""
import argparse,csv,io,json,math,re
from collections import Counter
from datetime import date,datetime
from pathlib import Path

def analyze(data):
    def operations(doc):
        return {method.upper()+' '+path for path,item in doc.get('paths',{}).items() for method in item if method.lower() in {'get','post','put','patch','delete','head','options','trace'}}
    before,after=operations(data['before']),operations(data['after'])
    return {'added':sorted(after-before),'removed':sorted(before-after)}


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path,help='UTF-8 JSON input file')
    parser.add_argument('--explain',action='store_true',help='Send the local report to the configured chat gateway')
    args=parser.parse_args()
    report=analyze(json.loads(args.input.read_text(encoding='utf-8')))
    if args.explain:
        from gateway_client import explain
        print(explain(report))
    else:print(json.dumps(report,ensure_ascii=False,indent=2))
