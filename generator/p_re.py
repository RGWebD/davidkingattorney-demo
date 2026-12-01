from shell import *
import math
def dial():
    R=200; ticks=[]
    for d in range(0,180,5):
        a=d/180*2*math.pi-math.pi/2; big=d%15==0; r1=R+22 if big else R+18; r2=R+34 if big else R+26
        ticks.append(f'<line x1="{250+r1*math.cos(a):.1f}" y1="{250+r1*math.sin(a):.1f}" x2="{250+r2*math.cos(a):.1f}" y2="{250+r2*math.sin(a):.1f}" stroke="{"#E5CD93" if big else "#6f8a80"}" stroke-width="{2 if big else 1}"/>')
    lab=''
    for d,t in [(0,'Day 0'),(45,'Day 45'),(90,'90'),(135,'135')]:
        a=d/180*2*math.pi-math.pi/2; r=R+56
        lab+=f'<text x="{250+r*math.cos(a):.1f}" y="{250+r*math.sin(a)+5:.1f}" text-anchor="middle" font-family="Cinzel,serif" font-weight="700" font-size="15" fill="#E5CD93">{t}</text>'
    C=2*math.pi*R
    return f'''<div class="dial"><svg viewBox="-44 -44 588 588" role="img" aria-label="A 180-day exchange clock: the first 45 days are the identification period, and the full 180 days are the closing period">
<circle cx="250" cy="250" r="{R}" fill="none" stroke="#0C211C" stroke-width="26"/>
<circle class="arcC" cx="250" cy="250" r="{R}" stroke="#B65340" transform="rotate(-90 250 250)" style="--len:{C:.1f}"/>
<circle class="arcI" cx="250" cy="250" r="{R}" stroke="#C8A45C" transform="rotate(-90 250 250)" style="--len:{C*45/180:.1f}"/>
{''.join(ticks)}{lab}<circle cx="250" cy="250" r="150" fill="#0C211C" stroke="#1E4237" stroke-width="2"/>
<g class="hand"><line x1="250" y1="250" x2="250" y2="62" stroke="#F5EEE1" stroke-width="4" stroke-linecap="round"/><circle cx="250" cy="62" r="9" fill="#F5EEE1"/></g><circle cx="250" cy="250" r="10" fill="#C8A45C"/></svg>
<div class="ctr"><div><b>180</b><small>DAYS ON THE CLOCK</small></div></div></div>
<div class="legend"><span><i style="background:#C8A45C"></i>Days 1–45: identification</span><span><i style="background:#B65340"></i>Days 46–180: closing</span></div>'''
def realestate():
    cre=''.join(f'<li>{e(c)}</li>' for c in CRE)
    media=f'<figure class="frame">{pic("office-street","The office at 1416 Kingsley Avenue seen from the street, a brick building with an arched entry among tall pines",eager=True)}<figcaption>1416 Kingsley Avenue, Orange Park</figcaption></figure>'
    body=phero('real-estate.html','Commercial Real Estate · 1031 Exchanges','Commercial property, <em>closed with care.</em>',
     'His real estate practice concentrates on commercial real estate, and by choice does very little residential work. He has also acted as qualified intermediary and trustee in Section 1031 tax deferred exchanges for more than twenty-five years, as his site puts it.',media,'Real Estate &amp; 1031','1031')
    body+=f'''
<section class="sec" id="commercial"><div class="wrap"><div class="head"><span class="kick">Commercial real estate</span><h2 class="split">What the office handles.</h2></div>
<ul class="ticks">{cre}</ul>
<div class="two" style="margin-top:50px"><div class="dq" style="background:#fff;border-color:var(--line)"><h3 style="color:var(--pine)">Title insurance</h3><p style="margin:0;color:var(--mute)">His site says the office provides title insurance as a title insurance agent for Attorneys’ Title Fund Services, LLC / Old Republic National Title Insurance Company.</p><p class="note">From his website · please confirm current details with the office.</p></div>
<div>{FROM_SITE()}<div class="ctas" style="margin-top:18px">{req_btn('brick','Ask about a closing','Commercial Real Estate')}</div></div></div></div></section>
<section class="sec dark grain" id="exchange"><div class="wrap"><div class="head"><span class="kick">Tax deferred (1031) exchanges</span><h2 class="split">Two deadlines. No extensions.</h2>
<p class="lead">Every Section 1031 tax deferred exchange runs on two important time periods: a 45-day identification period and a 180-day closing period. In his site’s words: “The IRS grants no exceptions and no extensions to these 45/180 day time periods!”</p></div>
<div class="xc"><div>{dial()}</div><div class="xform"><label for="xdate">Date your property sold</label><input id="xdate" type="date">
<div class="xout"><div><small>Day 45 · identify by</small><b data-d45>Pick a date</b></div><div><small>Day 180 · close by</small><b data-d180>Pick a date</b></div></div>
<p class="xwarn">Calendar days counted from the date you enter. His site notes that “in some instances you are not eligible for that entire number of days”, and these periods apply even if the delay was caused by another party. Confirm your actual deadlines with the office and your accountant.</p></div></div>
<div class="head" style="margin-top:80px"><h3 style="color:var(--gold2)">Tax deferred, not “tax free”</h3><p class="lead">The strategy does not eliminate the tax due; it defers it to a later period. The Treasury Regulations require a written agreement, and the office regularly drafts “Real Estate Exchange Trust Agreements” for clients. It is always best to have your accountant review whether a bona fide tax benefit will exist for you.</p>{chip('From his website',OLD_SITE)}</div></div></section>
<section class="sec" id="mistakes"><div class="wrap"><div class="head"><span class="kick">From his 1031 page</span><h2 class="split">The three most common mistakes.</h2></div>
<div class="mist"><div data-r style="--d:0"><p>Receiving the exchange funds directly, in your hands, before hiring a qualified intermediary and signing an “Exchange Trust Agreement”.</p></div>
<div data-r style="--d:1"><p>The person or entity selling the real property at the beginning is not the exact same person or entity purchasing the exchange real property.</p></div>
<div data-r style="--d:2"><p>Inadvertently or unknowingly violating the “like kind” rules.</p></div></div>
<p class="note">General information only, not tax or legal advice for your situation.</p></div></section>
{cta_band('Plan your exchange early')}'''
    faq={"@type":"FAQPage","mainEntity":[{"@type":"Question","name":"What are the 1031 exchange time periods?","acceptedAnswer":{"@type":"Answer","text":"There are two: a 45-day identification period and a 180-day closing period. The IRS grants no exceptions and no extensions, and in some instances you are not eligible for the entire number of days."}},
     {"@type":"Question","name":"Does the office handle residential real estate?","acceptedAnswer":{"@type":"Answer","text":"The real estate practice concentrates on commercial real estate and, by choice, does very little residential real estate."}}]}
    return page('real-estate.html','Commercial Real Estate & 1031 Exchanges | David A. King, Attorney, Orange Park FL','Commercial real estate closings, contracts, deeds, notes, mortgages, easements, title searches and title insurance, plus Section 1031 tax deferred exchanges in Orange Park, FL.',body,[faq])
