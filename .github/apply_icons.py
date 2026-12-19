import json, re, os
FB='https://www.facebook.com/profile.php?id=61597525721813'
OSM='https://www.openstreetmap.org/node/14503931959'
BL='https://www.businesslist.co.ke/company/150457/tulia-hospital'
LAT,LON=0.3474236,37.5819982
BASE='https://tuliahospital.co.ke/'
HID=BASE+'#hospital'
KEY='3eb3a0d6989eb3deaeab2932c8d090bf'
if os.path.exists('icons.json'):
    os.remove('icons.json')
rd=lambda f: open(f, encoding='utf-8').read()
def wr(f,s): open(f,'w',encoding='utf-8').write(s)
WEEK=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
hospital={
 "@type":["Hospital","MedicalOrganization"],"@id":HID,
 "name":"Tulia Hospital","alternateName":"Tulia Hospital Isiolo",
 "description":"Tulia Hospital is a licensed private hospital in Isiolo Township, Isiolo County, Kenya, located off the A2 Isiolo\u2013Moyale Highway. It provides 24-hour accident and emergency care, outpatient (OPD) consultation, maternity, maternal and child health (MCH), laboratory and pharmacy services.",
 "url":BASE,
 "logo":{"@type":"ImageObject","@id":BASE+"#logo","url":BASE+"logo-512.png","contentUrl":BASE+"logo-512.png","width":512,"height":512,"caption":"Tulia Hospital"},
 "image":{"@id":BASE+"#logo"},
 "telephone":"+254208787977","email":"info@tuliahospital.co.ke",
 "address":{"@type":"PostalAddress","streetAddress":"Off A2 Isiolo\u2013Moyale Highway, Isiolo Township","postOfficeBoxNumber":"318","addressLocality":"Isiolo","addressRegion":"Isiolo County","postalCode":"60300","addressCountry":"KE"},
 "geo":{"@type":"GeoCoordinates","latitude":LAT,"longitude":LON},
 "hasMap":OSM,
 "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":WEEK,"opens":"00:00","closes":"23:59"}],
 "contactPoint":[{"@type":"ContactPoint","contactType":"emergency","telephone":"+254208787977","areaServed":"KE","hoursAvailable":{"@type":"OpeningHoursSpecification","dayOfWeek":WEEK,"opens":"00:00","closes":"23:59"}},
                 {"@type":"ContactPoint","contactType":"customer service","email":"info@tuliahospital.co.ke","telephone":"+254208787977","areaServed":"KE"}],
 "medicalSpecialty":["Emergency","PrimaryCare","Obstetric","Midwifery","Pediatric","LaboratoryScience","PharmacySpecialty"],
 "isAcceptingNewPatients":True,
 "paymentAccepted":"Cash, M-Pesa, Bank transfer, SHA (Social Health Authority), Kenyan corporate and private medical insurance",
 "currenciesAccepted":"KES",
 "areaServed":[{"@type":"City","name":"Isiolo"},{"@type":"AdministrativeArea","name":"Isiolo County"},{"@type":"Country","name":"Kenya"}],
 "foundingDate":"2019",
 "numberOfEmployees":{"@type":"QuantitativeValue","minValue":51,"maxValue":100},
 "sameAs":[FB,OSM,BL]
}
website={"@type":"WebSite","@id":BASE+"#website","url":BASE,"name":"Tulia Hospital","alternateName":["Tulia Hospital Isiolo","Tulia Hospital Kenya"],"publisher":{"@id":HID},"inLanguage":"en-KE"}
faqs=[
("Where is Tulia Hospital located?","Tulia Hospital is located off the A2 Isiolo\u2013Moyale Highway in Isiolo Township, Isiolo County, Kenya. Our postal address is P.O. Box 318-60300, Isiolo."),
("Is Tulia Hospital open 24 hours?","Yes. Our casualty (Accident &amp; Emergency) department is open 24 hours a day, 7 days a week, including weekends and public holidays. Outpatient clinics run Monday to Friday 8:00am\u20136:00pm, Saturday 8:00am\u20134:00pm, and Sunday and public holidays 9:00am\u20131:00pm."),
("How do I contact Tulia Hospital?","Call 020 878 7977 (also our 24-hour emergency line) or email info@tuliahospital.co.ke. Walk-in patients are welcome."),
("What services does Tulia Hospital offer?","Tulia Hospital offers 24-hour accident and emergency care, outpatient (OPD) consultation for adults and children, maternity services (antenatal clinics, delivery and postnatal care), maternal and child health (MCH) including immunisation, an in-house laboratory and a pharmacy."),
("Does Tulia Hospital accept SHA and insurance?","Yes. Tulia Hospital accepts SHA (Social Health Authority), Kenyan corporate and private medical insurance schemes, M-Pesa, bank transfer and cash. International (overseas) insurance is not accepted."),
("Is Tulia Hospital a public or private hospital?","Tulia Hospital is a licensed private hospital serving Isiolo Town, Isiolo County and travellers along the A2 Isiolo\u2013Moyale Highway."),
]
def strip(s): return re.sub(r'&amp;','&',re.sub(r'<[^>]+>','',s))
faqpage={"@type":"FAQPage","@id":BASE+"#faq","isPartOf":{"@id":BASE+"#website"},"about":{"@id":HID},
 "mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":strip(a)}} for q,a in faqs]}
def ld(obj): return '<script type="application/ld+json">'+json.dumps(obj,ensure_ascii=False,separators=(',',':'))+'</script>'
CDN='<link rel="stylesheet" href="https://cdnjs'
fb_li='<li><i class="fa-brands fa-facebook-f"></i><a href="'+FB+'" target="_blank" rel="noopener">Tulia Hospital on Facebook</a></li>'
phone_li_re=re.compile(r'(<li><i class="fa-solid fa-phone"></i><span>Emergency: <a href="tel:\+254208787977">020 878 7977</a></span></li>)')
def common(s):
    if 'fa-facebook-f"></i><a href' not in s:
        s=phone_li_re.sub(lambda m: m.group(1)+'\n'+fb_li,s,1)
    return s
def set_ld(s,obj):
    s=re.sub(r'<script type="application/ld\+json">.*?</script>\n','',s,flags=re.S)
    return s.replace(CDN, ld(obj)+'\n'+CDN,1)
# index
s=rd('index.html')
desc="Tulia Hospital is a private hospital in Isiolo Township, Isiolo County, Kenya, off the A2 Isiolo\u2013Moyale Highway. 24-hour emergency, outpatient, maternity, laboratory and pharmacy. SHA and Kenyan insurance accepted."
s=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="'+desc+'">',s)
s=re.sub(r'<meta property="og:description" content="[^"]*">','<meta property="og:description" content="'+desc+'">',s)
s=set_ld(s,{"@context":"https://schema.org","@graph":[hospital,website,faqpage]})
if 'id="faq"' not in s:
    faq_html='<section class="section" id="faq"><div class="container">\n<div class="section-title"><h2>Frequently Asked Questions</h2><div class="line"></div><p>Quick answers about Tulia Hospital, Isiolo.</p></div>\n<div class="faq">\n'+'\n'.join('<div class="faq-item"><h3>'+q+'</h3><p>'+a+'</p></div>' for q,a in faqs)+'\n</div>\n</div></section>\n'
    s=s.replace('<footer class="site-footer">',faq_html+'<footer class="site-footer">',1)
wr('index.html',common(s))
# about
s=rd('about.html')
s=s.replace('<p>Tulia Hospital is a private hospital located off the A2 Isiolo\u2013Moyale Highway in Isiolo Township, Isiolo County.</p>','<p>Tulia Hospital is a licensed private hospital located off the A2 Isiolo\u2013Moyale Highway in Isiolo Township, Isiolo County, Kenya. The hospital has served Isiolo since 2019.</p>')
s=set_ld(s,{"@context":"https://schema.org","@graph":[{"@type":"AboutPage","@id":BASE+"about.html#webpage","url":BASE+"about.html","name":"About Us | Tulia Hospital","isPartOf":{"@id":BASE+"#website"},"about":{"@id":HID},"mainEntity":{"@id":HID}},hospital]})
wr('about.html',common(s))
# contact
s=rd('contact.html')
s=s.replace('href="https://www.google.com/maps/search/?api=1&amp;query=Isiolo+Township+Kenya"','href="https://www.google.com/maps/search/?api=1&amp;query=%s,%s"'%(LAT,LON))
if 'OpenStreetMap</a></div>' not in s:
    s=s.replace('>View on Google Maps</a></div>','>View on Google Maps</a> <a class="btn btn-outline" href="'+OSM+'" target="_blank" rel="noopener">OpenStreetMap</a></div>',1)
s=set_ld(s,{"@context":"https://schema.org","@graph":[{"@type":"ContactPage","@id":BASE+"contact.html#webpage","url":BASE+"contact.html","name":"Contact Us | Tulia Hospital","isPartOf":{"@id":BASE+"#website"},"about":{"@id":HID},"mainEntity":{"@id":HID}},hospital]})
wr('contact.html',common(s))
for f,name in [('services.html','Our Services | Tulia Hospital'),('patients.html','Patients & Visitors | Tulia Hospital'),('404.html',None)]:
    s=common(rd(f))
    if name:
        s=set_ld(s,{"@context":"https://schema.org","@type":"WebPage","url":BASE+f,"name":name,"isPartOf":{"@type":"WebSite","@id":BASE+"#website","url":BASE,"name":"Tulia Hospital"},"about":{"@type":"Hospital","@id":HID,"name":"Tulia Hospital","url":BASE}})
    wr(f,s)
s=rd('assets/js/main.js')
s=s.replace('https://maps.google.com/maps?q=Isiolo%2C%20Kenya&z=14&output=embed','https://maps.google.com/maps?q=%s,%s&z=16&output=embed'%(LAT,LON))
wr('assets/js/main.js',s)
s=rd('assets/css/style.css')
if '.faq{' not in s:
    s=s.rstrip('\n')+'.faq{display:grid;grid-template-columns:1fr 1fr;gap:20px}.faq-item{background:#fff;border:1px solid var(--border);border-left:3px solid var(--accent);padding:20px 22px}.faq-item h3{font-size:16px;margin:0 0 8px}.faq-item p{font-size:14px;color:#555;margin:0}@media(max-width:767px){.faq{grid-template-columns:1fr}}\n'
    wr('assets/css/style.css',s)
urls=['','about.html','services.html','patients.html','contact.html']
wr('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('<url><loc>%s%s</loc><lastmod>2026-12-19</lastmod></url>\n'%(BASE,u) for u in urls)+'</urlset>\n')
wr(KEY+'.txt',KEY)
wr('llms.txt',"""# Tulia Hospital

> Tulia Hospital is a licensed private hospital in Isiolo Township, Isiolo County, Kenya, located off the A2 Isiolo\u2013Moyale Highway (P.O. Box 318-60300, Isiolo). Open 24 hours for accident and emergency care.

- Phone (24-hour emergency line): +254 20 878 7977 (020 878 7977)
- Email: info@tuliahospital.co.ke
- Website: https://tuliahospital.co.ke
- Facebook: %s
- Map (OpenStreetMap): %s
- Coordinates: %s, %s

## Services
- 24-hour Accident & Emergency (casualty)
- Outpatient (OPD) consultation for adults and children
- Maternity: antenatal clinics, delivery, postnatal care
- Maternal and Child Health (MCH): immunisation, growth monitoring, nutrition
- Laboratory (most routine results same day)
- Pharmacy

## Payment
SHA (Social Health Authority), Kenyan corporate and private medical insurance, M-Pesa, bank transfer and cash. International (overseas) insurance is not accepted.

## Pages
- [Home](%s)
- [About Us](%sabout.html)
- [Services](%sservices.html)
- [Patients & Visitors](%spatients.html)
- [Contact Us](%scontact.html)
""" % (FB,OSM,LAT,LON,BASE,BASE,BASE,BASE,BASE))
print('done')
