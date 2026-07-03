## Page 1
How OpenAI
uses Codex
Merged +217 -196

## Page 2
I n tr oduc tion 3
U se Cases
Code under standing 4
R e f ac t oring and migr a tions 5
P erf ormance op timiz a tion 6
I mpr oving t est cover age 7
I ncr easing developmen t velocity 8
Sta ying in flo w 9
Explor a tion and idea tion 10
Best Pr ac tices 11
L ooking Ahead 12

## Page 3
Code x is used daily acr oss numer ous t echnical t eams a t OpenAI lik e Security , Pr oduc t E ngineering,
F r on t end, API, I n fr astruc tur e , and P erf ormance E ngineering. T eams ar e using it t o acceler a t e a
r ange o f engineering task s, fr om under standing comple x s y st ems and r e f ac t oring lar ge codebases
t o shipping ne w f ea tur es and r esolving inciden ts under tigh t deadlines.
Dr a wing fr om in t ervie w s with OpenAI engineer s and in t ernal usage da ta, w e ’ve compiled use cases
and best pr ac tices tha t highligh t ho w Code x helps our t eams move f ast er , impr ove w ork quality ,
and manage comple xity a t scale .

## Page 4
U se case 1
Code x helps our t eams ge t up t o speed quickly in un f amiliar parts o f the codebase when
onboar ding, debugging, or investiga ting an inciden t.
The y o ft en use Code x t o loca t e the cor e logic o f a f ea tur e , map out r ela tionships be tw een services
or modules, and tr ace da ta flo w thr ough a s y st em. It also helps surf ace ar chit ec tur e pa tt erns or
missing pieces o f documen ta tion tha t w ould o therwise r equir e significan t manual e ff ort t o
gener a t e .
During inciden t r esponse , Code x helps engineer s r amp in t o ne w ar eas quickly b y surf acing
in t er ac tions be tw een componen ts or tr acing ho w f ailur e sta t es pr opaga t e acr oss s y st ems.
W her e is the authen tica tion logic
implemen t ed in this r epo ?
S ummari z e ho w r equests flo w thr ough this
W hich modules in t er ac t with [ insert module
name ] and ho w ar e f ailur es handled ?

## Page 5
U se case 2
Code x is commonly used t o mak e changes tha t span multiple files or pack ages. F or e x ample , when
engineer s ar e upda ting an API, changing ho w a pa tt ern is implemen t ed, or migr a ting t o a ne w
dependenc y , Code x mak es it eas y t o apply changes consist en tly .
It’ s especially use ful when the same upda t e needs t o be made acr oss do z ens o f files, or when the
upda t e r equir es a w ar eness o f struc tur e and dependencies tha t ar en ’t easily caugh t with a r ege x or
find-and-r eplace .
The y’ r e also using it f or code cleanup b y br eaking up over siz ed modules, r eplacing old pa tt erns
with modern ones, or pr eparing code f or be tt er t estability .
Split this file in t o separ a t e modules b y
concern and gener a t e t ests f or each one .
Convert all callback -based da tabase access

## Page 6
U se case 3
Code x is used t o iden tify and addr ess perf ormance bo ttleneck s.
During tuning or r eliability e ff orts, engineer s pr omp t Code x t o analyz e slo w or memory-in t ensive
code pa ths, such as ine fficien t loops, r edundan t oper a tions, or costly queries and suggest
op timiz ed alt erna tives, o ft en r esulting in meaningful gains in e fficienc y and r eliability .
Code x is also used t o support code health b y iden tifying risky or depr eca t ed pa tt erns tha t ar e still
in ac tive use . Our t eams lean on it t o help r educe long- t erm t ech deb t and pr oac tively pr even t
r egr essions.
Op timiz e this loop f or memory e fficienc y and
e xplain wh y y our ver sion is f ast er .
Find r epea t ed e xpensive oper a tions in this
r equest handler and suggest caching
opportunities.
this func tion.

## Page 7
U se case 4
Code x helps engineer s writ e t ests f ast er — especially in places wher e cover age is thin or
comple t ely missing.
When w orking on a bug fix or r e f ac t or , engineer s o ft en ask Code x t o suggest t ests tha t cover edge
cases or lik ely f ailur e pa ths. F or ne w code , it can gener a t e unit or in t egr a tion t ests based on the
func tion signa tur e and surr ounding logic .
Code x is particularly help ful f or iden tifying boundary conditions lik e emp ty inputs, max length, or
unusual but valid sta t es tha t ar e o ft en missed in initial t ests.
b r a n c h .
W rit e unit t ests f or this func tion, including
edge cases and f ailur e pa ths.
Gener a t e a pr operty-based t est f or this
sorting utility .
Ext end this t est file t o cover missing
scenarios ar ound null inputs and invalid
sta t es.

## Page 8
U se case 5
Code x helps t eams move f ast er b y acceler a ting bo th the start and end o f the developmen t c y cle .
When kicking o ff a ne w f ea tur e , engineer s use it t o sca ff old boilerpla t e — gener a ting f older s,
modules, and API stubs t o ge t runnable code up quickly without hand-wiring every piece .
A s pr ojec ts appr oach r elease , Code x helps mee t tigh t deadlines b y handling smaller but essen tial
task s lik e triaging bugs, filling in last -mile implemen ta tion gaps, and gener a ting r ollout scrip ts,
t eleme try hook s, or con fig files.
It’ s also used t o turn pr oduc t f eedback in t o start er code . E ngineer s o ft en past e in a user r equest or
spec and have Code x gener a t e a r ough dr a ft the y can r e turn t o and r e fine la t er .
Sca ff old a ne w API r out e f or POS T /even ts
with basic valida tion and logging.
G ener a t e a t eleme try hook f or tr acking
success/f ailur e o f the ne w onboar ding fl o w ,
using this t empla t e [ insert e x ample o f y our
t eleme try code ] .
Cr ea t e a stub implemen ta tion based on this
spec : [ insert spec or pr oduc t f eedback ] .

## Page 9
U se case 6
Code x helps our engineer s sta y pr oduc tive when their schedules ar e fr agmen t ed and filled with
in t errup tions.
It’ s used t o cap tur e un finished w ork, turn no t es in t o w orking pr o t o types, or spin o ff e xplor a t ory
task s tha t can be r evisit ed la t er . This mak es it easier t o pause and r esume w ork without losing
con t e xt, especially when the y’ r e on call or have a lo t o f mee tings.
and split it in t o smaller modules.
Stub out the r e try logic and add a T ODO —
I’ll fill in the back o ff logic la t er .
Summari z e this file so I can pick up wher e

## Page 10
U se case 7
Code x is also use ful f or open-ended w ork lik e finding alt erna tive solutions or valida ting design
pr essur e- t est assump tions. This helps surf ace tr adeo ffs, e xpand design op tions, and sharpen
implemen ta tion choices.
It’ s also used t o iden tify r ela t ed bugs. Given a kno wn issue or depr eca t ed me thod, Code x can
iden tify similar pa tt erns else wher e in the code , making it easier t o ca t ch r egr essions or finish
cleanup w ork.
even t -driven inst ead o f r equest/r esponse?
Find all modules tha t manually build SQL
strings inst ead o f using our query builder .
R e writ e this in a mor e func tional style , avoid
muta tion and side e ff ec ts.

## Page 11
Code x w ork s best when it’ s given struc tur e , con t e xt, and r oom t o it er a t e . H er e ar e some o f the
habits OpenAI t eams ar e cultiva ting t o ge t consist en t value out o f it in da y- t o-da y w ork.
implemen ta tion plan using A sk mode , which then becomes the
input f or f ollo w-up pr omp ts when y ou s wit ch t o Code M ode .
This tw o-st ep flo w k eeps Code x gr ounded and helps avoid
err or s in its output. Code x w ork s best with w ell-scoped task s
tha t w ould tak e y ou or a t eamma t e about an hour t o comple t e
impr ove , e xpec t the siz e o f the task s it can tak e on t o incr ease .
Se tting a startup scrip t, envir onmen t variables, and in t erne t
access significan tly r educes Code x’ s err or r a t e . A s y ou run
task s, look f or build err or s tha t can be corr ec t ed in Code x’ s
envir onmen t con figur a tion. This ma y tak e a f e w it er a tions, but
gives significan t e fficienc y gains in the long run.
Code x r esponds be tt er when pr omp ts mirr or ho w y ou’ d
describe a change in a PR or issue . Tha t means including file
pa ths, componen t names, diffs, and doc snippe ts when
r elevan t. Pr omp ting with pa tt erns lik e “I mplemen t this the
same w a y it’ s done in [module X]” impr oves r esults.
Fir e o ff task s t o cap tur e tangen tial ideas, partial w ork, or
inciden tal fix es. Ther e ’ s no pr essur e t o gener a t e a full PR in one
go . Code x w ork s w ell as a staging ar ea y ou can r e turn t o when
y ou’ r e back in f ocus.

## Page 12
Best pr ac tices
M ain tain an A GENT S .md file t o help Code x oper a t e mor e
e ff ec tively in y our r epo acr oss pr omp ts. These files typically
include naming conven tions, business logic , kno wn quirk s, or
dependencies Code x can ’t in f er fr om the code alone . L earn
mor e on struc turing y our A GENT S .md file in the docs.
multiple r esponses f or a single task t o quickly e xplor e multiple
solutions and pick the best one . F or mor e complica t ed task s,
y ou can r evie w sever al it er a tions and combine parts o f diff er en t
r esponses t o ge t a str onger r esult.
Code x is still in r esear ch pr evie w , but it’ s alr eady making a r eal impac t in ho w w e build, helping us
move f ast er , writ e be tt er code , and tak e on w ork tha t w ould’ve o therwise never been prioritiz ed.
W e ’ r e e x cit ed b y the po t en tial ahead — as our models ge t be tt er and Code x becomes mor e deeply
develop so ftw ar e with it. W e ’ll con tinue t o shar e wha t w e learn along the w a y .

## Page 13
