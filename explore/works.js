/* Katalog Explore. Nové dílo = nový řádek nahoru do WORKS. */

const THEMES={midlife:['the second half of life','second half of life'],inner:['Jung and the inner life','inner life'],yoga:['yoga and meditation','yoga and meditation'],myth:['myth and symbol','myth and symbol'],together:['how we live together','living together'],attention:['attention and beauty','attention and beauty']};
const FORMS={story:['a story','Story'],essay:['an essay','Essay'],visual:['a visual essay','Visual essay'],short:['a short text','Short text'],video:['a video','Video'],practice:['a practice','Practice'],photo:['a photograph','Photograph']};
const WORKS=[
{id:'symbol',form:"essay",t:"The Symbol Joins, the Devil Divides",s:"We can explain the smallest detail and still miss the whole.",th:["myth", "inner"],min:4,pos:"50% 50%",alt:"Two golden birds facing each other on a dark panel split by a crack",img:"symbol",url:"texts/symbol/",date:"2026-12-29"},
{id:'lizard',form:"visual",t:"The Lizard in the Fire",s:"A father warned his son that he would die if he lay down beside a girl. And he was right.",th:["myth", "together"],min:2,pos:"50% 50%",alt:"Watercolour. Two lizards on pale vellum",img:"lizard",url:"texts/lizard/",date:"2026-12-29"},
{id:'four-oclock',form:"short",t:"At Four O’Clock the Jackets Came Off",s:"In Australia I saw for the first time that work can matter without being the centre of your life.",th:["midlife"],min:1,pos:"30% 60%",alt:"A surfboard leaning against a driftwood log on an empty beach, waves behind it",img:"four-oclock",url:"texts/four-oclock/",date:"2026-12-29"},
{id:'jung-stones',form:"short",t:"Jung and the Stones",s:"When Jung didn’t know how to go on, he went out after lunch and built things out of stones.",th:["inner", "midlife"],min:2,pos:"50% 50%",alt:"A river in the jungle running between large moss-covered stones",img:"jung-stones",url:"texts/jung-stones/",date:"2026-12-29"},
{id:'when-play',form:"short",t:"When Will We Start to Play?",s:"Two engravings by William Blake and a question for this evening.",th:["attention"],min:1,pos:"50% 40%",alt:"Detail of an engraving. A lute, a harp and wind instruments hang in the tree above Job and his wife",img:"when-play",url:"texts/when-play/",date:"2026-12-29",label:"A curator’s note"},
{id:'seven-days',form:"visual",t:"Seven Days of Silence",s:"What Job’s friends were able to do before they spoke.",th:["together", "myth"],min:2,pos:"50% 45%",alt:"Engraving. Job raises his arms to the sky while his wife and friends crouch on the ground beside him, heads bowed",img:"seven-days",url:"texts/seven-days/",date:"2026-12-29"},
{id:'blaming-job',form:"essay",t:"Why We Look for Fault in the One Who Suffers",s:"When I explain to someone why misfortune has struck them, I am often mainly reassuring myself.",th:["together", "inner"],min:6,pos:"50% 45%",alt:"Engraving. Three friends point with outstretched arms at the kneeling Job, his wife kneeling beside him",img:"blaming-job",url:"texts/blaming-job/",date:"2026-12-29"},
{id:'disobey',form:"essay",t:"When Should We Disobey Our Parents?",s:"The first step into a life of our own often makes us feel like traitors.",th:["together", "midlife"],min:4,pos:"50% 50%",alt:"Painting. A path leads through an open wooden gate, past a dead tree",img:"disobey",url:"texts/disobey/",date:"2026-12-29"},
{id:'father',form:"essay",t:"The Father We Did Not Get",s:"The men I looked up to disappointed me in the end. Then I understood why.",th:["together", "inner"],min:3,pos:"50% 50%",alt:"Black and white photograph of an open palm with deep lines",img:"father",url:"texts/father/",date:"2026-12-29"},
{id:'grandfather',form:"short",t:"The Grandfather and the Ocean",s:"A family had a fifteen-year-old boy’s hair cut against his will. His grandfather understood at once and took him to the ocean.",th:["together"],min:1,pos:"50% 70%",alt:"The ocean after sunset, a few small figures and a dog at the water’s edge",img:"grandfather",url:"texts/grandfather/",date:"2026-12-29"},
{id:'strength',form:"essay",t:"What Does a Man Do with His Strength?",s:"On a bus, a stranger kicked my seat and swore at me. My son was asleep beside me.",th:["together"],min:3,pos:"50% 50%",alt:"Black and white photograph. A seated man rests his forearms on his knees, hands loosely folded",img:"strength",url:"texts/strength/",date:"2026-12-29"},
{id:'ganesha',form:"essay",t:"Why Does Ganesha Have an Elephant’s Head?",s:"A story about a boy who guarded a door and did exactly as he was told.",th:["myth", "yoga"],min:3,pos:"50% 50%",alt:"An elephant’s eye close up, dark wrinkled skin in golden light",img:"ganesha",url:"texts/ganesha/",date:"2026-12-29"},
{id:'bowl-of-rice',form:"visual",t:"A Bowl of Rice",s:"The god of wealth invited a guest to dinner whom nobody could fill.",th:["myth", "yoga"],min:2,pos:"50% 60%",alt:"A heap of gold coins in a ray of light",img:"bowl-of-rice",url:"texts/bowl-of-rice/",date:"2026-12-29"},
{id:'boundary-wall',form:"short",t:"A Boundary or a Wall?",s:"What do you guard behind your threshold, where nobody may enter?",th:["inner", "together"],min:1,pos:"50% 50%",alt:"A garden path leads to an open white gate, flowers in bloom all around",img:"boundary-wall",url:"texts/boundary-wall/",date:"2026-12-29"},
{id:'what-you-leave',form:"essay",t:"What Will You Leave Behind Besides Money?",s:"I plant trees whose fruit I will never eat. I think about what will still be here when I’m gone, and I don’t mean property.",th:["midlife", "together"],min:2,pos:"50% 55%",alt:"A red heliconia against dark green leaves",img:"what-you-leave",url:"texts/what-you-leave/",date:"2026-12-31"},
{id:'school',form:"essay",t:"It Is Not the School’s Job to Bring Up My Children",s:"Most parents, I was told, would like school to teach children obedience. I don’t think that is its job at all.",th:["together"],min:2,pos:"50% 30%",alt:"Watercolour. A young teacher stands at a blackboard with geometric shapes drawn on it",img:"school",url:"texts/school/",date:"2026-12-31"},
{id:'room-for-children',form:"essay",t:"Why Is There No Room in Our Lives for Children?",s:"Many couples would like to have children, but year after year they put it off. First because of work, then because of a flat and money. I ask how it is possible that our lives have no room left for children.",th:["together"],min:2,pos:"50% 45%",alt:"A painting. Two small children playing with buckets in the sand by the sea",img:"room-for-children",url:"texts/room-for-children/",date:"2026-12-31"},
{id:'who-will-you-be',form:"essay",t:"Who Will You Be When AI Does Your Job?",s:"When we talk about artificial intelligence, we worry mainly about our pay. But people who lose their job often also lose what they have identified with all their lives.",th:["midlife", "inner"],min:2,pos:"50% 30%",alt:"Daniel Paulus sitting on a terrace, looking to one side",img:"who-will-you-be",url:"texts/who-will-you-be/",date:"2026-12-31"},
{id:'leaves',form:'photo',t:'Up Close',q:'“Nature will bear the closest inspection. She invites us to lay our eye level with her smallest leaf…”',by:'Henry David Thoreau',s:'Costa Rica, December 2026',th:['attention'],min:1,img:'pattern-1',alt:'A palm frond, narrow leaflets branching evenly from its spine',date:'2026-12-24',set:[['pattern-2','A green leaf, smaller veins branching from the midrib'],['pattern-3','A dark leaf with red veins, close up'],['pattern-4','A green leaf with a dense net of yellow veins and dark spots']]},
{id:'green-knight',form:'story',t:'The Green Knight',s:'Gawain makes two promises and can keep only one of them.',th:['myth','inner'],min:12,img:'knight',pos:'50% 20%',url:'green-knight/',size:'big',date:'2026-12-23'},
{id:'christmas',form:'essay',t:'Christmas and the Birth of Light',s:'What an icon of the Nativity can tell us at the darkest time of the year.',th:['myth'],min:10,img:'nativity',pos:'60% 42%',url:'essays/christmas-and-the-birth-of-light/',size:'tall',date:'2026-12-19'},
{id:'good',form:'short',t:'The Good You Do When Nobody Is Watching',th:['together','attention'],min:1,date:'2026-12-18',tone:'dark',text:['A young bird had fallen into a pipe. I got it out. I still don’t know if it lived.','I did everything I could, but not so that anyone would see it.','Being seen and doing something in order to be seen are not the same thing.','What good would you still do if no one ever found out?']},
{id:'birds',form:'short',t:'It Took Me Five Years to Hear Her',th:['attention'],min:1,date:'2026-12-12',img:'hummingbird',pos:'20% 30%',size:'tall',text:['Years ago, a woman told me that I should pay attention to the birds around me. I told her that birds had never particularly interested me.','She spoke of them as the souls of our ancestors and said it was important to establish a connection with them.','I listened to the recording of that conversation again five years later. Only then did I really hear what she had said.','Today, I plant flowers in our garden in Costa Rica because I know the hummingbirds will come. Sometimes Kristýna is in the middle of telling me something and I interrupt her: ‘Look at that bird!’','‘You’re not listening to me at all,’ she says.','For a moment, nothing else exists for me.','I still have to make a conscious effort to notice the beauty around me, rather than seeing only what is wrong.']},
{id:'one-inner-world',tm:1,form:'story',t:'Different Languages, One Inner World',s:'Depth psychology and the Vedic tradition, laid side by side. Where the translation works, and exactly where it fails.',th:['inner','yoga'],min:8,img:'notebooks',url:'https://story.danielpaulus.net/one-inner-world/',size:'wide'},
{id:'hope',form:'photo',t:'Hope',s:'Costa Rica, December 2026',th:['attention'],min:1,img:'bird',pos:'40% 45%',date:'2026-12-23'},
{id:'no-opinion',form:'essay',t:'Having No Opinion Is Not a Sign of Spiritual Maturity',s:'Why perspective does not mean indifference, and why a boundary is not an attack.',th:['together'],min:7,img:'square',url:'essays/having-no-opinion-is-not-a-sign-of/',date:'2026-10-06'},
{id:'responsibility',form:'short',t:'You Cannot Meditate Your Way Out of Responsibility',th:['yoga'],min:1,date:'2026-12-04',tone:'gold',text:['Practice isn’t just ten quiet minutes a day. It happens when someone criticises you, when you are tired and say something you would never normally say, or when all you want is to win the argument.','The moment you catch it, you have almost won.','Nobody can do this work for you. No healer or method can do it in your place.','Does your practice end when you get up from the cushion?']},
{id:'crisis',tm:1,form:'essay',t:'Crisis, Persona and the Second Half of Life',s:'Why a crisis can mark the beginning of a different task in life.',th:['midlife','inner'],min:8,img:'profile',pos:'50% 25%',url:'essays/crisis-persona-and-the-second-half/',size:'tall',date:'2026-09-14'},
{id:'unlived',form:'essay',t:'The Unlived Life',s:'On midlife, the failure of optimisation, and the question that replaces ‘what do I want?’',th:['midlife','inner'],min:7,img:'water',url:'essays/the-unlived-life/',video:'nu1i5546qWQ',vmin:13,date:'2026-05-14'},
{id:'clouds',form:'photo',t:'Above the Clouds',s:'Costa Rica, 2026',th:['attention'],min:1,img:'clouds',size:'wide',date:'2026-12-10'},
{id:'shadow-work',form:'video',t:'Shadow Work as Jung Meant It',s:'Four common mistakes, and what Jung did instead.',th:['inner'],min:17,img:'shadow',pos:'30% 80%',yt:'r2UKJiX3dY8'},
{id:'complex',form:'short',t:'The Complex Has You',th:['inner','myth'],min:1,date:'2026-11-26',tone:'red',text:['You don’t have a complex. The complex has you.','It is easy to say you have the Ring. In Tolkien’s story it is the other way round: the Ring has you, and everything begins to serve it.','Not every strong emotion means a complex is at work. What deserves attention is the disproportion: a reaction far bigger than the situation.','Which reaction do you keep repeating, even after you thought you understood it?']},
{id:'jung-yoga',form:'essay',t:'Where Jung Was Wrong About Yoga',s:'Jung spent decades admiring yoga and warning against it. He was right to do both, and wrong about why.',th:['inner','yoga'],min:8,img:'hands',url:'essays/where-jung-was-wrong-about-yoga/',video:'iFX27m4g1D0',vmin:18,date:'2026-04-28'},
{id:'direction',tm:1,form:'essay',t:'The Direction We Forgot',s:'Why the modern West kept growing wider and forgot that it could also grow upwards.',th:['midlife','myth'],min:9,img:'lake',url:'essays/the-direction-we-forgot/',video:'859aUaXCb8Y',vmin:20,size:'tall',date:'2026-06-18'},
{id:'hamsa',tm:1,form:'practice',t:'Ham-Sa Meditation',s:'A guided breath meditation.',th:['yoga'],min:13,img:'coil',yt:'xK4SPt1Wnx4'},
{id:'foundation',form:'essay',t:'The Foundation You Try to Skip',s:'Why the drives at the base of the inner life cannot be transcended, only owned.',th:['inner','yoga'],min:8,img:'steps',url:'essays/the-foundation-you-try-to-skip/',video:'ZmdQ2keO874',vmin:16,date:'2026-07-10'},
{id:'story-mistook',form:'short',t:'The Story You Mistook for Yourself',th:['inner'],min:1,date:'2026-11-20',tone:'paper',text:['At school I was told I would never learn a foreign language. I believed it so completely that it became part of who I thought I was.','Years later, working for an international company, I found the limit had never been real.','The stories we accept about ourselves are harder to see than the roles we play for others. And not only the harsh ones: I am the kind one, I am the one who always helps.','Which judgement from your past have you mistaken for who you are?']},
{id:'dog',form:'photo',t:'On the Beach',s:'Costa Rica, December 2025',th:['attention'],min:1,img:'dog',pos:'50% 95%',size:'tall',date:'2025-12-20'},
{id:'body-scan',form:'practice',t:'Guided Body Scan',s:'Five minutes of attention to the body.',th:['yoga'],min:5,img:'straw',yt:'LQWfsc0XEdE'},
{id:'abracadabra',form:'essay',t:'Abracadabra: When Words Stop Serving Truth',s:'A quarrel about taxes led me back to an older question: what happens when words stop describing what we see?',th:['together'],min:9,img:'circle',url:'essays/abracadabra-when-words-stop-serving/',date:'2026-08-09'},
{id:'om',tm:1,form:'practice',t:'Centring and Om',s:'Under three minutes, to settle before you meditate.',th:['yoga'],min:3,img:'chladni',yt:'TW_57qbQmxs'},
{id:'heliconia',form:'photo',t:'For the Hummingbirds',s:'Costa Rica, 2026',th:['attention'],min:1,img:'heliconia',size:'tall',date:'2026-11-15'},
{id:'what-is-yoga',tm:1,form:'video',t:'What Is Yoga?',s:'The first episode.',th:['yoga'],min:17,img:'palms',yt:'VbD9DDANkRo'},
{id:'diversity',form:'essay',t:'Diversity Is Not a Value in Itself',s:'Diversity can enrich a society. But it cannot replace what holds a society together.',th:['together'],min:6,img:'prague',url:'essays/diversity-is-not-a-value-in-itself/',date:'2026-09-06'},
{id:'beyond-asana',form:'video',t:'Yoga Beyond Asana',s:'A full-length lecture.',th:['yoga'],min:81,img:'walk',pos:'50% 45%',yt:'HFJdsHwlmeg'}
];
/* Aktuální kolekce (Green Knight a Hope jsou přímo v index.html): [dílo, šířka z 12] */
const COLLECTION=[['christmas',7],['good',5]];
/* Výběr po řádcích, každý řádek dává dohromady 12 */
const ROWS=[
[["symbol", 4], ["lizard", 4], ["four-oclock", 4]],
[["jung-stones", 5], ["blaming-job", 7]],
[['leaves',8],['responsibility',4]],
[["ganesha", 7], ["grandfather", 5]],
[['one-inner-world',7],['jung-yoga',5]],
[["father", 5], ["bowl-of-rice", 7]],
[['shadow-work',7],['complex',5]],
[["strength", 7], ["disobey", 5]],
[['unlived',5],['direction',7]],
[["seven-days", 4], ["boundary-wall", 4], ["when-play", 4]],
[['clouds',8],['story-mistook',4]],
[['crisis',5],['no-opinion',7]],
[['birds',5],['foundation',7]],
[['hamsa',4],['body-scan',4],['om',4]],
[['abracadabra',4],['heliconia',4],['dog',4]],
[['diversity',4],['what-is-yoga',4],['beyond-asana',4]]
];
/* Hlavní kolekce na úvodní stránce se střídá sama po 14 dnech v tomto pořadí, od 1. 12. do 6. 1. jsou vždy Vánoce.
   [složka kolekce, hlavní text, [další dva s šířkou z 12]] Barvu, název a větu si stránka bere z dlaždice kolekce. */
const ROTATION=[
['what-does-it-mean-to-live-well','blaming-job',[['four-oclock',7],['when-play',5]]],
['the-symbolic-life','ganesha',[['symbol',7],['bowl-of-rice',5]]],
['the-second-half-of-life','unlived',[['jung-stones',5],['direction',7]]],
['becoming-a-man','disobey',[['father',5],['strength',7]]],
['the-art-of-ordinary-life','birds',[['heliconia',5],['responsibility',7]]],
['how-to-live-together-when-we-disagree','no-opinion',[['abracadabra',7],['diversity',5]]]
];
/* Nová kolekce může mít přednost: ['složka','2027-03-31'], jinak null */
const PIN=null;
/* Práce s datem v budoucnu se na stránce objeví sama až v ten den. */
const den=d=>new Date(d.getTime()-d.getTimezoneOffset()*6e4).toISOString().slice(0,10);
const DNES=den(new Date());
for(let i=WORKS.length;i--;)if(WORKS[i].date>DNES)WORKS.splice(i,1);
const PATHS=[
{q:'What used to work has stopped working',img:'assets/profile.webp',pos:'50% 22%',ids:['crisis','unlived','direction']},
{q:'I know Jung and I know yoga, but I can’t connect them',img:'assets/chladni.webp',pos:'50% 50%',ids:['one-inner-world','jung-yoga','foundation']},
{q:'My principles are starting to cost me',img:'green-knight/assets/odjezd.webp',pos:'50% 40%',ids:['green-knight','no-opinion','good']}
];
