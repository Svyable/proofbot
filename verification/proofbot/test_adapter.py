from adapter import certificate
import json, subprocess
ledger = dict(schema_version='1.0', claims=[
    dict(id='root',status='DERIVED',depends_on=['lemma']),
    dict(id='lemma',status='COND-OAI381',tags=['COND-OAI381']),
    dict(id='unused',status='UNVERIFIED',depends_on=['unused'])])
c = certificate(ledger,['root'])
assert len(c['rows']) == 2 and c['rows'][0]['status']=='COND-OAI381'
def run(data):
    return subprocess.run(['lean','--run','Main.lean'],input=json.dumps(data)+'\n',text=True).returncode
assert run(c)==0
assert run(dict(roots=['missing'], rows=c['rows']))==1
assert run(dict(roots=['root'],rows=c['rows']*2))==2
c['rows'][1]['rank']=0
assert run(c)==1
try:
    certificate(ledger,['unused'])
except ValueError:
    pass
else:
    raise AssertionError('reachable cycle')
good = certificate(ledger,['root'])
padded = dict(roots=['root'], rows=good['rows']+[dict(key='junk',rank=0,deps=[])])
assert run(padded)==1
assert run(dict(roots=[], rows=[]))==0
assert run(dict(roots=['root','junk'], rows=padded['rows']))==0

from adapter import incremental
update = incremental(ledger,['root'],['lemma'])
assert update['dirty']==['lemma','root'] and run(update)==0
for wrong in [['root'], ['lemma'], ['lemma','root','unused']]:
    assert run(dict(update,dirty=wrong))==1
assert run(incremental(ledger,['root'],['unused']))==0
assert run(dict(update,edits=['root']))==1

from adapter import optimize
rules=[dict(id='shared',key='L',rank=0,cost=5,deps=[])]
for k in ['A','B']:
    rules.extend([dict(id=k+'direct',key=k,rank=1,cost=4,deps=[]),
                  dict(id=k+'via',key=k,rank=1,cost=1,deps=['L'])])
assert optimize(['A','B'],rules)==[7,['shared','Avia','Bvia']]
assert optimize(['A'],rules)==[4,['Adirect']]
assert optimize(['A'],[rules[2]]) is None
assert optimize([],[])==[0,[]]

from adapter import branch_bound
assert branch_bound(['A','B'],rules)==[7,['shared','Avia','Bvia']]
assert branch_bound(['A'],[rules[2]]) is None
assert branch_bound(['B'],rules+[dict(id=str(i),key='unused',rank=0,deps=[],cost=10)
                                 for i in range(24)])==[4,['Bdirect']]
p = dict(roots=['A','B'],rules=rules,selected=['Adirect','Bdirect'])
assert subprocess.run(['lean','--run','Main.lean','bound'],
    text=True,input=json.dumps(p)+'\n').returncode==1
assert branch_bound([],rules)==[0,[]]
assert subprocess.run(['lean','--run','Main.lean','bound'],
    input=json.dumps(dict(p,selected=[]))+'\n',text=True).returncode==1

repair_rules=[dict(id='via',key='root',deps=['lemma'],rank=1,cost=1),
              dict(id='direct',key='root',deps=[],rank=0,cost=4)]
def repair(edits):
    return branch_bound(['root'],repair_rules,incremental(ledger,['root'],edits))
assert repair([])==[0,[]]
assert repair(['root'])==[1,['via']]
assert repair(['lemma'])==[4,['direct']]
assert branch_bound(['unknown'],[],update) is None
try: branch_bound(['root'],repair_rules,dict(update,dirty=[]))
except subprocess.CalledProcessError: pass
else: raise AssertionError('forged cache accepted')
