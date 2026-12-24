/* Katalog Explore. Nové dílo = nový řádek nahoru do WORKS. */

const THEMES={midlife:['the second half of life','second half of life'],inner:['Jung and the inner life','inner life'],yoga:['yoga and meditation','yoga and meditation'],myth:['myth and symbol','myth and symbol'],together:['how we live together','living together'],attention:['attention and beauty','attention and beauty']};
const FORMS={story:['a story','Story'],essay:['an essay','Essay'],short:['a short text','Short text'],video:['a video','Video'],practice:['a practice','Practice'],photo:['a photograph','Photograph']};
const WORKS=[
{id:'leaves',form:'photo',t:'Up Close',q:'“Nature will bear the closest inspection. She invites us to lay our eye level with her smallest leaf…”',by:'Henry David Thoreau',s:'Costa Rica, December 2026',th:['attention'],min:1,img:'pattern-1',alt:'A palm frond, narrow leaflets branching evenly from its spine',date:'2026-12-24',set:[['pattern-2','A green leaf, smaller veins branching from the midrib'],['pattern-3','A dark leaf with red veins, close up'],['pattern-4','A green leaf with a dense net of yellow veins and dark spots']]},
{id:'water-to-wine',form:'story',t:'Before the Water Turns to Wine',s:'What happened once Christmas was over? On time, effort and grace.',th:['myth','midlife'],min:6,img:'dawn',pos:'75% 80%',url:'water-to-wine/index.html',date:'2027-01-01'},
{id:'green-knight',form:'story',t:'The Green Knight',s:'Gawain makes two promises and can keep only one of them.',th:['myth','inner'],min:12,img:'knight',pos:'50% 20%',url:'green-knight/index.html',size:'big',date:'2026-12-23'},
{id:'christmas',form:'essay',t:'Christmas and the Birth of Light',s:'What an icon of the Nativity can tell us at the darkest time of the year.',th:['myth'],min:10,img:'nativity',pos:'60% 42%',url:'essays/christmas-and-the-birth-of-light/index.html',size:'tall',date:'2026-12-19'},
{id:'good',form:'short',t:'The Good You Do When Nobody Is Watching',th:['together','attention'],min:1,date:'2026-12-18',tone:'dark',text:['A young bird had fallen into a pipe. I got it out. I still don’t know if it lived.','I did everything I could, but not so that anyone would see it.','Being seen and doing something in order to be seen are not the same thing.','What good would you still do if no one ever found out?']},
{id:'birds',form:'short',t:'It Took Me Five Years to Hear Her',th:['attention'],min:1,date:'2026-12-12',img:'hummingbird',pos:'20% 30%',size:'tall',text:['Years ago, a woman told me that I should pay attention to the birds around me. I told her that birds had never particularly interested me.','She spoke of them as the souls of our ancestors and said it was important to establish a connection with them.','I listened to the recording of that conversation again five years later. Only then did I really hear what she had said.','Today, I plant flowers in our garden in Costa Rica because I know the hummingbirds will come. Sometimes Kristýna is in the middle of telling me something and I interrupt her: ‘Look at that bird!’','‘You’re not listening to me at all,’ she says.','For a moment, nothing else exists for me.','I still have to make a conscious effort to notice the beauty around me, rather than seeing only what is wrong.']},
{id:'one-inner-world',tm:1,form:'story',t:'Different Languages, One Inner World',s:'Depth psychology and the Vedic tradition, laid side by side. Where the translation works, and exactly where it fails.',th:['inner','yoga'],min:8,img:'notebooks',url:'https://story.danielpaulus.net/one-inner-world/',size:'wide'},
{id:'hope',form:'photo',t:'Hope',s:'Costa Rica, December 2026',th:['attention'],min:1,img:'bird',pos:'40% 45%',date:'2026-12-23'},
{id:'no-opinion',form:'essay',t:'Having No Opinion Is Not a Sign of Spiritual Maturity',s:'Why perspective does not mean indifference, and why a boundary is not an attack.',th:['together'],min:7,img:'square',url:'essays/having-no-opinion-is-not-a-sign-of/index.html',date:'2026-10-06'},
{id:'responsibility',form:'short',t:'You Cannot Meditate Your Way Out of Responsibility',th:['yoga'],min:1,date:'2026-12-04',tone:'gold',text:['Practice isn’t just ten quiet minutes a day. It happens when someone criticises you, when you are tired and say something you would never normally say, or when all you want is to win the argument.','The moment you catch it, you have almost won.','Nobody can do this work for you. No healer or method can do it in your place.','Does your practice end when you get up from the cushion?']},
{id:'crisis',tm:1,form:'essay',t:'Crisis, Persona and the Second Half of Life',s:'Why a crisis can mark the beginning of a different task in life.',th:['midlife','inner'],min:8,img:'profile',pos:'50% 25%',url:'essays/crisis-persona-and-the-second-half/index.html',size:'tall',date:'2026-09-14'},
{id:'unlived',form:'essay',t:'The Unlived Life',s:'On midlife, the failure of optimisation, and the question that replaces ‘what do I want?’',th:['midlife','inner'],min:7,img:'water',url:'essays/the-unlived-life/index.html',video:'nu1i5546qWQ',vmin:13,date:'2026-05-14'},
{id:'clouds',form:'photo',t:'Above the Clouds',s:'Costa Rica, 2026',th:['attention'],min:1,img:'clouds',size:'wide',date:'2026-12-10'},
{id:'shadow-work',form:'video',t:'Shadow Work as Jung Meant It',s:'Four common mistakes, and what Jung did instead.',th:['inner'],min:17,img:'shadow',pos:'30% 80%',yt:'r2UKJiX3dY8'},
{id:'complex',form:'short',t:'The Complex Has You',th:['inner','myth'],min:1,date:'2026-11-26',tone:'red',text:['You don’t have a complex. The complex has you.','It is easy to say you have the Ring. In Tolkien’s story it is the other way round: the Ring has you, and everything begins to serve it.','Not every strong emotion means a complex is at work. What deserves attention is the disproportion: a reaction far bigger than the situation.','Which reaction do you keep repeating, even after you thought you understood it?']},
{id:'jung-yoga',form:'essay',t:'Where Jung Was Wrong About Yoga',s:'Jung spent decades admiring yoga and warning against it. He was right to do both, and wrong about why.',th:['inner','yoga'],min:8,img:'hands',url:'essays/where-jung-was-wrong-about-yoga/index.html',video:'iFX27m4g1D0',vmin:18,date:'2026-04-28'},
{id:'direction',tm:1,form:'essay',t:'The Direction We Forgot',s:'Why the modern West kept growing wider and forgot that it could also grow upwards.',th:['midlife','myth'],min:9,img:'lake',url:'essays/the-direction-we-forgot/index.html',video:'859aUaXCb8Y',vmin:20,size:'tall',date:'2026-06-18'},
{id:'hamsa',tm:1,form:'practice',t:'Ham-Sa Meditation',s:'A guided breath meditation.',th:['yoga'],min:13,img:'coil',yt:'xK4SPt1Wnx4'},
{id:'foundation',form:'essay',t:'The Foundation You Try to Skip',s:'Why the drives at the base of the inner life cannot be transcended, only owned.',th:['inner','yoga'],min:8,img:'steps',url:'essays/the-foundation-you-try-to-skip/index.html',video:'ZmdQ2keO874',vmin:16,date:'2026-07-10'},
{id:'story-mistook',form:'short',t:'The Story You Mistook for Yourself',th:['inner'],min:1,date:'2026-11-20',tone:'paper',text:['At school I was told I would never learn a foreign language. I believed it so completely that it became part of who I thought I was.','Years later, working for an international company, I found the limit had never been real.','The stories we accept about ourselves are harder to see than the roles we play for others. And not only the harsh ones: I am the kind one, I am the one who always helps.','Which judgement from your past have you mistaken for who you are?']},
{id:'dog',form:'photo',t:'On the Beach',s:'Costa Rica, December 2025',th:['attention'],min:1,img:'dog',pos:'50% 95%',size:'tall',date:'2025-12-20'},
{id:'body-scan',form:'practice',t:'Guided Body Scan',s:'Five minutes of attention to the body.',th:['yoga'],min:5,img:'straw',yt:'LQWfsc0XEdE'},
{id:'abracadabra',form:'essay',t:'Abracadabra: When Words Stop Serving Truth',s:'A quarrel about taxes led me back to an older question: what happens when words stop describing what we see?',th:['together'],min:9,img:'circle',url:'essays/abracadabra-when-words-stop-serving/index.html',date:'2026-08-09'},
{id:'om',tm:1,form:'practice',t:'Centring and Om',s:'Under three minutes, to settle before you meditate.',th:['yoga'],min:3,img:'chladni',yt:'TW_57qbQmxs'},
{id:'heliconia',form:'photo',t:'For the Hummingbirds',s:'Costa Rica, 2026',th:['attention'],min:1,img:'heliconia',size:'tall',date:'2026-11-15'},
{id:'what-is-yoga',tm:1,form:'video',t:'What Is Yoga?',s:'The first episode.',th:['yoga'],min:17,img:'palms',yt:'VbD9DDANkRo'},
{id:'diversity',form:'essay',t:'Diversity Is Not a Value in Itself',s:'Diversity can enrich a society. But it cannot replace what holds a society together.',th:['together'],min:6,img:'prague',url:'essays/diversity-is-not-a-value-in-itself/index.html',date:'2026-09-06'},
{id:'beyond-asana',form:'video',t:'Yoga Beyond Asana',s:'A full-length lecture.',th:['yoga'],min:81,img:'walk',pos:'50% 45%',yt:'HFJdsHwlmeg'}
];
/* Aktuální kolekce (Green Knight a Hope jsou přímo v index.html): [dílo, šířka z 12] */
const COLLECTION=[['water-to-wine',5],['christmas',4],['good',3]];
/* Výběr po řádcích, každý řádek dává dohromady 12 */
const ROWS=[
[['leaves',8],['responsibility',4]],
[['one-inner-world',7],['jung-yoga',5]],
[['shadow-work',7],['complex',5]],
[['unlived',5],['direction',7]],
[['clouds',8],['story-mistook',4]],
[['crisis',5],['no-opinion',7]],
[['birds',5],['foundation',7]],
[['hamsa',4],['body-scan',4],['om',4]],
[['abracadabra',4],['heliconia',4],['dog',4]],
[['diversity',4],['what-is-yoga',4],['beyond-asana',4]]
];
const PATHS=[
{q:'What used to work has stopped working',img:'assets/profile.webp',pos:'50% 22%',ids:['crisis','unlived','direction']},
{q:'I know Jung and I know yoga, but I can’t connect them',img:'assets/chladni.webp',pos:'50% 50%',ids:['one-inner-world','jung-yoga','foundation']},
{q:'My principles are starting to cost me',img:'green-knight/assets/odjezd.webp',pos:'50% 40%',ids:['green-knight','no-opinion','good']}
];
