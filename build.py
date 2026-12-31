from pathlib import Path
import json, html, shutil, datetime, re
from urllib.parse import urlparse
R=Path(__file__).resolve().parent; O=R/'site'
# Rebuild the generated output, so deleted or hidden media cannot survive a previous build.
if O.exists(): shutil.rmtree(O)
O.mkdir()
published_images=set()
def e(x): return html.escape(str(x or ''),quote=True)
def load(n): return json.loads((R/'content'/f'{n}.json').read_text())
def link(u): return e(u) if urlparse(str(u)).scheme in ('https','http','mailto') else '#'
def photo(p,alt):
 p=str(p or '').lstrip('/')
 src=R/p
 if p.startswith('images/') and '..' not in Path(p).parts and src.is_file() and src.resolve().is_relative_to((R/'images').resolve()):
  published_images.add(p)
  return f'<img src="{e(p)}" alt="{e(alt)}" loading="lazy">'
 return '<div class="placeholder" aria-hidden="true">B<span>1818</span></div>'
def prose(s): return ''.join('<p>'+e(p).replace('\n','<br>')+'</p>' for p in str(s or '').split('\n\n') if p)
S=load('settings'); M=load('members')['items']; H=load('history')['items']; V=load('vacancies')['items']; E=load('events')['items']; F=load('social')['items']; today=datetime.date.today().isoformat()
nav=[('index','Home'),('events','Events'),('band','Our band'),('history','History'),('vacancies','Vacancies'),('contact','Contact')]
def page(n,title,body):
 links=''.join(f'<a href="{k}.html" '+('aria-current="page"' if n==k else '')+f'>{v}</a>' for k,v in nav)
 (O/f'{n}.html').write_text(f'''<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{e(title)} | Besses o' th' Barn Brass Band, Whitefield"><title>{e(title)} | Besses o' th' Barn Band</title><link rel="icon" type="image/png" href="images/logo.png"><link rel="stylesheet" href="assets/style.css"><script defer src="assets/site.js"></script></head><body><a class="skip" href="#main">Skip to content</a><header><div class="wrap bar"><a class="brand" href="index.html">{photo('images/logo.png','Band crest')}<span>Besses o' th' Barn<small>BRASS BAND · EST. 1818</small></span></a><button id="menu" aria-expanded="false" aria-controls="nav">Menu</button><nav id="nav">{links}</nav></div></header><main id="main">{body}</main><footer><div class="wrap split"><div><div class="footer-crest">{photo("images/logo.png","Band crest")}</div><h2>Besses o' th' Barn</h2><p>{e(S['address'])}</p><a href="{link(S['map'])}">Get directions ↗</a></div><div><a href="former.html">Former members</a><br><a href="committee.html">Committee</a><br><a href="{link(S['facebook'])}">Facebook ↗</a> · <a href="{link(S['instagram'])}">Instagram ↗</a><br><a href="mailto:{e(S['email'])}">Email us</a></div></div></footer></body></html>''')
def section(title,body,sub=''): return f'<section class="wrap section"><h2>{title}</h2>{f"<p class=muted>{sub}</p>" if sub else ""}{body}</section>'
def intro(k,t,d): return f'<section class="wrap intro"><div class="eyebrow">{k}</div><h1>{t}</h1><p>{d}</p></section>'
def cards(items): return '<div class="grid">'+''.join(items)+'</div>'
def events(items): return ''.join(f'<article class="event"><time datetime="{e(x["date"])}">{e(x["date"])}</time><div><h3>{e(x["title"])}</h3><p>{e(x.get("venue"))} · {e(x.get("time"))}</p>{prose(x.get("description"))}</div>'+ (f'<a class="button outline" href="{link(x["url"])}">Details ↗</a>' if x.get('url') else '')+'</article>' for x in items) or '<div class="panel">More music coming soon. Check back for concert announcements.</div>'
up=sorted([x for x in E if x['date']>=today],key=lambda x:x['date']); past=sorted([x for x in E if x['date']<today],key=lambda x:x['date'],reverse=True)
def vacancies(): return cards([f'<article class="panel"><div class="eyebrow">{e(x["section"])}</div><h3>{e(x["title"])}</h3>{prose(x.get("description"))}<a href="mailto:{e(S["email"])}?subject=Playing%20vacancy%20enquiry%20for%20Tony%20Rogers">Enquire about this seat ↗</a></article>' for x in V]) if V else '<p>No advertised vacancies at present. Enquiries welcome.</p>'
def member_status(x):
 status=x.get('status') or 'Current'
 if status=='Hidden': return 'Hidden'
 if status=='Former' or str(x.get('left') or '').strip(): return 'Former'
 return status
def member(x):
 name=e(x["name"]); position=e(x.get("position")); section_name=e(x.get("section"))
 dates=e(x.get("joined"))+(" – "+e(x["left"]) if x.get("left") else "")
 member_photo=photo(x.get("photo"),x["name"])
 biography=prose(x.get("bio")) or '<p class="muted">Biography coming soon.</p>'
 search=e(" ".join(str(v) for v in x.values()).lower())
 return (f'<article class="panel member filter-item" data-search="{search}">{member_photo}'
         f'<div class="inside"><h3>{name}</h3><p class="gold">{position}</p>{f"<p>{dates}</p>" if dates else ""}'
         f'<button type="button" class="member-open" aria-label="View profile for {name}" aria-haspopup="dialog">View profile ↗</button></div>'
         f'<dialog class="member-dialog" aria-label="Player profile: {name}"><form method="dialog" class="member-dialog-close"><button type="submit" autofocus>Close ×</button></form>'
         f'<div class="member-dialog-grid"><div class="member-dialog-photo">{member_photo}</div><div class="member-dialog-content">'
         f'<div class="eyebrow">{section_name}</div><h2>{name}</h2><p class="gold">{position}</p>{f"<p>{dates}</p>" if dates else ""}'
         f'<h3>Biography</h3>{biography}</div></div></dialog></article>')
def social():
 posts=cards([f'<article class="panel"><div class="eyebrow">{e(x["platform"])}</div>{prose(x.get("text"))}<a href="{link(x["url"])}">View original post ↗</a></article>' for x in F]) if F else ''
 return posts+f'<div class="grid two" id="social-feeds" data-feed-url="{e(S.get("social_feed_url",""))}"><article class="panel social-panel"><h3>Facebook</h3><p>News, concerts and announcements.</p><div id="facebook-posts" aria-live="polite"></div><button id="facebook-load">Try Facebook timeline</button><div id="facebook-feed" data-page="{e(S["facebook"])}"></div><p><a href="{link(S["facebook"])}">Visit Facebook ↗</a></p></article><article class="panel social-panel"><h3>Instagram</h3><p>Photographs and moments from the band.</p><div id="instagram-posts" aria-live="polite"></div><p><a href="{link(S["instagram"])}">Follow on Instagram ↗</a></p></article></div>'
page('index','Home',f'<section class="hero"><div class="wrap split"><div><div class="eyebrow">WHITEFIELD · MANCHESTER · SINCE 1818</div><h1>Two centuries.<br><em>One sound.</em></h1><p>{e(S["intro"])}</p><a class="button" href="events.html">Upcoming concerts</a> <a class="button outline" href="vacancies.html">Join the band</a></div><div class="hero-photo">{photo("images/band-group.jpg","Besses o’ th’ Barn Band")}</div></div></section>'+section('Upcoming performances',events(up[:3])+'<a href="events.html">All events ↗</a>')+section('Come and play',vacancies())+section('Our people, our history','<div class="grid two"><a class="panel" href="band.html"><h3>Meet the musicians</h3><p>Explore the sections of the band.</p></a><a class="panel" href="history.html"><h3>Explore our heritage</h3><p>Discover the story since 1818.</p></a></div>')+section('Life at Besses',social()))
page('events','Events',intro('LIVE MUSIC','Upcoming events.','Concerts, contests and appearances.')+section('What’s on',events(up))+section('Past performances',events(past) if past else '<p>No past events added yet.</p>'))
sections=['Musical Director','Cornets','Flugel and Horns','Euphoniums and Baritones','Trombones','Basses','Percussion','Other']
page('band','Our band',intro('OUR PEOPLE','Meet the band.','The musicians behind the Besses sound.')+'<div class="wrap band-feature">'+photo('images/band-group.jpg','Besses o’ th’ Barn Band group photograph')+'</div>'+section('Our musicians','<p><a href="former.html">Former members ↗</a> · <a href="committee.html">Committee ↗</a></p>'+''.join(f'<h3 class="section-label">{e(s)}</h3>'+ (cards([member(x) for x in M if member_status(x)=='Current' and x.get('section')==s]) if any(member_status(x)=='Current' and x.get('section')==s for x in M) else '<p class="muted">Profiles to be added.</p>') for s in sections)))
page('former','Former members',intro('OUR PEOPLE · OUR HERITAGE','Former members.','Celebrating the musicians who contributed to our story.')+section('Member archive','<label for="filter">Search by name, instrument or year</label><input id="filter" type="search" placeholder="Search the archive">'+(cards([member(x) for x in M if member_status(x)=='Former']) if any(member_status(x)=='Former' for x in M) else '<p>No former member profiles have been added yet.</p>')))
committee_roles = ('chairman', 'secretary', 'treasurer', 'contest secretary', 'librarian', 'historian')
committee_priority = {role: i for i, role in enumerate(committee_roles)}
committee_members = sorted(
    (x for x in M if member_status(x) == 'Current' and str(x.get('committee') or '').strip()),
    key=lambda x: committee_priority.get(' '.join(x['committee'].casefold().split()), len(committee_roles))
)
page('committee','Committee',intro('BEHIND THE SCENES','Our committee.','The people helping the band thrive.')+section('Committee members',cards([f'<article class="panel">{photo(x.get("photo"),x["name"])}<h3>{e(x["name"])}</h3><p>{e(x["committee"])}</p></article>' for x in committee_members]) if committee_members else '<p>Committee profiles to be added.</p>'))
entries=[]
for x in sorted(H,key=lambda x:(int(x['year']),int(x.get('month') or 0),int(x.get('day') or 0))):
 imgs=''.join(f'<figure>{photo(p.get("image"),p.get("caption"))}<figcaption>{e(p.get("caption"))} {e(p.get("credit"))}</figcaption></figure>' for p in x.get('photos',[])); entries.append(f'<article class="timeline filter-item" data-search="{e(str(x).lower())}"><div class="year">{e(x.get("date_label") or x["year"])}</div><div><div class="eyebrow">{e(x.get("category"))}</div><h3>{e(x["title"])}</h3>{prose(x.get("body"))}<div class="grid two">{imgs}</div>{prose(x.get("sources"))}</div></article>')
page('history','History',intro('EST. 1818','Our history.','Over two centuries of brass music.')+section('The Besses timeline','<label for="filter">Search the timeline</label><input id="filter" type="search" placeholder="Year, topic or keyword">'+''.join(entries)))
page('vacancies','Vacancies',intro('JOIN US','Come and play.','We welcome enquiries from musicians.')+section('Current vacancies',vacancies()+f'<p>Contact Tony Rogers: <a href="mailto:{e(S["email"])}">{e(S["email"])}</a></p>'))
page('contact','Contact',intro('GET IN TOUCH','Let’s talk.','Ask about joining, rehearsals or booking the band.')+section('Contact the band',f'<div class="grid two"><article class="panel"><h3>Playing enquiries</h3><p>Tony Rogers</p><a href="mailto:{e(S["email"])}?subject=Playing%20enquiry%20for%20Tony%20Rogers">Email Tony Rogers ↗</a></article><article class="panel"><h3>General and booking enquiries</h3><a href="mailto:{e(S["email"])}">Email the band ↗</a><p>{e(S["address"])}</p><a href="{link(S["map"])}">Directions ↗</a></article></div>'))
for d in ['assets','admin']: shutil.copytree(R/d,O/d,dirs_exist_ok=True)
# Only media referenced by a rendered public page belongs in the public artifact.
for p in sorted(published_images):
 target=O/p
 target.parent.mkdir(parents=True,exist_ok=True)
 shutil.copy2(R/p,target)
(O/'.nojekyll').touch()
