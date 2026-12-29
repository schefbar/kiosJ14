import os, json, urllib.request, datetime, pathlib
url=os.environ['SPORTLINK_ICAL_URL']
req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 Korfbalplanner/1.0','Accept':'text/calendar,*/*'})
with urllib.request.urlopen(req,timeout=35) as response:
    text=response.read().decode('utf-8-sig')
if 'BEGIN:VCALENDAR' not in text: raise ValueError('Sportlink gaf geen geldige kalender terug')
lines=[]
for line in text.replace('\r\n','\n').split('\n'):
    if line.startswith((' ','\t')) and lines: lines[-1]+=line[1:]
    else: lines.append(line)
def unescape(s):
    return s.replace('\\n','\n').replace('\\,',',').replace('\\;',';').replace('\\\\','\\')
def parse_dt(s):
    s=s.strip()
    try:
        if len(s)==8: return datetime.datetime.strptime(s,'%Y%m%d').replace(tzinfo=datetime.timezone.utc)
        if s.endswith('Z'): return datetime.datetime.strptime(s,'%Y%m%dT%H%M%SZ').replace(tzinfo=datetime.timezone.utc)
        return datetime.datetime.strptime(s[:15],'%Y%m%dT%H%M%S').replace(tzinfo=datetime.timezone(datetime.timedelta(hours=1)))
    except ValueError:return None
items=[]; event=None
for line in lines:
    if line=='BEGIN:VEVENT':event={}
    elif line=='END:VEVENT':
        if event:
            dt=parse_dt(event.get('DTSTART',''))
            if dt:
                title=unescape(event.get('SUMMARY',''))
                loc=unescape(event.get('LOCATION',''))
                desc=unescape(event.get('DESCRIPTION',''))
                # Only mark home if the location explicitly names Nieuw-Vennep.
                home='nieuw-vennep' in loc.lower() or 'nieuw vennep' in loc.lower()
                items.append({'id':event.get('UID') or dt.isoformat()+title,'start':dt.isoformat(),'title':title,'location':loc,'description':desc,'home':home})
        event=None
    elif event is not None and ':' in line:
        key,val=line.split(':',1);event[key.split(';')[0]]=val
items.sort(key=lambda x:x['start'])
if not items:raise ValueError('Geen wedstrijden gevonden; bestaand bestand blijft intact')
out={'updatedAt':datetime.datetime.now(datetime.timezone.utc).isoformat(),'events':items}
pathlib.Path('wedstrijden.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Verwerkt:',len(items),'agenda-afspraken')
