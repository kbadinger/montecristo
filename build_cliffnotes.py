#!/usr/bin/env python3
"""Build a printable 'Cliff Notes' HTML for The Count of Monte Cristo.

Cast data is read from /tmp/chapters.json (extracted from index.html).
Chapter summaries are written below. Render to PDF with headless Chrome.
"""
import json, html, pathlib

CHAPTERS = json.loads(pathlib.Path("/tmp/chapters.json").read_text())

# One short summary per chapter (1-3 sentences), written from the source notes
# and the novel's plot. Catch-up oriented: what actually happens.
SUMMARY = {
1:"In 1815 the merchant ship Pharaon returns to Marseilles under its young first mate, Edmond Dantès, who took command after the captain died at sea. The owner, Morrel, is so impressed he intends to make the 19-year-old his new captain. But the ship's jealous accountant, Danglars, resents Edmond's rise, and notes that the ship made an unscheduled stop at Elba — where the exiled Napoleon is held.",
2:"Edmond goes straight to his aging father, who has nearly starved while quietly paying off a debt so his son wouldn't worry. The reunion is tender, but the neighbor Caderousse — a tailor who pretends friendship — drops by and lets his envy show when he hears of Edmond's promotion and engagement. Edmond, generous and unsuspecting, doesn't see the resentment building around him.",
3:"At the Catalan fishing village, Edmond visits his beloved fiancée Mercédès. Her cousin Fernand is desperately, possessively in love with her and crushed that she will only ever love Edmond. Edmond arrives, the couple set their wedding for the next day, and Fernand is left stewing — the first villain whose jealousy has a target.",
4:"At a tavern, the bitter Danglars and the heartbroken Fernand drink together while Caderousse looks on. Danglars dictates an anonymous letter denouncing Edmond as a Bonapartist agent (using the real Elba stop as ammunition), framing it as a drunken joke. He tosses it aside — but Fernand snatches it and mails it, deliberately, to get rid of his rival. Caderousse is too drunk and cowardly to intervene.",
5:"At Edmond and Mercédès's betrothal feast, the celebration is interrupted when soldiers arrive and arrest Edmond on the strength of the anonymous letter. He has no idea what he's accused of. Morrel and Mercédès are stunned and helpless, while Fernand watches his scheme succeed and Danglars quietly congratulates himself.",
6:"Edmond is brought before Villefort, the ambitious deputy crown prosecutor, who is interrupted at his own engagement party to handle the case. Villefort quickly sees Edmond is an innocent dupe and is ready to release him — until he learns the incriminating letter Edmond was carrying is addressed to a man named Noirtier. The instant he reads that name, his whole manner changes.",
7:"Noirtier is Villefort's own father — a notorious Bonapartist whose connection could destroy Villefort's royalist career. To protect himself, Villefort burns the letter, the only evidence, and tells Edmond he'll be freed — then secretly has him shipped off without a trial. To save his career, Villefort buries an innocent man alive in the law.",
8:"Edmond is taken by night to the Château d'If, the island fortress prison off Marseilles from which no one is released. He protests his innocence and begs for the governor, but it's hopeless. He is stripped of his name and becomes Prisoner Number 34.",
9:"Back on the mainland, Villefort returns to his own engagement party and resumes his celebration the same evening, untroubled, having just condemned an innocent man to disappear. He leaves soon after for Paris to advance his career. The chapter underlines how easily the powerful move on from the lives they ruin.",
10:"In Paris, Villefort wins an audience with the king and uses information from the Dantès affair to position himself as a loyal servant of the crown, turning Edmond's imprisonment into a career triumph. He warns of Bonapartist plots and is rewarded with royal favor. A man's freedom has become the first rung of Villefort's ladder.",
11:"News breaks that Napoleon has escaped from Elba and is marching on Paris — the start of the 'Hundred Days.' The political chaos means no one will look into a forgotten prisoner. Morrel petitions tirelessly for Edmond's release and is rebuffed at every turn, while old Louis Dantès slips further into poverty and grief.",
12:"A flashback/parallel thread shows Villefort and his Bonapartist father Noirtier confronting each other amid the shifting regimes, dramatizing the political danger Noirtier's name posed. It makes fully clear why Villefort had to bury Edmond's case to survive. Power, not justice, has decided Edmond's fate.",
13:"Years pass inside the Château d'If while history surges on outside: Napoleon falls for good at Waterloo and the monarchy returns. None of it reaches Edmond. Meanwhile the men who wronged him prosper — Danglars becomes a wealthy banker, Fernand joins the army to make his name, and Mercédès, believing Edmond dead, waits and grieves.",
14:"After years of solitude, Edmond collapses into despair and resolves to starve himself to death. On the brink of giving up, he hears faint scratching coming from behind the wall of his cell. Hope flickers back: he is not alone.",
15:"The scratching turns out to be a fellow prisoner, the Abbé Faria (Number 27), an learned Italian priest who has spent years tunneling toward what he hoped was the outer wall — but miscalculated and broke through toward Edmond's cell instead. The guards think him a harmless madman. For Edmond, this brilliant old man is the first human contact in years.",
16:"Faria takes Edmond on as a pupil, and over the following years gives him a complete education — languages, mathematics, science, history, philosophy. The ignorant young sailor is transformed into a cultured, formidable man. This is the slow remaking of Edmond Dantès into someone capable of what's to come.",
17:"Using Edmond's account of the events before his arrest, Faria — a brilliant analyst — reconstructs the entire conspiracy, naming Danglars (jealousy over the captaincy), Fernand (jealousy over Mercédès), and Villefort (self-protection over Noirtier). For the first time, Edmond understands exactly who destroyed him and why. Faria also reveals the secret of an immense treasure hidden on the uninhabited Isle of Monte Cristo.",
18:"Faria explains the treasure in detail — the fortune of the Spada family, hidden for centuries, whose location only he knows. He offers to share it with Edmond as a son. But Faria's health is failing, and his strokes give Edmond the germ of an escape plan.",
19:"Faria suffers a final, fatal seizure and dies, leaving Edmond the location of the treasure as his legacy. Edmond loses the only friend he has — the man who educated him, named the people who betrayed him, and gave him a future. He is alone again, but no longer the same man.",
20:"When the guards sew Faria's body into a burial sack, Edmond swaps places — hiding the corpse in his own cell and climbing into the sack himself. He discovers too late that burial at the Château d'If means being thrown into the sea with a weight tied to the feet. He cuts himself free underwater and surfaces; after fourteen years, Edmond Dantès has escaped.",
21:"Exhausted and nearly drowning, Edmond reaches the rocky Isle of Tiboulen and is picked up by a passing smuggling ship. He talks his way aboard and joins the crew, calling himself a Maltese sailor. He bides his time, knowing the smugglers' routes can carry him to Monte Cristo.",
22:"Edmond proves himself a capable crewman and earns the smugglers' trust while waiting for a chance to reach his goal. He even meets the bandit-connected figures who will later be useful to him. Everything is patience now — he is laying the groundwork for a plan years in the making.",
23:"Edmond engineers a reason for the smugglers' ship to land on the deserted Isle of Monte Cristo (faking an injury so he can be left behind to explore). Following Faria's directions, he searches the island. The directions are exact.",
24:"Alone, Edmond finds the hidden mechanism and opens the secret cave. Inside is the Spada treasure — gold coins, gold bars, and a fortune in jewels, wealth beyond imagining. In a single moment the destitute ex-prisoner becomes one of the richest men in the world, with the means to do anything he wants.",
25:"Now wealthy and disguised, Edmond returns to Marseilles to learn what became of the people he left behind. He discovers his father died of starvation and grief, and that Mercédès, believing him dead, married Fernand. He also learns his old benefactor Morrel is now near financial ruin — the one good man, punished while the villains thrived.",
26:"Disguised as an Italian priest, the Abbé Busoni, Edmond visits Caderousse — now a poor innkeeper — and, by pretending to settle a dead prisoner's affairs, draws out the whole story of the betrayal. Caderousse confirms each man's guilt and what they've become: Fernand is now the rich Count de Morcerf, Danglars a millionaire banker, Villefort a powerful prosecutor. Edmond rewards Caderousse's partial honesty with a valuable diamond — a test of his character.",
27:"Still investigating as Busoni and then as the English 'Lord Wilmore,' Edmond confirms the details of his imprisonment and Morrel's collapse. Morrel, his last ship lost and his credit gone, is on the verge of suicide to save his family's honor. At the last moment a mysterious benefactor pays off all his debts and miraculously restores his fortune — Edmond, anonymously, repaying the only man who ever fought for him.",
28:"As Lord Wilmore, Edmond gains access to the prison registers and the records of his own case, gathering documentary proof of how he was condemned without trial. He confirms the roles each conspirator played. The evidence-gathering phase is complete; the long game of revenge can begin.",
29:"Years later, established in Parisian high society as the mysterious Count of Monte Cristo, Edmond deliberately purchases a particular country house in the suburb of Auteuil. The choice is not random — it is tied to a dark secret in Villefort's past. His steward Bertuccio reacts with horror when he learns which house the Count has bought.",
30:"This chapter looks back at Morrel's rescue from his family's side: his daughter Julie, guided by a mysterious note from 'Sinbad the Sailor,' found the receipt that saved them and treasures the red silk purse left behind. Morrel's son, the soldier Maximilian, is introduced. The Morrels remain the one family Edmond loves rather than hunts.",
31:"The narrative jumps to Rome, where the Count of Monte Cristo's grand public identity makes its debut. The young Parisian traveler Franz d'Épinay, exploring near the island, is hosted in a luxurious hidden grotto by a man calling himself 'Sinbad the Sailor,' who drugs him with hashish. Franz comes away dazzled and deeply unsettled by his enigmatic host.",
32:"Franz wakes the next morning back on the beach and is left wondering whether the lavish underground palace and his strange host were a hashish dream. He's assured the host was real but is gone. The encounter has marked the Count as a figure of mystery and power before he ever reaches Paris.",
33:"In Rome for Carnival, Franz reunites with his friend Albert de Morcerf (Fernand and Mercédès's son), and the two meet the elegant Count of Monte Cristo, who is staying nearby. When Albert is kidnapped by the notorious bandit chief Luigi Vampa, the Count secures his release with a single word — revealing that the most feared brigand in Italy answers to him. Albert, grateful, vows to introduce his savior to Parisian society.",
34:"The pieces of the trap snap into focus as the scene moves toward Paris. Edmond's three enemies have all risen high: Fernand is now the Count de Morcerf and Albert's father; Danglars is a banker baron; Villefort is the king's prosecutor; and Mercédès is the Countess de Morcerf. Through Albert's gratitude, the Count now has an open invitation into the very heart of his enemies' world — and none of them recognize the man they destroyed.",
35:"Before leaving Rome, the Count takes Franz and Albert to witness a public execution (a 'mazzolata'). His composed, clinical fascination with the spectacle of death and justice disturbs Franz, who increasingly senses something formidable and dangerous beneath the Count's charm. Albert, by contrast, is simply impressed.",
36:"Amid the Carnival festivities the Count is accompanied by Haydée, a beautiful young Greek woman, the daughter of Ali Pasha of Janina (a name to remember). The story also introduces Valentine de Villefort — the prosecutor's gentle daughter from his first marriage, devoted to her paralyzed grandfather Noirtier. New players are being placed on the board for the Paris campaign.",
37:"In Paris, key relationships are established. Noirtier, Villefort's father, is now an old man paralyzed by a stroke — mute and immobile but mentally sharp, communicating through eye movements — and fiercely protective of his granddaughter Valentine. Valentine is secretly in love with Maximilian Morrel, even though her father is forcing her into an arranged marriage with Franz d'Épinay.",
38:"The Count of Monte Cristo formally makes his entrance into Parisian high society, presented by the grateful Albert. He is a sensation — fabulously rich, exotic, and impossible to read. Every introduction and pleasantry is a calculated move in his slowly tightening campaign against the three families.",
39:"At a gathering the Count studies his enemies up close for the first time as the mysterious foreigner. Danglars, ever the financier, immediately sizes the Count up as a source of profit; Villefort sees only an eccentric, intriguing stranger. None of them feels the danger they're now inside.",
40:"The Count continues weaving himself into Parisian life, deepening his ties to each household. At a breakfast he recognizes Maximilian Morrel as the son of the man he secretly saved, and genuine warmth breaks through his calculated manner. The Morrels are the one thread of love running through his web of vengeance.",
41:"The Count is now fully embedded in society, with standing access to all three enemy families — the Morcerfs, the Danglars, and the Villeforts — none of whom suspect who he is. He observes Fernand and Danglars at ease, oblivious. But when Mercédès looks at the Count, something flickers in her eyes — a recognition she can't quite name.",
42:"The Count takes his steward Bertuccio to the Auteuil house and deliberately walks him toward the garden, the site of a buried trauma in Bertuccio's past. Bertuccio is visibly shaken, and the Count presses him to explain why. The Count, who already knows far more than he lets on, is orchestrating this confession.",
43:"Bertuccio tells his story: years ago he tracked Villefort here for a vendetta and saw him secretly bury a small box in the garden one night. Bertuccio stabbed Villefort (leaving him for dead) and dug up the box — which held a newborn baby. The child was Villefort's illegitimate son by his secret lover, the woman who is now the Baroness Danglars; Villefort had tried to bury the infant alive to hide the affair.",
44:"Bertuccio continues: the baby was still breathing, so he revived it and his sister-in-law raised it, naming the boy Benedetto. But Benedetto grew up vicious and turned to crime, eventually abandoning the family. The Count quietly registers that Villefort's lost, criminal son is out in the world — a loaded weapon he can aim whenever he chooses.",
45:"Bertuccio finishes the tangled history, which also brushes against Caderousse and the smuggling world. By the end, Monte Cristo possesses the complete secret of the Auteuil house: Villefort's affair, the attempted infanticide, the surviving son Benedetto, and the fact that Villefort actually survived the stabbing. He now holds devastating leverage over both Villefort and Mme Danglars.",
46:"The Count opens an account of effectively unlimited credit at Danglars' bank, instantly making himself the bank's most important client. Danglars, blinded by the prospect of profit, is flattered and eager to please. The Count is quietly positioning himself to control — and eventually wreck — Danglars' finances.",
47:"The Count stages a dramatic rescue of Madame Danglars and her companion when their carriage horses bolt, his servant stopping the runaway team. The grateful Baroness is now socially indebted to him, opening another door into the Danglars household. It also brings the Count closer to Mme Danglars' own buried secrets.",
48:"Visiting the Villefort home, the Count meets Madame de Villefort, the prosecutor's quiet, devoted second wife and mother of his young son Édouard. She seems an unremarkable homemaker — but grows pointedly attentive whenever conversation turns to certain subjects. The Count, sizing her up, begins to see how she might be used.",
49:"Haydée's tragic backstory comes further into view: her father, a powerful ruler, was betrayed and destroyed by a trusted French officer, and she herself was sold into slavery as a child. The details begin pointing, unmistakably, toward Fernand de Morcerf. The Count is keeping Haydée close because her story is a key weapon.",
50:"The Count visits the Morrel family, and the scene is full of rare, genuine warmth — a glimpse of the affection he still holds in reserve. His bond with the honorable Maximilian deepens into something like a father-son relationship. Amid all the manipulation, the Morrels remain sacred to him.",
51:"Maximilian and Valentine carry on their secret romance, meeting and speaking through a gap in the wall between the Villefort garden and the neighboring property — the novel's 'Pyramus and Thisbe.' Their love is impossible because Valentine is being forced toward marriage with Franz d'Épinay. The pressure on the young lovers is mounting.",
52:"In a seemingly idle drawing-room conversation, the Count discusses poisons in expert detail with Madame de Villefort — which substances kill, in what doses, how tolerance can be built up, and how poisonings go undetected. She is fascinated and asks pointed, probing questions. The Count is, in effect, handing a would-be murderer her playbook.",
53:"At the opera with the Count, Haydée scans the audience and freezes: across the theater she recognizes Fernand de Morcerf as the very French officer who betrayed and murdered her father and sold her into slavery. The man who destroyed her family is sitting in plain sight as a Parisian nobleman. The Count's weapon against Morcerf now has a living witness who has identified her target.",
54:"The Count begins his financial war on Danglars in earnest, manipulating the banker's investments and information. Danglars, confident and greedy, has no inkling that the losses ahead are being deliberately engineered. The slow, methodical destruction of the third enemy is underway.",
55:"The Count introduces a 'Major Cavalcanti,' an Italian nobleman who is clearly a plant — a man the Count has hired and coached to play a role. Everything about the arrangement feels staged. The Count is quietly moving a new piece into position against his enemies.",
56:"The Major's supposed son, the dashing young 'Andrea Cavalcanti,' turns out to be none other than Benedetto — Villefort's buried, criminal son, whom the Count has found, cleaned up, funded, and disguised as a wealthy Italian prince. The Count is loosing him into Parisian society as a living time bomb aimed directly at his unknowing father, Villefort.",
57:"Maximilian and Valentine meet again, their love deepening even as the obstacles grow. Valentine is being pushed ever harder toward the arranged marriage with Franz, and time is running out for the lovers. Their plight is now firmly tangled into the Count's larger designs on the Villefort household.",
58:"When Franz is finally presented to the paralyzed Noirtier as Valentine's intended husband, the old man reacts with violent agitation through his eyes — there is some buried history between Noirtier and Franz's family. Communicating laboriously, Noirtier makes clear he opposes the match. The meeting goes badly wrong for the engagement.",
59:"Noirtier takes decisive action to protect Valentine from the marriage she dreads: he changes his will to disinherit her, making her a far less attractive bride. It looks cruel but is the opposite — by stripping her of the fortune, he removes the family's incentive to marry her off advantageously. It's a clever, loving maneuver by the helpless old man.",
60:"The Count corrupts an operator on France's optical telegraph network, paying him to transmit a false dispatch. The fake news triggers a panic that causes Danglars to make a disastrous investment, costing him a fortune. It's the first major, deliberate blow in the financial demolition of Danglars.",
61:"The campaign against the Count's enemies tightens on multiple fronts, with the Count continuing to manipulate events around the Danglars and Villefort households. Small schemes and pressures accumulate. Every apparently minor move is part of the converging design.",
62:"Villefort is increasingly haunted by the Auteuil house and the buried secret in its garden, which the Count has been deliberately stirring up. Madame Danglars, who shared the affair and the night of the burial, is equally disturbed. Two guilty people sense their long-hidden crime beginning to surface and don't yet know who is forcing it up.",
63:"At a dinner the Count hosts in the Auteuil house, he casually steers conversation to the discovery of an infant's skeleton found buried in the garden. Villefort goes pale and barely holds himself together; Madame Danglars reacts with visible distress. The Count is dangling their shared secret in front of them, watching them squirm, telling them nothing.",
64:"Caderousse resurfaces in Paris, having sunk back into crime, and crosses paths with the elegant 'Andrea Cavalcanti' — recognizing him as the criminal Benedetto he once knew. Caderousse begins scheming to blackmail Andrea and exploit his fraudulent new identity. Two of the Count's instruments are now entangled, with Caderousse holding leverage.",
65:"A bitter marital quarrel exposes the deep fault lines in the Danglars marriage, including hints of Madame Danglars' long-ago affair with Villefort. The Baron treats his daughter Eugénie as a financial asset to be married off advantageously. The household is rotten beneath its wealth, and Eugénie is being traded like property.",
66:"Danglars pursues a marriage between his daughter Eugénie and the supposed prince 'Andrea Cavalcanti,' lured by the young man's apparent fortune and noble blood. He buys Andrea's fraudulent identity completely. The strong-willed Eugénie, who has no desire to marry at all, is treated as a pawn in her father's social climbing.",
67:"Villefort is squeezed from multiple directions as his professional duties and his unraveling private life collide, while 'Andrea Cavalcanti' keeps rising in society and weaving deeper into Parisian circles. Cases and complications mount around the prosecutor. The walls are quietly closing in on all the Count's targets at once.",
68:"At a summer ball the Count moves among his enemies, observing everyone with detached precision. Mercédès watches him throughout, and the recognition in her eyes grows harder to deny — she increasingly suspects this stranger is Edmond. The personal, emotional core of the revenge edges closer to the surface.",
69:"The journalist Beauchamp, Albert's friend, comes across a newspaper item about a French officer's betrayal of Ali Pasha at Janina years ago. He doesn't yet realize the officer in question is Albert's own father, Fernand. The information that can destroy Morcerf is now loose in the press, exactly as the Count intends.",
70:"With every element finally in place, the Count surveys his completed web of schemes. The three great acts of vengeance — against Morcerf, Villefort, and Danglars — are poised to begin almost simultaneously. The long years of preparation are over; the reckoning starts now.",
71:"The Count formally shares 'bread and salt' with the Morcerf family — an ancient gesture of hospitality and truce. For the Count it marks a deliberate line: this is the boundary between personal hatred and the impersonal justice he is about to unleash. He is, in effect, settling his conscience before the blow falls on Fernand.",
72:"Death strikes the Villefort household: the Marquis de Saint-Méran (Valentine's grandfather) dies suddenly, and soon after so does his wife, both with alarming speed. A doctor begins to suspect poison is at work inside the house. If a poisoner is loose, Valentine — heir to the Saint-Méran fortune — could be a target, and the watchful Noirtier sees everything.",
73:"A desperate Maximilian, learning Valentine may be in danger and that her family is still trying to marry her off, turns to the Count and begs him for help. The Count, who loves Maximilian, promises to protect Valentine. That promise puts him in a bind, because protecting Valentine cuts directly against his plan to destroy her father.",
74:"As more suspicious deaths gather around his home, Villefort investigates and is forced to confront the horror that someone in his own household is a poisoner. His suspicion begins to circle toward his wife. The prosecutor who buried so many secrets now faces a murderer at his own dinner table.",
75:"The crisis of Valentine's engagement to Franz is resolved by a bombshell: through his eye-blink communication, Noirtier reveals that he himself killed Franz's father years ago in a duel during the Bonapartist era. Franz cannot possibly marry into the family of the man who killed his father, so the engagement is broken — and Valentine is freed from it once again, thanks to her grandfather.",
76:"'Andrea Cavalcanti' (Benedetto) continues living lavishly as a fashionable prince and prospective bridegroom for Eugénie Danglars. But Caderousse hangs over him as a constant threat, knowing his true identity and squeezing him for money. The fraud is rich and rising, but built on a secret that one greedy man can detonate.",
77:"Haydée tells the Count her full story in detail: the French officer who betrayed her father Ali Pasha to the Turks, caused his death, and sold her and her mother into slavery was Fernand — the same man now called the Count de Morcerf. The Count, who already knew, needed her prepared to testify. His weapon against Morcerf is fully loaded and willing.",
78:"The story of Fernand's betrayal at Janina breaks publicly, and an official inquiry into the Count de Morcerf begins. Albert's comfortable world starts to crack as the accusations against his father gather force. Haydée stands ready as the living proof that can prove the charge.",
79:"Valentine falls violently ill after drinking lemonade, but survives — because years of taking her grandfather Noirtier's brucine-based medicine have given her body a tolerance to the very poison being used. Noirtier, all unknowing, has been shielding her. Suspicion in the household points toward the family member with a strange expertise in poisons.",
80:"The Count de Morcerf is formally accused before the Chamber of Peers (the Senate) over the Janina betrayal and must answer the charge. Confident he can bluster his way out, he doesn't know what evidence exists. Haydée waits in the wings as the Count's secret eyewitness, ready to appear.",
81:"Caderousse, greedy and emboldened, plots to rob the Count's house and pressures the cornered Andrea/Benedetto into helping him with information about the layout. Andrea, terrified of exposure, goes along but has his own designs. Two of the Count's criminal instruments are about to turn on each other.",
82:"Caderousse breaks into the Count's house but is caught in the act. As he tries to flee, his accomplice Andrea — Benedetto — stabs him to silence him and escapes into the night. Benedetto's murderous true nature is now fully exposed.",
83:"The mortally wounded Caderousse is discovered by the Count, who appears at his deathbed disguised one last time as the Abbé Busoni. Before he dies, Caderousse signs a statement naming his killer as Benedetto. The Count reveals his true identity to the dying man as Edmond Dantès — a scene blending justice, mercy, and vengeance, as the last of the original four conspirators meets his end.",
84:"Beauchamp, after investigating, confirms to Albert that the damning Janina story is indeed about his father, Fernand. He breaks the devastating news to his friend as gently as he can. Albert's entire understanding of his family and his own honor begins to collapse.",
85:"Albert travels (to Janina and back) trying to gather evidence to clear his father's name and refute the accusations. But the truth is exactly as charged, and there is nothing exculpatory to find. His loyal effort only confirms his father's guilt.",
86:"At the formal inquiry before the Chamber of Peers, Haydée appears and testifies, identifying the Count de Morcerf as Fernand Mondego, the officer who betrayed Ali Pasha and sold her into slavery, backing her account with documents. Her testimony is devastating and irrefutable, and Morcerf is publicly ruined. The Count is nowhere in the room, yet the entire destruction is his design.",
87:"Believing the Count of Monte Cristo orchestrated his father's public disgrace (which he did), the enraged Albert resolves to take revenge. He publicly insults the Count to provoke a duel. The sins of the father are now falling on the son, who is unknowingly challenging the man his father helped destroy.",
88:"Albert formally challenges the Count to a duel, and the Count accepts, fully intending to kill the young man the next morning. For the Count, this is the cold logic of his vengeance reaching Fernand's bloodline. But it sets revenge directly against his conscience and his lingering love for Mercédès.",
89:"The night before the duel, Mercédès comes secretly to the Count's house and reveals that she has known all along that he is Edmond Dantès. She pleads with him, calling him by his real name, to spare her son's life. Hearing 'Edmond' spoken aloud after all these years shatters his resolve, and he agrees to let Albert live — even though it likely means dying himself.",
90:"At the dueling ground, Albert — having been told the whole truth by his mother about how Fernand betrayed Edmond and stole Mercédès — stuns everyone by publicly apologizing to the Count instead of fighting. The retraction saves both their lives. Albert chooses honor and truth over family pride.",
91:"In the wake of the scandal, Mercédès and Albert renounce Fernand entirely — they abandon the Morcerf name, title, and fortune, choosing poverty and integrity over a life built on his crimes. Mother and son walk away with nothing but their dignity. Fernand is left alone with his disgrace.",
92:"Stripped of his honor and abandoned by his wife and son, Fernand confronts the Count and demands to know who has destroyed him — and the Count reveals himself as Edmond Dantès, the man he framed decades ago. Realizing his ruin is complete and his victim has risen to bury him, Fernand goes home and shoots himself. The first of the three great enemies is destroyed.",
93:"The poisonings in the Villefort house continue, and Valentine is targeted again as the killer grows bolder. The Count, now committed to protecting her for Maximilian's sake, works behind the scenes to shield her. Maximilian, frantic with fear for the woman he loves, presses the Count to act.",
94:"Maximilian fully discloses to the Count the depth of his secret love for Valentine and his terror that she will be murdered. He begs the Count to save her at any cost. The Count's loyalty to Maximilian now collides head-on with his campaign against Valentine's father.",
95:"Villefort finally uncovers the unbearable truth: the poisoner killing off his family for inheritance is his own wife, Madame de Villefort — and she has been using exactly the knowledge the Count fed her in their drawing-room conversation about poisons. Valentine stands next in line to die. The Count's seemingly idle 'lesson' has borne monstrous fruit.",
96:"At the lavish ceremony to sign Eugénie's marriage contract with 'Prince' Andrea Cavalcanti, the police burst in and arrest him for the murder of Caderousse. The fake prince's glittering fraud collapses in front of all of Parisian society. Danglars, whose chosen son-in-law is exposed as a murderer, is publicly humiliated.",
97:"Seizing the chaos of the ruined wedding, the fiercely independent Eugénie Danglars takes the opportunity to flee Paris with her companion, escaping the marriage and the life her father planned for her. Andrea/Benedetto, now a wanted murderer, also goes on the run. The Danglars household is unraveling.",
98:"Andrea/Benedetto is tracked down and captured at the Bell and Bottle Inn while trying to escape. He is brought back to face trial for the murder of Caderousse. Given who he secretly is, his trial promises to be explosive.",
99:"As crown prosecutor, Villefort must prepare to try the murderer Andrea/Benedetto himself, with no idea that the defendant is the illegitimate son he tried to bury alive years ago. He sees only a routine, high-profile case. The Count has arranged for Villefort to unknowingly prosecute his own son.",
100:"The Count visits Valentine secretly and warns her that her stepmother intends to kill her and that he alone can save her. He gives her a pill that will put her into a deathlike state, faking her death so the poisoner stops and she can be spirited to safety. Valentine must trust him completely and tell no one, not even Maximilian.",
101:"Madame de Villefort, undeterred, prepares what she means to be the final, fatal dose for Valentine. The stepmother is racing to eliminate the last obstacle to the family inheritance for her own son. The threat to Valentine reaches its peak.",
102:"Valentine takes the Count's pill and falls into a coma so convincing that everyone, including the doctors, believes she has died. Maximilian, not in on the plan, is utterly destroyed and wants to die himself. The Count intervenes and extracts a promise from him: do nothing for one month, and wait three days at the least.",
103:"Maximilian endures days of agonized grief, believing Valentine truly dead, while the Count quietly holds the secret that she is alive and safe. The Count must let his beloved friend suffer to keep the plan intact. Meanwhile Villefort's day of reckoning approaches.",
104:"The Count continues methodically dismantling Danglars' finances, draining the banker's fortune through engineered losses and withdrawals. Danglars, already reeling from scandal, watches his wealth evaporate without understanding the hand behind it. The trap around the third enemy is nearly shut.",
105:"Valentine is buried at the Père-Lachaise cemetery as all of Paris mourns the young woman's apparent death. Only the Count knows she is alive in her tomb, to be rescued. The hardest part of his plan is forcing himself to let the grieving Maximilian believe the worst a little longer.",
106:"Financially ruined and facing exposure, Danglars resolves to flee France — but first he plans to abscond with a huge sum of his clients' and depositors' money. Greedy to the last, he chooses theft over honor on his way out. He sets off toward Italy with the stolen fortune.",
107:"Andrea/Benedetto stands trial, but instead of the terror expected of a doomed murderer he is strangely, eerily calm — he is holding a secret that will detonate in the courtroom. Villefort prepares to prosecute, supremely confident, with no idea who the defendant really is or what he is about to say. The prosecutor is walking into a trap of the Count's making.",
108:"In court, Villefort presses the prosecution of Benedetto, building toward what he expects to be an easy conviction. The defendant bides his time, composed and watchful. The stage is set for the revelation that will destroy the prosecutor.",
109:"In open court, asked his identity, Andrea/Benedetto calmly announces that he is the illegitimate son of the crown prosecutor Villefort, the baby Villefort tried to bury alive. The courtroom erupts in scandal; Villefort is publicly, irrevocably destroyed, and Madame Danglars is exposed as the child's mother. Every secret the prosecutor buried decades ago is laid bare at once.",
110:"His career and reputation annihilated, Villefort races home and confronts his wife about the poisonings, telling her that as both husband and prosecutor he cannot shield her — she must take her own life before he is forced to arrest her. He effectively hands her a death sentence. The collapse of the Villefort family accelerates on every front simultaneously.",
111:"Obeying Villefort's ultimatum, Madame de Villefort poisons herself — and also kills their innocent young son Édouard, refusing to leave him behind. Villefort returns to find both bodies and his mind shatters. The Count arrives to reveal himself as Edmond Dantès in his moment of triumph, but the sight of the dead, blameless child makes him recoil and question whether his revenge has gone too far.",
112:"With his vengeance essentially complete, the Count is shaken by deep doubt: the death of the innocent boy Édouard forces him to ask whether, in destroying his enemies, he has become a monster like them. He begins to question his self-appointed role as the instrument of divine justice. Meanwhile, the three days he asked Maximilian to wait are coming to an end.",
113:"In Marseilles, the Count has a final, painful conversation with Mercédès, now living humbly in the old neighborhood with nothing, her wealth and title gone. She confirms she recognized him long ago and they part with sorrow and tenderness, their old love impossible to recover. Albert has enlisted in the army under his mother's maiden name, choosing to rebuild his honor from nothing.",
114:"Danglars flees toward Italy carrying his stolen millions, believing he has gotten away — but he rides straight into an ambush by Luigi Vampa's bandits, who seize him. Unknown to Danglars, Vampa serves the Count of Monte Cristo. The banker thought he was escaping; he was running into the final trap.",
115:"Held prisoner by Vampa's bandits, the captive Danglars discovers that the bandits will feed him only at outrageous prices — charging him 100,000 francs for a single chicken. Starving, he is forced to hand over his entire stolen fortune piece by piece for basic food. It is a perfectly tailored torment for a man whose sin was greed.",
116:"The Count delivers his final act of grace: he rescues Valentine from her tomb, nurses her back to health, and at last reunites her with the despairing Maximilian, who believed her dead. The lovers are restored to each other on the Isle of Monte Cristo. Having destroyed his enemies, the Count now uses his power to give life and happiness.",
117:"Having stripped the now-penitent Danglars of his stolen wealth, the Count reveals himself and spares his life — judging that the banker's sin was greed, not the malice of the others. He makes Maximilian and Valentine his heirs, leaving them his island and fortune, then sails away into a new life with Haydée, who loves him. His parting message — 'Wait and hope' — is the moral of the whole story.",
}

GROUP_LABEL = {
 "protagonist":"Edmond Dantès","villain":"Villain","suspicious":"Watch closely",
 "love":"Mercédès","morrel":"The Morrels","ally":"Ally","parisian":"Paris society",
 "minor":"Supporting","neutral":"","reveal":"",
}
STATUS_TAG = {
 "new":("NEW","new"),"present":("","present"),"referenced":("mentioned","ref"),
 "reveal":("REVEAL","reveal"),"death":("DIES","death"),"alias-change":("NEW ALIAS","alias"),
}

def esc(s): return html.escape(s or "")

def cast_html(people):
    rows=[]
    for c in people:
        tag,cls = STATUS_TAG.get(c.get("s",""),("",""))
        tagspan = f'<span class="tag {cls}">{tag}</span>' if tag else ""
        rows.append(
          f'<li class="g-{esc(c.get("g","neutral"))}">'
          f'<span class="cname">{esc(c["n"])}</span>'
          f'<span class="crole">{esc(c.get("a",""))}</span>{tagspan}'
          f'<span class="cdesc">{esc(c.get("d",""))}</span></li>')
    return "<ul class='cast'>"+"".join(rows)+"</ul>"

chap_html=[]
for n in range(1,118):
    ch=CHAPTERS[str(n)]
    summ=SUMMARY.get(n,"")
    chap_html.append(
      f'<section class="chapter">'
      f'<h2><span class="num">{n}</span>{esc(ch["t"])}</h2>'
      f'<p class="summary">{esc(summ)}</p>'
      f'<div class="cast-label">Cast in this chapter</div>'
      f'{cast_html(ch["p"])}'
      f'</section>')

CSS = """
@page { size: A4; margin: 16mm 14mm; }
* { box-sizing: border-box; }
body { font-family: Georgia, 'Times New Roman', serif; color:#1a1a1a; line-height:1.5; font-size:10.5pt; margin:0; }
.cover { height: 250mm; display:flex; flex-direction:column; justify-content:center; align-items:center; text-align:center; page-break-after:always; }
.cover h1 { font-size:30pt; margin:0 0 6px; letter-spacing:.5px; }
.cover .sub { font-size:13pt; color:#7a5c2e; font-style:italic; margin-bottom:30px; }
.cover .meta { font-size:10pt; color:#555; max-width:120mm; }
.cover .rule { width:60mm; border-top:2px solid #b08d4f; margin:18px 0; }
.legend { page-break-after:always; }
.legend h2, .roster h2 { font-size:16pt; border-bottom:2px solid #b08d4f; padding-bottom:4px; }
.legend p { font-size:10pt; }
.legend .key span { display:inline-block; margin:3px 10px 3px 0; }
.dot { display:inline-block; width:10px; height:10px; border-radius:50%; vertical-align:middle; margin-right:4px; }
.roster { page-break-after:always; }
.roster ul { list-style:none; padding:0; columns:2; column-gap:10mm; }
.roster li { break-inside:avoid; margin-bottom:7px; font-size:9.5pt; }
.roster .rn { font-weight:bold; }
.roster .rd { color:#444; display:block; font-size:9pt; }
.chapter { page-break-inside:avoid; margin-bottom:11px; padding-bottom:9px; border-bottom:1px solid #e3dac6; }
.chapter h2 { font-size:13pt; margin:0 0 4px; color:#3a2d14; }
.chapter h2 .num { display:inline-block; min-width:9mm; color:#b08d4f; font-weight:bold; }
.summary { margin:0 0 6px; }
.cast-label { font-size:8pt; text-transform:uppercase; letter-spacing:1px; color:#9a7b3e; margin-bottom:2px; }
ul.cast { list-style:none; padding:0; margin:0; }
ul.cast li { margin:0 0 3px; padding-left:9px; border-left:3px solid #ccc; font-size:9.5pt; }
ul.cast .cname { font-weight:bold; }
ul.cast .crole { color:#555; font-style:italic; margin-left:6px; }
ul.cast .cdesc { display:block; color:#333; font-size:9pt; }
.tag { display:inline-block; font-size:7pt; font-weight:bold; letter-spacing:.5px; padding:1px 5px; border-radius:8px; margin-left:6px; vertical-align:middle; color:#fff; }
.tag.new{background:#3b7a57;} .tag.ref{background:#8a8a8a;} .tag.reveal{background:#b5651d;}
.tag.death{background:#7a1f1f;} .tag.alias{background:#5b3a8a;}
li.g-protagonist{border-left-color:#1f6feb;} li.g-villain{border-left-color:#b22222;}
li.g-suspicious{border-left-color:#cc8800;} li.g-love{border-left-color:#c2528a;}
li.g-morrel{border-left-color:#2e8b57;} li.g-ally{border-left-color:#0d9488;}
li.g-parisian{border-left-color:#6b5bd6;} li.g-minor{border-left-color:#999;}
li.g-neutral{border-left-color:#bbb;}
"""

# Front-of-book roster: each major character's first substantial note.
seen={}
order=[]
for n in range(1,118):
    for c in CHAPTERS[str(n)]["p"]:
        key=c["n"]
        if key not in seen:
            seen[key]={"g":c.get("g","neutral"),"first":n,"role":c.get("a",""),"desc":c.get("d","")}
            order.append(key)
roster_items=[]
for name in order:
    info=seen[name]
    roster_items.append(
      f'<li class="g-{esc(info["g"])}"><span class="rn">{esc(name)}</span> '
      f'<span class="crole">{esc(info["role"])}</span>'
      f'<span class="rd">First appears: ch. {info["first"]} — {esc(info["desc"])}</span></li>')

DOC = f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="cover">
  <div class="sub">Cliff Notes</div>
  <h1>The Count of Monte Cristo</h1>
  <div class="rule"></div>
  <div class="sub">Alexandre Dumas</div>
  <div class="meta">Chapter-by-chapter catch-up guide — a short summary and the cast for
  all 117 chapters. Skim to where you left off, then keep reading. <br><br>
  <em>"Wait and hope."</em></div>
</div>

<div class="legend">
  <h2>How to read this</h2>
  <p>Each chapter has a one-paragraph summary and a <strong>Cast</strong> list of who matters in it.
  The colored bar on each name shows their camp; the tag shows what they're doing this chapter.</p>
  <p class="key"><strong>Tags:</strong>
    <span><span class="tag new">NEW</span> first appearance</span>
    <span><span class="tag alias">NEW ALIAS</span> takes on a new identity</span>
    <span><span class="tag reveal">REVEAL</span> a truth comes out</span>
    <span><span class="tag death">DIES</span></span>
    <span><span class="tag ref">mentioned</span> discussed but not present</span>
  </p>
  <p class="key"><strong>Camps:</strong>
    <span><span class="dot" style="background:#1f6feb"></span>Edmond Dantès</span>
    <span><span class="dot" style="background:#b22222"></span>Villains</span>
    <span><span class="dot" style="background:#cc8800"></span>Watch closely</span>
    <span><span class="dot" style="background:#c2528a"></span>Mercédès</span>
    <span><span class="dot" style="background:#2e8b57"></span>The Morrels</span>
    <span><span class="dot" style="background:#0d9488"></span>Allies</span>
    <span><span class="dot" style="background:#6b5bd6"></span>Paris society</span>
    <span><span class="dot" style="background:#999"></span>Supporting</span>
  </p>
  <p style="margin-top:18px"><strong>The story in one breath:</strong> A young sailor, Edmond Dantès,
  is framed by three jealous men (Danglars, Fernand, Villefort) and buried alive in a prison for 14
  years. He escapes, finds a vast hidden fortune, and returns as the Count of Monte Cristo to engineer
  the ruin of each man who destroyed him — then wonders what the revenge cost him.</p>
</div>

<div class="roster">
  <h2>Cast of characters</h2>
  <ul>{''.join(roster_items)}</ul>
</div>

<h2 style="font-size:16pt;border-bottom:2px solid #b08d4f;padding-bottom:4px;">Chapter guide</h2>
{''.join(chap_html)}
</body></html>"""

pathlib.Path("cliffnotes.html").write_text(DOC)
print("wrote cliffnotes.html", len(DOC), "bytes;", len(order), "characters in roster")
