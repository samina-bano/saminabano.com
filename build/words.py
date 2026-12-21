"""The words of saminabano.com that are fixed in the pages. The lists that grow, the stories, the figures and the yearly chart are kept in the editor."""

LABEL = 'Public policy entrepreneur'

STATE = 'When a promise to the poor is broken, I stand with the poor. I fight. Then I stay and help fix what broke.'

BELIEF = 'I believe the people who live with a rule should have a say in changing it.'

FIELDS = 'Public policy, from draft to doorstep'

POLICY = [{'k': 'education',
  'field': 'Education',
  't': 'A seat in school',
  'law': 'Right to Education Act, 2009, Section {{12(1)(c)}}',
  'paper': 'One seat in four in private schools is kept for children from poor and disadvantaged families. The state pays.',
  'ground': 'In 2014 Uttar Pradesh had about six lakh such seats. 54 children were in them.',
  'changed': 'In 2015 we stood behind families in court. Then we worked with the state government on the rules, an online application and a lottery. A parent can now '
             'apply from a phone.',
  'fig': '1.23 million',
  'figl': 'children admitted to private schools, free'},
 {'k': 'work',
  'field': 'Livelihoods',
  't': 'A first pay cheque',
  'law': 'Apprentices Act, 1961, and the national apprenticeship scheme',
  'paper': 'A young person can train with an employer and be paid a stipend while learning.',
  'ground': 'A young woman finishes her course and registers on the portal. She has a number. She has no employer, no contract and no start date.',
  'changed': 'Since 2020 we have worked with state governments and employers on every step between that number and a first stipend.',
  'fig': '500,000+',
  'figl': 'young people in apprenticeships'},
 {'k': 'ai',
  'field': 'Public services and AI',
  't': 'An office that comes to your phone',
  'law': 'Public services, moved online',
  'paper': 'Anyone can apply for a public scheme from anywhere, on a government portal.',
  'ground': 'A first-time applicant can send a voice note. A portal and a long form defeat him.',
  'changed': 'We built Chatur, an AI agent on WhatsApp that does the steps with the citizen, in their own language and with their consent. In April 2026 the Government '
             'of Maharashtra adopted it as MahaChatur.',
  'fig': 'One state',
  'figl': 'has adopted it as its own: Maharashtra, April 2026'}]

PIC = {'education': {'img': 'grads',
               'alt': 'Samina Bano seated in a green sari, surrounded by nine smiling students in school uniforms, several making victory signs',
               'cap': '28 April 2023. With students at the graduation of the first batch admitted under the clause.',
               'pos': '50% 28%',
               'ar': '5/4.2'},
 'ai': {'img': 'iti',
        'alt': 'A classroom seen from the back: trainees in grey uniforms at their desks, one with a hand raised, a presenter standing at the front',
        'cap': 'A MahaChatur session at the Government ITI, Bhandara.',
        'pos': '50% 60%',
        'ar': '16/9.4'},
 'work': {'img': 'apprentice',
          'alt': 'A young apprentice at a shop counter, one hand on a keyboard, looking at the camera',
          'cap': 'An apprentice at work, Prayagraj.',
          'pos': '50% 18%',
          'ar': '5/5.4'}}

SHORT = {'education': 'One seat in four in private schools, kept for children who cannot pay.',
 'work': 'Train with an employer. Be paid while you learn.',
 'ai': 'Apply for a public scheme from anywhere, on a portal.'}

ASK = {'education': 'If a family could not afford the fees in Class I, why would it afford them in Class IX?',
 'work': 'We can count one more employer on the portal. How many young people turned up for work, and did their first stipend reach them?',
 'ai': 'A family has a smartphone. Who takes it to work every morning? Now send a one-time password to the person at home.'}

SRC = {'education': [('The Supreme Court’s record of 7 December 2015', 'https://api.sci.gov.in/jonew/courtnic/rop/2015/31046/rop_410423.pdf'),
               ('Parliament’s count, in the record below', '#record')],
 'work': [('A field report from Maharashtra, RightWalk, May 2025',
           'https://rightwalk.org/blogs/from-inactive-to-impactful-how-we-are-reviving-apprenticeships-across-maharashtra/')],
 'ai': [('IIM Bangalore on the MahaChatur launch, April 2026', 'https://www.iimb.ac.in/node/13799'), ('The launch, on video', 'https://youtu.be/AUUulNPRsBU')]}

CHAT = [('c', 'Send me a photo of your ID card. I will fill in your profile.'),
 ('u', 'Photo sent.'),
 ('u', 'Electrician job, 15,000 or more, Latur district.'),
 ('c', 'I found openings that match. Shall I apply for you?'),
 ('u', 'Yes.'),
 ('c', 'Applied. Ask me any time to see your applications.')]

NEXT = {'t': 'A referral is easy to count.',
 'p': ['Child health is the next field. With the Government of Gujarat, RightWalk has begun work on the national programme that screens children and refers them for '
       'care.',
       'A child is screened at school. A health worker makes a referral. A parent now has to work out which hospital, which day and how to get there. Did the child get '
       'the care?'],
 'go': 'RightWalk on child health',
 'url': 'https://rightwalk.org/health/'}

CHATUR = {'d': 'An AI agent on WhatsApp that does the steps, not only answers the questions.',
 'p': ['It began as a chatbot that answered questions. Then students asked: can it do it for me? So we built that.',
       'A young person looking for an apprenticeship can now register, search and apply by chatting on WhatsApp. In April 2026 the Government of Maharashtra adopted it '
       'as MahaChatur.'],
 'link': ('Watch the launch', 'https://youtu.be/AUUulNPRsBU')}

REEL = [('portrait', 'Samina Bano, a studio portrait', 'Portrait', '50% 14%'),
 ('mic', 'Samina Bano speaking into a hand-held microphone outdoors, one hand open as she makes a point', 'IIM Bangalore, 2023', '40% 18%'),
 ('stage45', 'Samina Bano speaking on a stage lit in purple', '100x Summit Day, LSE, 20 November 2024', '46% 30%'),
 ('courtyard45', 'Samina Bano reading papers with schoolchildren while their parents look on', 'With schoolchildren and their parents, Lucknow', '74% 92%')]

JOURNEY = [{'k': 'From',
  't': 'A village where girls were not sent to school.',
  's': 'An orthodox family in India’s poorest state. My father’s air force job took us out, and put me in a classroom.',
  'alt': 'A line drawing: a few village houses and a tree at sunrise, a small plane overhead, and a girl in pink walking out along a path with a slate in her hand',
  'wide': True,
  'svg': True},
 {'k': 'Age ten',
  't': 'The microphone.',
  's': 'I was left out of the dances. So I took the debates.',
  'img': 'mic10',
  'alt': 'Samina Bano as a schoolgirl of about ten, in uniform, speaking into a stage microphone',
  'pos': '50% 12%'},
 {'k': '2005',
  't': 'Engineer.',
  's': 'Computer science at College of Engineering Pune. Then chip design at Texas Instruments.',
  'img': 'eng20',
  'alt': 'Samina Bano at twenty, in glasses and a white top, just before leaving for her first job',
  'pos': '50% 16%'},
 {'k': '2010',
  't': 'MBA, IIM Bangalore.',
  's': 'Then strategy consulting at a leading firm in the US.',
  'img': 'conv',
  'alt': 'Samina Bano in a convocation robe receiving her degree',
  'pos': '28% 40%'},
 {'k': 'Then',
  't': 'Home.',
  's': 'I came back to work on the education of poor children. I had decided that at school.',
  'img': 'steps',
  'alt': 'A young Samina Bano sitting on stone steps in a coat, looking away from the camera',
  'pos': '50% 30%'},
 {'k': '2015',
  't': 'The Supreme Court.',
  's': 'Thirteen children walk into the biggest school in town.',
  'img': 'thanks',
  'alt': 'Families and small children standing in a row holding hand-written thank-you signs',
  'pos': '50% 60%'},
 {'k': '2023',
  't': 'Oxford, and back to Bangalore.',
  's': 'Chevening Gurukul Fellow at the University of Oxford. Distinguished Alumna, IIM Bangalore.',
  'img': 'award',
  'alt': 'Samina Bano receiving a framed certificate on a lawn',
  'pos': '50% 40%'},
 {'k': 'Today',
  't': 'Three fields. Five states.',
  's': 'School admissions, apprenticeships and public services through AI. The five states are home to one in three Indians.',
  'img': 'panel',
  'alt': 'Samina Bano on a panel with Professor Sir Julian Le Grand and Amod Kumar, under a banner that reads Policy in Action: From Westminster to New Delhi',
  'pos': '50% 0%',
  'wide': True}]

VILLAGE = ('<svg viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false">\n'
 '<g fill="none" stroke="#d4c5a2" stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round">\n'
 '<path class="ln" style="--i:0" pathLength="1" d="M0 182H400"/>\n'
 '<path class="ln" style="--i:1" pathLength="1" d="M287 182a31 31 0 0 1 62 0"/>\n'
 '<path class="ln" style="--i:2" pathLength="1" d="M318 139v-9M286 152l-7-6M350 152l7-6M272 174l-9-3M364 174l9-3"/>\n'
 '<g fill="#0a0a0c">\n'
 '<path class="ln" style="--i:2" pathLength="1" d="M30 182V159H66V182"/>\n'
 '<path class="ln" style="--i:2" pathLength="1" d="M23 161L48 141L73 161"/>\n'
 '<path class="ln" style="--i:3" pathLength="1" d="M150 182V156H189V182"/>\n'
 '<path class="ln" style="--i:3" pathLength="1" d="M143 158L169.500 137L196 158"/>\n'
 '<path class="ln" style="--i:4" pathLength="1" d="M78 182V146H141V182"/>\n'
 '<path class="ln" style="--i:4" pathLength="1" d="M69 149L109.500 117L150 149"/>\n'
 '</g>\n'
 '<path class="ln" style="--i:5" pathLength="1" d="M101 182V159H118V182"/>\n'
 '<path class="ln" style="--i:5" pathLength="1" d="M125 156h8v8h-8z"/>\n'
 '<path class="ln" style="--i:5" pathLength="1" d="M86 141l8-6M98 137l8-6M113 131l8 6M125 137l8 6"/>\n'
 '<path class="ln" style="--i:6" pathLength="1" d="M222 182V150M222 163l-9-9M222 157l9-9"/>\n'
 '<path class="ln" style="--i:6" pathLength="1" d="M199 139c-6-19 11-34 26-28c13-12 33 0 27 17c11 11-3 25-16 21c-8 9-31 7-37-10z"/>\n'
 '<path class="ln" style="--i:7" pathLength="1" d="M101 184C97 216 170 222 216 243S332 290 400 301"/>\n'
 '<path class="ln" style="--i:7" pathLength="1" d="M118 184C123 207 200 213 250 233S352 262 400 268"/>\n'
 '<path class="ln" style="--i:8" pathLength="1" opacity=".55" d="M18 214h28M56 232h36M22 254h44M96 272h40M300 206h30M336 222h44M20 196h20"/>\n'
 '<path class="ln" style="--i:9" pathLength="1" opacity=".8" d="M268 62q5-6 10 0q5-6 10 0M296 48q4-5 8 0q4-5 8 0"/>\n'
 '</g>\n'
 '<g class="fl" stroke-linecap="round" stroke-linejoin="round">\n'
 '<path d="M40 80L132 58" fill="none" stroke="#d4c5a2" stroke-width="1" stroke-dasharray="1.5 6" opacity=".7"/>\n'
 '<path d="M136 57l17-4.500l-6 6.500zM146 53l-8-8M145 56l-2 9" fill="none" stroke="#f3e7c6" stroke-width="1.2"/>\n'
 '</g>\n'
 '<g class="fl girl" stroke-linecap="round" stroke-linejoin="round">\n'
 '<path d="M256.500 208q-7 4-7.500 13" fill="none" stroke="#f3e7c6" stroke-width="1.6"/>\n'
 '<circle cx="262" cy="206" r="5.600" fill="#f3e7c6"/>\n'
 '<path d="M262 212.500c-3 0-5 2-6 5l-5 19.500h22l-5-19.500c-1-3-3-5-6-5z" fill="#ee4d92"/>\n'
 '<path d="M258 237v9.500M266.500 237l2.500 9" fill="none" stroke="#f3e7c6" stroke-width="1.7"/>\n'
 '<path d="M265 219l8 5" fill="none" stroke="#f3e7c6" stroke-width="1.6"/>\n'
 '<path d="M271.500 220.500l8 2.200l-2.600 9.400l-8-2.200z" fill="#0a0a0c" stroke="#f3e7c6" stroke-width="1.2"/>\n'
 '</g>\n'
 '</svg>')

CASE_LEDE = 'The law gave a poor child a seat in the biggest school in town. The school said no.'

CASE = ['In April 2015 the district education officer sent 31 children from poor families to the biggest private school in Lucknow, under the Right to Education Act. The '
 'school went to court to keep them out.',
 'The families went to court too, in their own names. We stood behind them.',
 'On 6 August the High Court told the school to admit the 13 children who lived within a kilometre. The school appealed twice.',
 'On 28 September the Supreme Court told the school to admit the 13 children at once. They walked in the next day.',
 'It was not a calm year. I faced threats to my life, legal threats and physical attacks.',
 'It was an interim order. The case is still before the Supreme Court. Those children are teenagers now.']

LAST = 'That is the last step. It is where I work.'

STEPS = [('6 April', '31 children are sent to the school.'),
 ('6 August', 'The High Court says admit 13.'),
 ('10 September', "The school's appeal fails."),
 ('28 September', 'The Supreme Court: admit the 13 at once.'),
 ('29 September', 'Thirteen children walk in.'),
 ('7 December', 'The school tells the Court all 13 are admitted.'),
 ('Today', 'The case is still before the Supreme Court.')]

ARC = 'I work across the full arc of a policy: shaping it, fixing the process that carries it, and making it deliver.'

METHOD_A = 'Walk beside,'

METHOD_B = 'stand upright.'

METHOD_P = 'I work beside government and I keep my own voice. When government is not building, I oppose. When it starts building, I help it build.'

WORK = [('Stand', 'I start with the people the promise was made to. In court, the families were the petitioners. We stood behind them.'),
 ('Fight', 'A right on paper is a promise. When it is broken, I fight for it, in court if I have to.'),
 ('Stay', 'Winning is the start. I stay and help government build the system that delivers, until it runs without me.')]

FAWCETT_ALT = 'Samina Bano standing beside the statue of Millicent Fawcett in Parliament Square, London'

WHYGOV = ['When I volunteered with the government, I travelled from district to district, visiting schools and hospitals.',
 'I could spend a lifetime building an organisation and reach a fraction of those places. Government systems already reach the last village.',
 'So I keep coming back to one question. When our team leaves, what will still work for the next family that walks in?']

SAID = [{'t': 'This is certainly a national mission.', 'src': 'Supreme Court of India, 28 April 2026, on admitting poor children to private schools'},
 {'t': 'under the exemplary leadership of Samina', 'src': 'Anil Swarup, former Secretary, School Education, Government of India. Millennium Post, 21 October 2020'},
 {'t': 'in recognition of her Contribution to Society and Thought Leadership', 'src': 'IIM Bangalore, Distinguished Alumni Award, 12 June 2023'},
 {'t': 'Targeted policy advocacy and implementation to activate India’s welfare schemes', 'src': 'Mulago Foundation, on what I do. Rainer Arnhold Fellows, 2023'}]

IANS = 'https://www.lokmattimes.com/national/rte-admissions-in-up-touch-a-new-high'

SUBS = [('The last step', 'Why a promise made in law fails before it reaches a poor family, and how to work with government to fix it.'),
 ('AI and poverty', 'Who owns the machines that will create the wealth, and who they are built for.')]

KINDS = [('all', 'All'), ('writing', 'Writing'), ('research', 'Research'), ('talks', 'Talks'), ('interviews', 'Interviews'), ('podcasts', 'Podcasts')]

CON_FOR = 'Donors and partners. Editors, producers and event hosts.'

CON_SUB = "RightWalk Foundation's programmes and reports are at rightwalk.org."

BIO = ('Samina Bano is a public policy entrepreneur and the founder and CEO of RightWalk Foundation. She works with governments and communities in India to make laws deliver '
 'for the families they were written for, in school admissions, paid apprenticeships and public services. An engineer and a former strategy consultant, she is a '
 'Distinguished Alumna of IIM Bangalore and was a Chevening Gurukul Fellow at the University of Oxford. In 2015 she won school seats for poor children in India’s '
 'Supreme Court. She writes and speaks on public policy, social justice and the future of work.')

LI = 'https://www.linkedin.com/in/samina-bano-rightwalk/'

SOCIAL = [('LinkedIn', 'https://www.linkedin.com/in/samina-bano-rightwalk/'),
 ('X', 'https://x.com/saminabano'),
 ('Instagram', 'https://www.instagram.com/samina.rte/'),
 ('Facebook', 'https://www.facebook.com/samina.bano')]
