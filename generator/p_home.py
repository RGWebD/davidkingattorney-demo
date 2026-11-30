from shell import *
ROMAN=['I','II','III','IV','V','VI']
def review_card(r,i=0):
    return f'<blockquote class="rq" data-r style="--d:{i}">{stars(r["stars"])}<p>{e(r["text"])}</p><footer>{e(r["name"])}<span>Google review · {r["age"]}</span></footer></blockquote>'
def letters_stack():
    return f'''<div class="stack" aria-label="Excerpts from two letters published on his website">
<article class="letter a"><div class="seal" aria-hidden="true">FL<br>HOUSE</div><div class="lh">Florida House of Representatives<br>John Thrasher, Speaker</div><div class="dt">September 28, 2000</div>
<blockquote>“You discovered this during the course of your pro bono work for the legal aid office… you researched and drafted proposed legislation to correct this situation.”</blockquote><div class="sig">John Thrasher<span>Speaker of the House · on HB 153</span></div></article>
<article class="letter b"><div class="seal" aria-hidden="true">FL<br>HOUSE</div><div class="lh">Florida House of Representatives<br>Johnnie Byrd, Speaker</div><div class="dt">March 3, 2003</div>
<blockquote>“Due in part to your work, many of Florida’s low income families will be protected in their greatest times of need.”</blockquote><div class="sig">Johnnie Byrd<span>Speaker · on House Bill 791</span></div></article>
<div class="wax" aria-hidden="true">FLORIDA<br>STATUTE</div></div>'''
def home():
    pa=''.join(f'<a class="pa" href="{h}" data-tilt data-r style="--d:{i}"><span class="num" aria-hidden="true">{ROMAN[i]}</span><h3>{t}</h3><p>{d}</p><span class="go-l">Read more {ic("arrow")}</span></a>' for i,(h,t,d) in enumerate(AREAS))
    mq=''.join(f'<span>{t}</span>' for t in ['Wills','Trusts','Estate Planning','Advance Directives','Corporations','LLCs','Partnerships','Buying a Business','Selling a Business','Commercial Real Estate','1031 Exchanges','Franchises'])
    revs=''.join(review_card(r,i) for i,r in enumerate(REVIEWS[:3]))
    body=f'''
<section class="hero grain"><div class="glow" aria-hidden="true"></div><div class="outline" aria-hidden="true">Kingsley Ave</div><div class="wrap">
<div><span class="kick lt">Attorney at Law · Orange Park, Florida</span>
<h1 class="split">Business and estate law, <em>face to face</em> on Kingsley Avenue.</h1>
<p class="lead">David A. King offers business legal services and personal legal services for small and medium size businesses and for families, and has practiced in Orange Park since 1986.</p>
<div class="ctas">{call_btn('xl')}{req_btn('ghost xl')}</div>
<div class="trust">{rating_chip()}{status_chip()}</div></div>
<div>{arch('office-entry','The arched brick entrance and double doors of the law office at 1416 Kingsley Avenue',None,'4/5','52% 50%',True)}</div></div></section>
<div class="mqw" aria-hidden="true"><div class="mq"><div class="tr">{mq}{mq}</div></div></div>
<section class="sec"><div class="wrap"><div class="head"><span class="kick">The personal touch</span><h2 class="split">A small office that answers its own phone.</h2>
<p class="lead">“I value the personal touch and prefer to speak to clients over the phone or in person. This allows me to create a personal relationship and properly tailor my services to meet your legal needs.”</p>{FROM_SITE()}</div>
<div class="promise">
<div class="pc" data-r style="--d:0">{ic("user")}<h3>A person, not a machine</h3><p>When you call the office you are greeted by a helpful person and not by a machine.</p></div>
<div class="pc" data-r style="--d:1">{ic("phone")}<h3>Calls returned the same day</h3><p>He prides himself on returning phone calls promptly, within the same day, and on meeting deadlines.</p></div>
<div class="pc" data-r style="--d:2">{ic("handshake")}<h3>Face to face with the attorney</h3><p>Estate planning office conferences are face to face with an attorney, never with staff persons.</p></div>
<div class="pc" data-r style="--d:3">{ic("moon")}<h3>Lunchtime and evenings</h3><p>The phones are answered during lunchtime, and evening appointments are available upon request.</p></div>
</div></div></section>
<section class="sec dark grain"><div class="outline" aria-hidden="true" style="right:-4vw;top:40px">§ § §</div><div class="wrap"><div class="head"><span class="kick">Areas of practice</span><h2 class="split">Six areas, one attorney you can sit down with.</h2><p class="lead">The same six areas his own website lists, each with its own page.</p></div>
<div class="pgrid">{pa}</div>
<div class="stats" style="margin-top:70px">
<div class="st"><span class="odo" data-odo="1986">1986</span><small>Practicing in Orange Park since</small></div>
<div class="st"><span class="odo" data-odo="4.9">4.9</span><small>Google rating · {NREV} reviews</small></div>
<div class="st"><span class="odo" data-odo="63">63</span><small>Items on the closing document checklist</small></div>
<div class="st"><span class="odo" data-odo="2">2</span><small>Bills he authored that became Florida law</small></div>
</div></div></section>
<section class="sec dark deep grain"><div class="wrap laws"><div>{letters_stack()}</div>
<div><span class="kick">From a legal-aid case to the statute books</span><h2 class="split">He wrote the fix into Florida law.</h2>
<p class="lead">During pro bono work for the legal aid office, he found that divorcing spouses were being taxed on a deed that only removed one name from their former homestead. He researched and drafted the bill that became law in 1997, and authored another that became law in 2001.</p>
<div class="statutes"><div class="statute">§ 201.02(7)<small>HB 153 · law on May 30, 1997</small></div><div class="statute">§ 222.25(3)<small>Listed among his authorships</small></div></div>
<div class="ctas"><a class="btn" href="about.html#laws">Read the letters {ic("arrow")}</a></div><p class="note">Quoted from two letters published on his website.</p></div></div></section>
<section class="sec"><div class="wrap"><div class="rhead"><div><span class="kick">Google reviews</span><h2 class="split">What clients say.</h2></div>
<div class="rbig"><b>{RATING}</b><div>{stars(RATING)}<br><a class="gbp" href="{GBP}" target="_blank" rel="noopener">{ic("g")}See our Google reviews ({NREV})</a></div></div></div>
<div class="rgrid">{revs}</div><p class="note">Quoted exactly as written on Google. Every matter is different, and reviews are not a promise of any outcome.</p>
<div class="ctas" style="margin-top:26px"><a class="btn pine" href="reviews.html">All reviews {ic("arrow")}</a></div></div></section>
<section class="sec paper2"><div class="wrap find"><div class="hsf" data-r>
{pic('office-street','The brick office building at 1416 Kingsley Avenue with its monument sign on the lawn, framed by tall pines')}
<div class="hs" style="--x:12.5%;--y:84%"><button type="button" aria-expanded="false" aria-label="Monument sign">1</button><span class="lbl">The brick monument sign at the road</span></div>
<div class="hs" style="--x:60%;--y:78%"><button type="button" aria-expanded="false" aria-label="Arched entrance">2</button><span class="lbl">The arched front entrance</span></div>
<div class="hs" style="--x:40%;--y:94%"><button type="button" aria-expanded="false" aria-label="Kingsley Avenue">3</button><span class="lbl">Kingsley Avenue, in the Town of Orange Park</span></div></div>
<div><span class="kick">Finding the office</span><h2 class="split">Look for the brick sign.</h2><p>{ADDR}. Wheelchair-accessible entrance, parking lot and restroom.</p>
<ol class="dirs"><li><b>1</b><span><strong>From Blanding Boulevard:</strong> take Kingsley Avenue east 1.3 miles. The office is on the right, just past SouthState Bank.</span></li>
<li><b>2</b><span><strong>From U.S. 17 / Park Avenue:</strong> take Kingsley Avenue west 1.4 miles, go through the Orange Avenue light and turn left at the cut in the median.</span></li></ol>
<div class="ctas" style="margin-top:24px"><a class="btn pine" href="{DIRS}" target="_blank" rel="noopener">{ic("pin")}Get directions</a>{gbp_link('Find us on Google')}</div></div></div></section>
{cta_band()}'''
    faq={"@type":"FAQPage","mainEntity":[
     {"@type":"Question","name":"What are the office hours?","acceptedAnswer":{"@type":"Answer","text":"Monday through Friday, 9:00 AM to 5:00 PM. The phones are answered during lunchtime, and evening appointments are available upon request."}},
     {"@type":"Question","name":"Where is the office?","acceptedAnswer":{"@type":"Answer","text":f"{ADDR}. From Blanding Boulevard, take Kingsley Avenue east 1.3 miles; the office is on the right."}},
     {"@type":"Question","name":"What areas of law does David A. King practice?","acceptedAnswer":{"@type":"Answer","text":"Corporations, partnerships and LLCs; wills, trusts and estate planning; purchase or sale of businesses; commercial real estate; tax deferred (1031) exchanges; and franchises."}},
     {"@type":"Question","name":"How do I reach the office?","acceptedAnswer":{"@type":"Answer","text":f"Call {PHONE}. When you call, a person answers, not a machine."}}]}
    intro='''<div class="intro" role="presentation"><div class="wall top"></div><div class="wall bot"></div><div class="plaque"><b>DAVID A. KING</b><i>ATTORNEY AT LAW</i></div><button class="skipi" type="button">Skip intro</button></div>'''
    return page('index.html',f'{NAME} | Orange Park, FL business & estate planning attorney','David A. King, Attorney at Law: wills, trusts, estate planning, business entities, business sales, commercial real estate, 1031 exchanges and franchises at 1416 Kingsley Ave, Orange Park, FL. Call (904) 269-6699.',body,[faq,person_ld()],intro)
