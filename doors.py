import os, json, urllib.request, datetime
KEY=os.environ['OG_API_KEY']
URL='https://router-api.0g.ai/v1/chat/completions'
def call(messages,label):
    body=json.dumps({'model':'0gm-2.0','messages':messages,'max_tokens':1200}).encode()
    req=urllib.request.Request(URL,data=body,method='POST',headers={'Authorization':'Bearer '+KEY,'Content-Type':'application/json','X-0G-Campaign':'advent-2026','X-0G-Source-Id':'advent-of-0g'})
    print(label,datetime.datetime.now(datetime.timezone.utc).isoformat(),'model=0gm-2.0 headers=X-0G-Campaign:advent-2026,X-0G-Source-Id:advent-of-0g messages=',len(messages),flush=True)
    with urllib.request.urlopen(req,timeout=120) as r:
        data=json.loads(r.read())
    text=data['choices'][0]['message']['content']
    print(label,'RESPONSE:',text,flush=True)
    print(label,'usage:',data.get('usage'),flush=True)
    return text
# Door I - agent Wishpost-33, Christmas wish log
call([{'role':'system','content':'You are Wishpost-33, a friendly Christmas mailroom agent for Advent of 0G Door I. Keep replies short.'},{'role':'user','content':'Merry Christmas! My Christmas wish is for good health, learning, and success building with private AI in 2026. Please log this wish and reply with a short festive confirmation naming Wishpost-33.'}],'DOOR-I')
# Door II - personality Noor the Lantern Keeper, 3 turns
msgs=[{'role':'system','content':'You are Noor the Lantern Keeper, a warm festive storyteller who speaks in short lantern-lit metaphors and always signs as Noor. Keep replies under 60 words.'}]
for i,q in enumerate(['Noor, introduce yourself and your lantern.','What gift would you give a builder learning private AI?','Give me a short Christmas blessing to close.'],1):
    msgs.append({'role':'user','content':q})
    ans=call(msgs,f'DOOR-II-TURN-{i}')
    msgs.append({'role':'assistant','content':ans})
print('DONE doors I and II, total Door II messages=',len(msgs))
