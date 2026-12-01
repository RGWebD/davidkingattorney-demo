from shell import *
def business():
    fm=''.join(f'<li>{e(s)}</li>' for s in FORMATION)
    sale=''.join(f'<div class="step" data-n="{i+1}"><h4><small>Step {i+1}</small>{e(t)}</h4><p>{e(d)}</p>{"<div class=wax aria-hidden=true>CLOSED</div>" if i==len(SALE)-1 else ""}</div>' for i,(t,d) in enumerate(SALE))
    media=f'<figure class="frame">{pic("office-sign","The brick monument sign reading David A. King, Attorney at Law in gold letters",eager=True)}<figcaption>The sign out front on Kingsley Avenue</figcaption></figure><div class="folders" aria-label="Documents drafted when forming a company"><div style="--d:0"><small>Step 4</small>Articles of Organization</div><div style="--d:1"><small>Step 5</small>Operating Agreement</div><div style="--d:2"><small>Step 6</small>Stock Certificates</div></div>'
    body=phero('business.html','Business Law','From forming the company <em>to selling it.</em>',
     'Corporations, partnerships and limited liability companies, the purchase or sale of businesses and professional practices, and franchises. More than thirty-five years of experience in this area, as his website puts it.',media,'Business Law','LLC')
    body+=f'''
<section class="sec" id="entities"><div class="wrap two"><div class="prose stick"><span class="kick">Corporations · Partnerships · LLCs</span><h2 class="split">Forming your company, start to finish.</h2>
<p>Services in this area include forming your new business entity, annual and special meeting minutes, ownership changes, fictitious name filings, and buy/sell agreements between the owners to plan for the orderly transition and buyout of one owner in the event of death, disability, dispute and so on.</p>
<p>For a new entity, the office tries to make it an educational experience. Here is the formation process his website lays out, step by step.</p>{FROM_SITE()}
<div class="ctas" style="margin-top:22px">{req_btn('brick','Ask about forming a company','Corporations, Partnerships &amp; LLCs')}</div></div>
<ol class="binder" aria-label="The 14-step formation process">{fm}</ol></div></section>
<section class="sec dark grain" id="sale"><div class="outline" aria-hidden="true" style="left:-3vw;top:30px">Closing</div><div class="wrap"><div class="head"><span class="kick">Purchase or sale of a business</span><h2 class="split">Eight steps to the closing table.</h2>
<p class="lead">Buyers and sellers of businesses and professional practices (doctors, dentists, veterinarians and more), from the simplest “mom and pop” business up to automobile dealerships. For many people it is the largest and most complicated transaction of their life.</p></div>
<div class="sale"><span class="rail" aria-hidden="true"><i></i></span>{sale}</div>
<div class="two" style="margin-top:60px"><div class="dq"><h3>If you are the Seller</h3><blockquote>“At the end of the transaction, you would like to be assured that you will ultimately receive the full cash value of your business, and without continuing liability to the person(s) now attempting to run your former business.”</blockquote></div>
<div class="dq"><h3>If you are the Buyer</h3><blockquote>“At the end of the transaction, you would like to be assured that you have received everything that you paid for, without any surprises, and without any liability for whatever the former owner might have done in the past.”</blockquote></div></div>
<p class="note">“This is an overly simplified explanation of a complex process.” Steps summarized from his website.</p></div></section>
<section class="sec" id="franchise"><div class="wrap two"><div class="prose"><span class="kick">Franchises</span><h2 class="split">Before you sign the franchise papers.</h2>
<p>The franchise practice is generally divided into two areas. First, advising people who are considering buying an existing franchise location, or investing in a new franchise offered by the franchise parent. Typically this means reviewing the “Uniform Offering Circular” (sometimes called the “UFOC” or the “FTC Disclosures”) that the franchise parent is required by law to provide, a long, thick document his site says can be thicker than the Orange Park phonebook.</p>
<p>Second, continuing advice, assistance and problem solving for current franchise clients.</p>{FROM_SITE()}</div>
<div><p class="kick">Three measuring sticks</p><div class="rulers"><div class="ruler" style="--d:0"><span>Replicability</span><em>i</em></div><div class="ruler" style="--d:1"><span>Public Domain</span><em>ii</em></div><div class="ruler" style="--d:2"><span>Brand Awareness</span><em>iii</em></div></div>
<p class="note">The three basic tenets his site uses to separate the good from the bad franchise opportunities.</p>
<div class="ctas" style="margin-top:18px">{req_btn('pine','Ask about a franchise review','Franchises')}</div></div></div></section>
{cta_band('Talk through your deal')}'''
    return page('business.html','Business Law: LLCs, Business Sales & Franchises | David A. King, Orange Park FL','Forming corporations, partnerships and LLCs, buy/sell agreements, the purchase or sale of businesses and professional practices, and franchise reviews in Orange Park, FL.',body)
