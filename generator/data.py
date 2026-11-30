"""All facts, each sourced in ../notes.md. Nothing here is invented."""
NAME='David A. King, Attorney at Law'; SHORT='David A. King'
ATTY='David A. King'
PHONE='(904) 269-6699'; TEL='tel:+19042696699'; FAX='(904) 269-6622'
EMAIL='davidking7@att.net'   # Florida Bar directory + Clay County Bar member page
STREET='1416 Kingsley Avenue'; CITY='Orange Park'; REGION='FL'; ZIP='32073'
ADDR=f'{STREET}, {CITY}, {REGION} {ZIP}'
LAT,LNG=30.1648697,-81.7246346
CID='4928753249740987310'
GBP=f'https://www.google.com/maps?cid={CID}'
MAP_EMBED=f'https://maps.google.com/maps?cid={CID}&z=16&output=embed'
DIRS=f'https://www.google.com/maps/dir/?api=1&destination=David+A.+King,+1416+Kingsley+Ave,+Orange+Park,+FL+32073'
OLD_SITE='http://www.davidkingattorney.com/'
BAR_NO='343005'
BAR_URL='https://www.floridabar.org/directories/find-mbr/?lName=King&fName=David&sdx=N&eligible=N&deceased=N&city=Orange%20Park&pageNumber=1&pageSize=10'
CLAYBAR_URL='https://claycountybarassociation.org/members/david-a-king/'
RATING=4.9; NREV=16
HOURS=[('Monday','9:00 AM','5:00 PM'),('Tuesday','9:00 AM','5:00 PM'),('Wednesday','9:00 AM','5:00 PM'),('Thursday','9:00 AM','5:00 PM'),('Friday','9:00 AM','5:00 PM'),('Saturday',None,None),('Sunday',None,None)]
HOURS_JS={1:[540,1020],2:[540,1020],3:[540,1020],4:[540,1020],5:[540,1020]}
ACCESS=['Wheelchair-accessible entrance','Wheelchair-accessible parking lot','Wheelchair-accessible restroom']
DISCLAIMER='The hiring of a lawyer is an important decision that should not be based solely on advertisements. Before you decide, ask us to send you free, written information about our qualifications and experience.'
NOTADVICE='This website is general information, not legal or tax advice. Contacting the office through this site does not create an attorney-client relationship, so please don’t send confidential details until you have spoken with the attorney.'
AREAS=[
 ('estate-planning.html#wills','Wills, Trusts & Estate Planning','Simple and complex wills, trusts, gifting and advance directives, planned face to face with the attorney.'),
 ('business.html#entities','Corporations, Partnerships & LLCs','Forming a new entity, minutes, ownership changes, buy/sell agreements and fictitious name filings.'),
 ('business.html#sale','Purchase or Sale of a Business','Buyers and sellers of businesses and professional practices, from letter of intent to closing.'),
 ('real-estate.html#commercial','Commercial Real Estate','Contracts, closings, deeds, notes and mortgages, easements, title searches and title insurance.'),
 ('real-estate.html#exchange','Tax Deferred (1031) Exchanges','Exchange trust agreements and acting as qualified intermediary and trustee.'),
 ('business.html#franchise','Franchises','Reviewing franchise disclosure documents and advising existing franchisees.'),
]
REVIEWS=[  # verbatim from Google (via logged-out Maps; older ones via lawfirmlookup/904biz mirrors of the same Google reviews)
 dict(name='Pamela Haubrich',stars=5,age='7 months ago',text='We have known Dave King for over 20 years. He & his staff are very organized & extremely knowledgeable. So nice to have an attorney who is never too busy to answer your questions when you call. We highly recommend him.'),
 dict(name='Patricia Weyandt',stars=5,age='Dec 2025',text='David King is an outstanding estate attorney. He’s incredibly knowledgeable, professional, and patient, and he guided us through every step with clarity and kindness. I’m truly grateful for his help and highly recommend him to anyone needing estate planning support.'),
 dict(name='Diantha Henry',stars=5,age='Aug 2023',text='Mr King did our wills. He was very nice and very professional. It was a very quick painless process. He is very knowledgeable about what needs to be done to avoid probate taxes. If we had done a will online I don\'t think everything would have been addressed. I feel confident everything has been taking care of correctly .'),
 dict(name='Michael Burke',stars=5,age='Jan 2020',text='David King have been our legal council in commercial real estate / estate planning / and LLC formations for over 9 years. David ALWAYS has time for us - questions / direction - takes the time to explain the why something is the way it is and the data to support the decision. Organized and extremely professional. His staff works hard to keep the bar high and always delivers. He will not let you down.'),
]
COMPLEX=['Potential liability for Federal Estate Tax','Blended families (multiple marriages and multiple sets of children)','Minor children to be cared for in the event of the untimely demise of both parents','Minor children or minor grandchildren to be made beneficiaries','Multiple pieces of real estate in states other than Florida','A family business to be passed down to the next generation where the next generation is already working in the business','A desire to set up a scholarship fund for children or grandchildren','Children with “special needs”, either physical or mental or both']
TRUSTS=[
 ('Revocable Living Trust','The primary purpose of this type of trust is the minimization or avoidance of subjecting your assets to the probate process after your death. A Revocable Living Trust is helpful if you own real estate in states other than Florida because it will avoid your heirs having to do ancillary probates in each state where you own real estate. Further, a Revocable Living Trust is helpful as you get older and start to lose your ability to handle your affairs by yourself.','Contrary to what you may see or hear in advertisements, Revocable Living Trusts are not the best answer for everyone.'),
 ('Children’s Trust','We frequently refer to these by their slang name of “Kiddie Trust”. The purpose of this type of trust is to plan ahead in the unfortunate event that your minor children lose both of their parents. The trustee (of your choosing) will marshall all of the parents’ assets and then invest those assets in order to provide for the long term care of the children.','The trustee will be instructed to plan for and provide for the post high school education and/or professional training for the children.'),
 ('Insurance Trust','Insurance trusts are a vehicle designed to remove the value of your life insurance from your estate when your goal is to minimize or eliminate your liability for the Federal Estate Tax.',''),
 ('Special Needs Trust','The purpose of this type of trust is to provide for the special care and education of a child or an adult who faces unique physical or mental challenges. It is designed not to jeopardize his or her access to any public benefits that are available to persons with such challenges.',''),
 ('Pet Trust','The purpose of this type of trust is to provide for the custody, care and control of the “family pet animals” that have been purchased, given to, or adopted by, the family.',''),
 ('Scholarship Trust','Designed to provide college, professional or technical training and education for children or grandchildren. They can be created by parents or by grandparents.','They can be designed to provide: tuition only · tuition and books · tuition and books and room and board.'),
]
FORMATION=['At our initial office conference (typically one hour plus) we will gather information and explain all of the details.',
'Discuss the type of entity that would be most appropriate for your business: corporation, partnership, or limited liability company, and the pros and cons of each.',
'Research your potential name choices to look for businesses with conflicting names.',
'Draft your Articles of Incorporation or Articles of Organization and file them with the Florida Secretary of State.',
'Draft your Bylaws or your Operating Agreement (as appropriate) to fit your specific needs.',
'Print your Stock Certificates in house, without relying on outside sources.',
'Procure a Federal Employer Identification Number from the IRS.',
'Procure a Florida Sales Tax Number from the Florida Department of Revenue, if needed.',
'Register your new company with the Florida Reemployment System.',
'Corporations: discuss “S” vs “C” with you and your accountant, and file the “S” Corporation Election if appropriate.',
'LLCs: discuss taxation options (partnership, corporation, or “disregarded entity”) and file the Entity Classification Election.',
'Construction-related businesses: Workers Compensation Exemptions included at no extra charge.',
'Fictitious Name Filing and publication of the required notice, if you operate under another name.',
'Your “organizational meeting”: officers or managers elected, and every document reviewed, explained and signed. Typically 1 to 1½ hours.']
SALE=[('First office conference','Collect all of the details of the proposed transaction known to date, discern what still needs to be uncovered or agreed, and discuss strategy and options.'),
('Confidentiality Agreement','If appropriate, signed by both parties to protect personal, financial and business information disclosed during the process.'),
('Due diligence','The Seller provides tax returns and financial statements; the Buyer’s accountant reviews the actual books and records on site.'),
('Letter of Intent','Short, no more than two pages. It shows whether the two parties are close enough on the major issues to proceed.'),
('Purchase and Sale Agreement','Frequently twenty to thirty pages, or more. This critical document contains all of the details of the transaction.'),
('Financing','With a signed Purchase and Sale Agreement in hand, the Buyer applies to financial institutions.'),
('The “to do” list','Everything to be counted, inventoried, searched, verified, prorated or paid off, while the Closing documents are drafted from a 63-item checklist.'),
('The Closing','The documents are executed, money changes hands, and the Seller turns over possession to the Buyer.')]
CRE=['We represent Sellers of commercial real estate.','We represent Buyers of commercial real estate.','We perform commercial real estate Closings.','We draft Purchase and Sale Agreements.','We review Purchase and Sale Agreements drafted by others.','We represent private lenders in commercial transactions.','We prepare each and every type of Deed.','We draft and prepare commercial promissory notes and commercial mortgages, and the corollary documentation.','We draft and prepare all types of Easements.','We perform real estate title searches as well as UCC, Judgment, Lien and Federal Tax Lien searches at the County and State level.']
COMMUNITY=[('1975','Bachelor of Science, Business Administration, The Ohio State University, cum laude'),
('1981','Juris Doctor, Florida State University'),
('1986','Opened his practice in Orange Park, after relocating from his hometown of Dayton, Ohio'),
('1987–2005','Legal Counsel, Clay County Chamber of Commerce (again 2011–2013)'),
('1989–1990','President, Clay County Bar Association (again in 2011)'),
('1991–1992','Legal Counsel, Clay County Association of Realtors'),
('1994–2001','Board of Trustees, Orange Park Medical Center (again from 2011, as listed on his site)'),
('1997','HB 153, which he researched and drafted, becomes law: F.S. 201.02(7)'),
('2001','HB 791, which he authored, becomes law'),
('2015–2016','Director, Clay County Chamber of Commerce (also 1987–1994)')]
