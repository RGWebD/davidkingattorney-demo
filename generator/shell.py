from common import *
def org_ld():
    return {"@type":["LegalService","LocalBusiness"],"@id":BASE+"#office","name":NAME,"alternateName":SHORT,"url":BASE,
     "image":BASE+"assets/og-image.jpg","logo":BASE+"assets/icon-512.png","telephone":"+1-904-269-6699","faxNumber":"+1-904-269-6622","email":EMAIL,
     "address":{"@type":"PostalAddress","streetAddress":STREET,"addressLocality":CITY,"addressRegion":REGION,"postalCode":ZIP,"addressCountry":"US"},
     "geo":{"@type":"GeoCoordinates","latitude":LAT,"longitude":LNG},"hasMap":GBP,
     "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"09:00","closes":"17:00"}],
     "areaServed":[{"@type":"City","name":"Orange Park"},{"@type":"AdministrativeArea","name":"Clay County, Florida"}],
     "knowsAbout":[a[1] for a in AREAS],
     "founder":{"@id":BASE+"about.html#david-king"},"employee":{"@id":BASE+"about.html#david-king"},
     "sameAs":[GBP,OLD_SITE,CLAYBAR_URL],
     "amenityFeature":[{"@type":"LocationFeatureSpecification","name":a,"value":True} for a in ACCESS],
     "aggregateRating":{"@type":"AggregateRating","ratingValue":RATING,"reviewCount":NREV,"bestRating":5},
     "review":[{"@type":"Review","author":{"@type":"Person","name":r['name']},"reviewRating":{"@type":"Rating","ratingValue":r['stars'],"bestRating":5},"reviewBody":r['text'],"publisher":{"@type":"Organization","name":"Google"}} for r in REVIEWS]}
def person_ld():
    return {"@type":"Person","@id":BASE+"about.html#david-king","name":"David A. King","jobTitle":"Attorney at Law","worksFor":{"@id":BASE+"#office"},
     "alumniOf":[{"@type":"CollegeOrUniversity","name":"Florida State University"},{"@type":"CollegeOrUniversity","name":"The Ohio State University"}],
     "image":BASE+"assets/img/david-king.webp","telephone":"+1-904-269-6699","address":{"@type":"PostalAddress","streetAddress":STREET,"addressLocality":CITY,"addressRegion":REGION,"postalCode":ZIP},
     "memberOf":[{"@type":"Organization","name":"The Florida Bar","url":BAR_URL},{"@type":"Organization","name":"Clay County Bar Association","url":CLAYBAR_URL}]}
def crumbs_ld(name,file):
    it=[{"@type":"ListItem","position":1,"name":"Home","item":BASE}]
    if file!='index.html': it.append({"@type":"ListItem","position":2,"name":name,"item":BASE+file})
    return {"@type":"BreadcrumbList","itemListElement":it}
def head(title,desc,file,extra_ld=()):
    url=BASE+('' if file=='index.html' else file)
    ld={"@context":"https://schema.org","@graph":[org_ld(),crumbs_ld(title.split(' | ')[0],file)]+list(extra_ld)}
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta name="robots" content="noindex">
<link rel="canonical" href="{url}"><meta name="theme-color" content="#14302A">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}assets/og-image.jpg"><meta property="og:site_name" content="{e(NAME)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{BASE}assets/og-image.jpg">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="favicon.ico" sizes="48x48"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preload" href="assets/fonts/gloock.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="assets/fonts/franklin-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/styles.css">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script></head>'''
def header(file):
    links=''.join(f'<a href="{h}"{" aria-current=\"page\"" if h==file else ""}>{t}</a>' for h,t in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a><div class="prog" aria-hidden="true"></div>
<header class="hdr"><div class="wrap"><a class="logo" href="index.html" aria-label="{e(NAME)}, home"><img src="assets/logo-h-light-on-dark.svg" alt="{e(NAME)}" width="300" height="59"></a>
<nav class="nav" aria-label="Main">{links}</nav>{call_btn('hbtn',PHONE)}
<button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="mnav"><span></span><span></span><span></span></button></div></header>
<nav class="mnav" id="mnav" aria-label="Mobile">{links}<div class="ctas">{call_btn('',None,'')}{req_btn('ghost')}</div></nav>'''
def footer():
    pages=''.join(f'<li><a href="{h}">{t}</a></li>' for h,t in NAV)
    hrs=''.join(f'<li><span>{d[:3]}</span><span>{o+"–"+c if o else "Closed"}</span></li>' for d,o,c in HOURS)
    return f'''<footer class="foot"><div class="wrap"><div class="fg">
<div><a class="logo" href="index.html"><img src="assets/logo-h-light-on-dark.svg" alt="{e(NAME)}" width="300" height="59" loading="lazy"></a>
<p>Business and estate planning law for small and medium size businesses and for families, on Kingsley Avenue in the Town of Orange Park.</p>{gbp_link('Find us on Google')}</div>
<div><h4>Pages</h4><ul>{pages}</ul></div>
<div><h4>Office</h4><ul><li>{STREET}<br>{CITY}, {REGION} {ZIP}</li><li><a href="{TEL}">{PHONE}</a></li><li>Fax {FAX}</li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{GBP}" target="_blank" rel="noopener">See our Google reviews</a></li></ul></div>
<div><h4>Hours</h4><ul class="hrs">{hrs}</ul><p class="note">Evening appointments are available upon request.</p></div></div>
<div class="disc"><p>{DISCLAIMER}</p><p>{NOTADVICE}</p><p>Responsible attorney: David A. King, Florida Bar #{BAR_NO}, {ADDR}.</p>
<p class="credit">© 2026 {e(NAME)} · Design preview by RGWebD · Not the official website · <a href="{OLD_SITE}" target="_blank" rel="noopener">Current site</a></p></div></div></footer>
<aside class="demo" aria-label="Design preview notice"><a href="https://github.com/RGWebD" target="_blank" rel="noopener">Design preview by RGWebD</a><button type="button" aria-label="Hide preview notice">×</button></aside>
<div class="mbar">{call_btn('',"Call",'')}{req_btn('ghost','Request a call')}</div>
<script>window.DK_HOURS={json.dumps(HOURS_JS)};window.DK_EMAIL="{EMAIL}";</script><script src="assets/script.js" defer></script></body></html>'''
def phero(file,kick,title,lead,media,crumb,outline='',ctas=None):
    c=ctas if ctas is not None else f'<div class="ctas">{call_btn()}{req_btn("ghost")}</div>'
    o=f'<div class="outline" aria-hidden="true">{outline}</div>' if outline else ''
    return f'''<section class="phero grain">{o}<div class="wrap"><div><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><span aria-current="page">{crumb}</span></nav>
<span class="kick lt">{kick}</span><h1 class="split">{title}</h1><p class="lead">{lead}</p>{c}</div><div>{media}</div></div></section>'''
def cta_band(title='Call the office',lead=None):
    lead=lead or 'When you call, a person answers, not a machine. Monday through Friday, 9 AM to 5 PM, with evening appointments available upon request.'
    return f'''<section class="cta"><div class="wrap"><span class="kick lt">{title}</span><br><a class="eng" href="{TEL}">{PHONE}</a><p>{lead}</p><div class="ctas">{call_btn('xl')}{req_btn('ghost xl')}</div></div></section>'''
def page(file,title,desc,body,extra_ld=(),intro=''):
    return head(title,desc,file,extra_ld)+'<body>'+intro+header(file)+'<main id="main">'+body+'</main>'+footer()
