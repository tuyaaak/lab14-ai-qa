# Ажил 4: AI-ийн оролцоо ба prompt-ууд

## check_data.py

- AI: Claude
- Загвар: Claude Sonnet 5.5
- Огноо: 2026-12-18

## Prompt (users.csv үүсгэх)

20 мөр зохиомол хэрэглэгчийн өгөгдлийг CSV хэлбэрээр үүсгэ.
Баганууд: name,email,age,country,role
Шаардлага: PII агуулаагүй, бодит мэт боловч бүрэн зохиомол өгөгдөл.
Зөвхөн CSV гарга (толгой мөртэй), тайлбар бүү нэм.

## AI-ийн хариулт (түүхий, засаагүй)

```
name,email,age,country,role
Bat-Erdene T.,bat.erdene@example.com,29,Mongolia,QA Engineer
Sarangerel B.,sarangerel.b@example.org,34,Mongolia,Product Manager
Temuulen G.,temuulen.g@example.net,26,Mongolia,Frontend Developer
Nomin-Erdene D.,nomin.d@example.com,31,Mongolia,UX Designer
Ankhbayar S.,ankhbayar.s@example.org,37,Mongolia,DevOps Engineer
Munkhzul O.,munkhzul.o@example.net,24,South Korea,Data Analyst
Ariunaa K.,ariunaa.k@example.com,41,Japan,Engineering Manager
Ganzorig N.,ganzorig.n@example.org,28,Germany,Backend Developer
Enkhjin M.,enkhjin.m@example.net,33,Mongolia,Business Analyst
Tuguldur Ts.,tuguldur.ts@example.com,25,United States,Junior Developer
Khulan J.,khulan.j@example.org,30,Canada,Product Designer
Bilguun E.,bilguun.e@example.net,36,United Kingdom,Security Engineer
Oyunbileg P.,oyunbileg.p@example.com,27,Australia,Content Strategist
Chingun R.,chingun.r@example.org,39,Singapore,Solutions Architect
Maralmaa L.,maralmaa.l@example.net,23,Mongolia,Intern
Zolboo U.,zolboo.u@example.com,32,France,Fullstack Developer
Uuganzaya A.,uuganzaya.a@example.org,44,Mongolia,IT Director
Bayarmagnai Ch.,bayar.ch@example.net,35,Netherlands,Cloud Architect
Tsolmon V.,tsolmon.v@example.com,29,Sweden,Scrum Master
Dulguun Kh.,dulguun.kh@example.org,28,Mongolia,Mobile Developer
```