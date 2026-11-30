from shell import *
from p_home import review_card
def about():
    tl=''.join(f'<li><b>{y}</b><span>{e(t)}</span></li>' for y,t in COMMUNITY)
    media=f'<div class="portrait">{pic("david-king","Portrait of attorney David A. King in a dark suit and blue tie",eager=True)}</div>'
    body=phero('about.html','About the attorney','David A. King.',
     'A business transaction and estate planning attorney in Orange Park. He came here from his hometown of Dayton, Ohio, a complete stranger to Northeast Florida, and opened his office in 1986.',media,'About','1986')
    body+=f'''
<section class="sec"><div class="wrap two"><div class="prose"><span class="kick">Personal and professional profile</span><h2 class="split">Rooted in Clay County since 1986.</h2>
<p>His undergraduate degree, in business administration, is from The Ohio State University, conferred cum laude, and his law degree is from Florida State University. Before law, his website lists management experience at General Motors.</p>
<p>He credits a significant portion of his success to joining and being active in the Clay County Chamber of Commerce and the Clay County Bar Association. He served as General Counsel to the Chamber from 1987 to 2005 and again from 2011 through 2013, and as President of the Clay County Bar Association in 1989–1990 and again in 2011.</p>
<p>When you call the office you are greeted by a helpful person and not by a machine. Dave feels that this fact is indicative of his personal approach to serving his clients.</p>{FROM_SITE()}
<div class="dark" style="border-radius:var(--r);padding:6px 16px 16px;margin-top:26px"><a class="verify" href="{BAR_URL}" target="_blank" rel="noopener">{ic("shield")}<span><b>The Florida Bar #{BAR_NO}</b><span>Listed as a member in good standing, eligible to practice law in Florida. Check it on The Florida Bar’s directory.</span></span></a></div></div>
<div><p class="kick">Timeline</p><div class="tl"><span class="fill" aria-hidden="true"></span><ol>{tl}</ol></div><p class="note">Community roles and dates as listed on his website.</p></div></div></section>
<section class="sec dark grain" id="laws"><div class="wrap"><div class="head"><span class="kick">Authorships</span><h2 class="split">The laws he helped write.</h2>
<p class="lead">His website lists him as the author of Florida Statutes Section 201.02(7) and Section 222.25(3), and publishes two letters from Speakers of the Florida House of Representatives. Tap a letter to read the full scan.</p></div>
<div class="two"><div class="dq"><h3>HB 153 · F.S. 201.02(7)</h3><blockquote>“You discovered this during the course of your pro bono work for the legal aid office. Realizing that this amounted to an individual ‘being kicked when they were already down,’ you researched and drafted proposed legislation to correct this situation.”</blockquote>
<p class="note">John Thrasher, Speaker of the House, September 28, 2000. HB 153 became law on May 30, 1997, with an effective date of July 1, 1997, after the 1995, 1996 and 1997 sessions.</p></div>
<div class="dq"><h3>House Bill 791 · 2001</h3><blockquote>“I personally had the privilege of being able to sponsor your bill when it was first presented as House Bill 1601. Although the bill did not pass during the 2000 Legislative Session, I was pleased to see it become law in 2001.”</blockquote>
<p class="note">Johnnie Byrd, Speaker, March 3, 2003.</p></div></div>
<div class="scan"><figure><button type="button" data-lb="assets/img/letter-hb153.webp" data-alt="Scan of the September 28, 2000 letter from Speaker John Thrasher to David King about HB 153">{pic("letter-hb153","Scan of the 2000 letter from Florida House Speaker John Thrasher about HB 153")}</button><figcaption>Letter from Speaker John Thrasher, 2000 (scan from his website)</figcaption></figure>
<figure><button type="button" data-lb="assets/img/letter-hb791.webp" data-alt="Scan of the March 3, 2003 letter from Speaker Johnnie Byrd to David King about House Bill 791">{pic("letter-hb791","Scan of the 2003 letter from Florida House Speaker Johnnie Byrd about House Bill 791")}</button><figcaption>Letter from Speaker Johnnie Byrd, 2003 (scan from his website)</figcaption></figure></div>
<div class="tlb" hidden role="dialog" aria-modal="true" aria-label="Letter scan"><img alt=""><button type="button" aria-label="Close">×</button></div></div></section>
<section class="sec"><div class="wrap"><div class="head"><span class="kick">Community</span><h2 class="split">Organizations he has served.</h2></div><ul class="ticks">
<li>Clay County Bar Association: President, 1989–1990 and 2011</li><li>Clay County Chamber of Commerce: Legal Counsel, 1987–2005 and 2011–2013</li><li>Clay County Chamber of Commerce: Director, 1987–1994 and 2015–2016</li><li>Clay County Association of Realtors: Legal Counsel, 1991–1992</li><li>Clay County Committee of 100, 1987–1998</li><li>Orange Park Medical Center: Board of Trustees, 1994–2001 and from 2011</li><li>Small Business Resource Network (SBRN) at the University of North Florida</li><li>Clay Florida Economic Development Corporation (EDC)</li></ul><p class="note">As listed on his website.</p></div></section>
{cta_band()}'''
    return page('about.html','About David A. King | Attorney at Law, Orange Park FL','David A. King: Florida State University law degree, Ohio State business degree, practicing in Orange Park since 1986, past President of the Clay County Bar Association, and author of two Florida statutes.',body,[person_ld()])
def reviews():
    revs=''.join(review_card(r,i) for i,r in enumerate(REVIEWS))
    gauge=f'''<div class="dial" style="max-width:360px"><svg viewBox="0 0 500 500" role="img" aria-label="Rated {RATING} out of 5 on Google"><circle cx="250" cy="250" r="200" fill="none" stroke="#0C211C" stroke-width="26"/>
<circle class="arcI" cx="250" cy="250" r="200" stroke="#C8A45C" transform="rotate(-90 250 250)" style="--len:{2*math.pi*200*RATING/5:.1f}"/><circle cx="250" cy="250" r="160" fill="#0C211C"/></svg><div class="ctr"><div><b>{RATING}</b><small>OUT OF 5 · {NREV} REVIEWS</small></div></div></div>'''
    body=phero('reviews.html','Google reviews','Clients in <em>their own words.</em>',f'Rated {RATING} out of 5 from {NREV} Google reviews: fifteen 5-star reviews and one 4-star review.',gauge,'Reviews','4.9',
      f'<div class="ctas">{gbp_link("See our Google reviews","btn")}{call_btn("ghost")}</div>')
    body+=f'''<section class="sec"><div class="wrap"><div class="rhead"><div><span class="kick">Selected reviews</span><h2 class="split">Quoted exactly as written.</h2></div><div class="rbig"><b>{RATING}</b><div>{stars(RATING)}<br>{gbp_link(f"See all {NREV} on Google")}</div></div></div>
<div class="rgrid" style="grid-template-columns:repeat(2,1fr)">{revs}</div>
<p class="note">Reviews are from Google and appear unedited, spelling included. Every matter is different, and reviews are not a promise of any outcome. Read every review on <a href="{GBP}" target="_blank" rel="noopener">his Google Business Profile</a>.</p></div></section>{cta_band()}'''
    return page('reviews.html','Google Reviews | David A. King, Attorney at Law, Orange Park FL',f'David A. King is rated {RATING} out of 5 from {NREV} Google reviews. Read what clients say about wills, estate planning, commercial real estate and LLC formation.',body)
import math
def contact():
    days=[('Mon',540,1020),('Tue',540,1020),('Wed',540,1020),('Thu',540,1020),('Fri',540,1020),('Sat',None,None),('Sun',None,None)]
    A,B=480,1080
    ax=''.join(f'<span style="--t:{(m-A)/(B-A)*100:.2f}%">{(m//60)%12 or 12}{"a" if m<720 else "p"}</span>' for m in range(A,B+1,120))
    cols=''.join(f'<div class="day" aria-label="{d}: {"9 AM to 5 PM" if o else "Closed"}">'+(f'<div class="bar" style="--t:{(o-A)/(B-A)*100:.2f}%;--h:{(c-o)/(B-A)*100:.2f}%;--d:{i}"></div>' if o else '<em>Closed</em>')+f'<small>{d}</small></div>' for i,(d,o,c) in enumerate(days))
    opts=''.join(f'<option>{e(t)}</option>' for _,t,_ in AREAS)+'<option>Something else</option>'
    media=f'<figure class="frame">{pic("office-sign","The brick monument sign reading David A. King, Attorney at Law",eager=True)}<figcaption>{ADDR}</figcaption></figure>'
    body=phero('contact.html','Contact','Call, write, <em>or stop by.</em>','He values the personal touch and prefers to speak with clients over the phone or in person. Calls are returned promptly, within the same day.',media,'Contact','Call',
      f'<div class="ctas">{call_btn("xl")}{gbp_link("Find us on Google","btn ghost")}</div><div class="trust">{status_chip()}</div>')
    body+=f'''
<section class="sec"><div class="wrap"><div class="cgrid">
<a class="cc" href="{TEL}" data-r style="--d:0">{ic("phone")}<small>Call</small><b>{PHONE}</b></a>
<a class="cc" href="mailto:{EMAIL}" data-r style="--d:1">{ic("mail")}<small>Email</small><b>{EMAIL}</b></a>
<a class="cc" href="{GBP}" target="_blank" rel="noopener" data-r style="--d:2">{ic("pin")}<small>Visit · Find us on Google</small><b>{STREET}, {CITY}</b></a>
<div class="cc" data-r style="--d:3">{ic("fax")}<small>Fax</small><b>{FAX}</b></div></div>
<p class="note">{gbp_link("Find us on Google")} &nbsp;·&nbsp; {RATING} stars from {NREV} reviews &nbsp;·&nbsp; Phone and email as listed with The Florida Bar.</p></div></section>
<section class="sec paper2"><div class="wrap two"><div><span class="kick">Office hours</span><h2 class="split">Monday to Friday, 9 to 5.</h2>
<p>The phones are answered during lunchtime, and evening appointments are available upon request. Closed Saturday and Sunday. Holiday hours may vary, so call ahead.</p>{status_chip()}</div>
<div><div class="hchart" data-a="{A}" data-b="{B}" role="img" aria-label="Weekly hours: Monday to Friday 9 AM to 5 PM, closed weekends"><div class="ax">{ax}</div>{cols}<div class="now" hidden></div></div></div></div></section>
<section class="sec" id="request"><div class="wrap two"><div><span class="kick">Request a call</span><h2 class="split">Tell the office when to call you.</h2>
<p>This opens a pre-filled email in your own mail app, addressed to the office. Nothing is sent from this page, and there is no online booking.</p>
<p class="note">{NOTADVICE}</p></div>
<form class="form req" novalidate><div class="row"><label>Your name<input name="name" autocomplete="name" required></label><label>Phone<input name="phone" type="tel" autocomplete="tel" required></label></div>
<div class="row"><label>Best time to call<select name="time"><option>Morning</option><option>Lunchtime</option><option>Afternoon</option><option>Ask about an evening appointment</option></select></label><label>Topic<select name="topic">{opts}</select></label></div>
<label>A short note (no confidential details)<textarea name="note" rows="4"></textarea></label>
<div class="ctas"><button class="btn brick" type="submit">{ic("mail")}Open the email</button>{call_btn('ghost',"Or call "+PHONE,'')}</div></form></div></section>
<section class="sec paper2"><div class="wrap find"><div class="mapw"><iframe src="{MAP_EMBED}" title="Map: David A. King, Attorney at Law, 1416 Kingsley Ave, Orange Park" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
<div><span class="kick">Directions</span><h2 class="split">Kingsley Avenue, Town of Orange Park.</h2>
<div class="dtabs" role="tablist" aria-label="Directions from"><button role="tab" id="d1" aria-controls="dp1" aria-selected="true">From Blanding Blvd</button><button role="tab" id="d2" aria-controls="dp2" aria-selected="false" tabindex="-1">From U.S. 17 / Park Ave</button></div>
<div role="tabpanel" id="dp1" aria-labelledby="d1"><p>Take Kingsley Avenue east from Blanding Boulevard (Orange Park High School is at the intersection). Travel 1.3 miles; 1416 Kingsley Avenue is on the right. The light before the office is Bellair Boulevard / Village Way, and the business right before the office is SouthState Bank.</p></div>
<div role="tabpanel" id="dp2" aria-labelledby="d2" hidden><p>Take Kingsley Avenue west from U.S. Highway 17 / Park Avenue (Winn-Dixie is north of the intersection and Orange Park Town Hall is south). Travel 1.4 miles; the office is on the left. Go through the traffic light at Orange Avenue and turn left into the office at the cut in the median.</p></div>
<p class="note">Directions as published on his website. Wheelchair-accessible entrance, parking lot and restroom (Google).</p>
<div class="ctas" style="margin-top:20px"><a class="btn pine" href="{DIRS}" target="_blank" rel="noopener">{ic("pin")}Get directions</a>{gbp_link('Find us on Google')}</div></div></div></section>'''
    return page('contact.html','Contact & Directions | David A. King, Attorney at Law, Orange Park FL',f'Call {PHONE}, email {EMAIL} or visit {ADDR}. Open Monday to Friday 9 AM to 5 PM; evening appointments available upon request.',body)
def notfound():
    body=f'''<section class="phero grain" style="min-height:80vh"><div class="wrap"><div><span class="kick lt">Page not found</span><h1>This page has moved, or never existed.</h1><p class="lead">Try the home page, or call the office.</p>
<div class="ctas"><a class="btn" href="{REPO}">Home</a>{call_btn('ghost')}</div></div><div></div></div></section>'''
    h=page('404.html','Page not found | '+NAME,'Page not found.',body)
    import re
    h=re.sub(r'href="([a-z0-9-]+\.html)',lambda m:f'href="{REPO}{m.group(1)}',h)
    return h.replace('href="assets/',f'href="{REPO}assets/').replace('src="assets/',f'src="{REPO}assets/').replace('href="index.html',f'href="{REPO}index.html').replace('href="favicon.ico',f'href="{REPO}favicon.ico').replace('href="apple-touch',f'href="{REPO}apple-touch')
