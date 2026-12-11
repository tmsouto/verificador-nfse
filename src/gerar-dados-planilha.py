import openpyxl, json, re, sys
ws=openpyxl.load_workbook(sys.argv[1],data_only=True)['SERVIÇOS']
nbs={}; lc={}; cur=None
for r in range(6,ws.max_row+1):
    v=ws.cell(r,2).value
    if v is not None:
        d=re.sub(r'\D','',str(v)); cur=d if len(d)==9 else None
        if cur: nbs[cur]=[str(ws.cell(r,3).value or '').strip(),[]]
    cod=ws.cell(r,4).value
    if cur and cod:
        c=str(cod).strip(); lc.setdefault(c,str(ws.cell(r,5).value or '').strip())
        ct=str(ws.cell(r,8).value or '').strip(); red=ws.cell(r,9).value
        nbs[cur][1].append([c,ct,red if isinstance(red,(int,float)) else None])
json.dump({'nbs':nbs,'lc':lc},open(sys.argv[2],'w'),ensure_ascii=False,separators=(',',':'))
