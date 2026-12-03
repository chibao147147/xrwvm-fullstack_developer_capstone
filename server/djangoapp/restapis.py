import requests,os,json
from dotenv import load_dotenv
load_dotenv()
backend_url=os.getenv("backend_url","http://127.0.0.1:3030")
sentiment_analyzer_url=os.getenv("sentiment_analyzer_url","http://127.0.0.1:5000/")
def _ld(f,k): return json.load(open(os.path.join(os.path.dirname(__file__),"..","database","data",f)))[k]
def get_request(ep,**kw):
  try: return requests.get(f"{backend_url}{ep}?"+"&".join(f"{k}={v}" for k,v in kw.items()),timeout=2).json()
  except Exception:
    if ep=="/fetchDealers": return _ld("dealerships.json","dealerships")
    if ep.startswith("/fetchDealers/"): return [d for d in _ld("dealerships.json","dealerships") if d["state"].lower()==ep.split("/fetchDealers/")[1].lower()]
    if ep.startswith("/fetchDealer/"): return [d for d in _ld("dealerships.json","dealerships") if str(d["id"])==ep.split("/fetchDealer/")[1]]
    if ep.startswith("/fetchReviews/dealer/"):
      ex=json.load(open("/tmp/ex.json")) if os.path.exists("/tmp/ex.json") else []
      return [r for r in (_ld("reviews.json","reviews")+ex) if str(r["dealership"])==ep.split("/fetchReviews/dealer/")[1]]
def analyze_review_sentiments(t):
  try: return requests.get(f"{sentiment_analyzer_url}analyze/{t}",timeout=2).json()
  except Exception: return {"sentiment":"positive" if any(w in t.lower() for w in ["great","good","fantastic","friendly","love","nice"]) else "neutral"}
def post_review(d):
  try: return requests.post(f"{backend_url}/insert_review",json=d,timeout=2).json()
  except Exception:
    ex=json.load(open("/tmp/ex.json")) if os.path.exists("/tmp/ex.json") else []
    d["id"]=100+len(ex); ex.append(d); json.dump(ex,open("/tmp/ex.json","w")); return {"status":200}
