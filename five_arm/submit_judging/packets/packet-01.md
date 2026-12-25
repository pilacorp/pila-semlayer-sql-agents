You grade answers that anonymous assistants gave to questions about databases. Work only from this text; use no tools and read no files.

For each question you get the question, the benchmark's hint, its reference SQL and the reference result. Then come several anonymous answers. Each has the answer text and the values the assistant submitted with it. Grade each answer on its own, against the reference result, not against the other answers.

Grade "right" when a person who reads the answer text and the submitted values gets the reference result:
- Judge the final claim. The text and the submitted values count together; when the text states the reference value plainly as the answer, a differently shaped list of submitted values does not make it wrong.
- Rounding, units, number and date format, letter case, order of rows and an equivalent wording of the same thing (French / France, CZE / Czech Republic, Yes / true) do not matter.
- Extra information is fine when the text keeps it apart from the answer (for example a runner-up shown for comparison).
- For a question that asks how many, a complete list without the number is right only if it is clearly presented as the full answer.

Grade "wrong" when the final claim differs from the reference, required items or values are missing, other items are presented as part of the answer, two different answers are offered without choosing, or the assistant says it cannot answer.

Always grade against the reference result, even if you think the reference is mistaken; in that case also set "gold_doubt" to true for that question. Do not guess how an answer was produced and do not let it matter.

Return only JSON lines, one per question, no other text:
{"q": <question id>, "gold_doubt": <true|false>, "grades": {"A": "right|wrong", "B": "right|wrong", ...}}

---

## Question 710
Question: In posts with 1 comment, how many of the comments have 0 score?
Hint: in posts with 1 comment refers to CommentCount = 1;
Reference SQL: SELECT COUNT(T1.id) FROM comments AS T1 INNER JOIN posts AS T2 ON T1.PostId = T2.Id WHERE T2.CommentCount = 1 AND T2.Score = 0
Reference result: 1 row(s): [["2888"]]

[A] text: Among comments attached to posts whose comment count is exactly 1, 10,997 comments have a score of 0 (out of 15,089 such comments).
    submitted values: 1 row(s): [["10997"]]
[B] text: There are 10,997 comments with a score of 0 on posts that have exactly 1 comment.
    submitted values: 1 row(s): [["10997"]]
[C] text: Among posts that have 1 comment (posts.commentcount = 1), 10,997 of their comments have a score of 0 (out of 15,089 comments on such posts). If instead "posts with 1 comment" is based on the actual number of comment rows per post, the figure is 11,000.
    submitted values: 1 row(s): [["10997"]]
[D] text: Among comments attached to posts that have exactly 1 comment, 10,997 comments have a score of 0.
    submitted values: 1 row(s): [["10997"]]
[E] text: Among comments on posts that have exactly 1 comment (posts.commentcount = 1), 10,997 comments have a score of 0.
    submitted values: 1 row(s): [["10997"]]
[F] text: Among posts that have exactly 1 comment (posts.commentcount = 1), 10,997 of their comments have a score of 0.
    submitted values: 1 row(s): [["10997"]]
[G] text: There are 10,997 comments with a score of 0 on posts that have exactly 1 comment.
    submitted values: 1 row(s): [["10997"]]
[H] text: There are 10,997 comments with a score of 0 among posts that have exactly 1 comment (using the posts.commentcount = 1 filter; counting actual comment rows per post gives 11,000).
    submitted values: 1 row(s): [["10997"]]
[I] text: Among comments attached to posts whose comment count is 1 (15,089 such comments), 10,997 have a score of 0.
    submitted values: 1 row(s): [["10997"]]
[J] text: There are 10,997 comments with a score of 0 on posts that have exactly 1 comment (using posts.commentcount = 1, the organisation's definition of a one-comment post).
    submitted values: 1 row(s): [["10997"]]

## Question 1312
Question: What's Angela Sanders's major?
Hint: Angela Sanders is the full name; full name refers to first_name, last_name; major refers to major_name.
Reference SQL: SELECT T2.major_name FROM member AS T1 INNER JOIN major AS T2 ON T1.link_to_major = T2.major_id WHERE T1.first_name = 'Angela' AND T1.last_name = 'Sanders'
Reference result: 1 row(s): [["Business"]]

[A] text: Angela Sanders's major is Business (School of Applied Sciences, Technology and Education, College of Agriculture and Applied Sciences).
    submitted values: 1 row(s): [["Business"]]
[B] text: Angela Sanders's major is Business (School of Applied Sciences, Technology and Education, College of Agriculture and Applied Sciences).
    submitted values: 1 row(s): [["Business"]]
[C] text: Angela Sanders's major is Business (College of Agriculture and Applied Sciences, School of Applied Sciences, Technology and Education).
    submitted values: 1 row(s): [["Business"]]
[D] text: Angela Sanders's major is Business (offered by the School of Applied Sciences, Technology and Education in the College of Agriculture and Applied Sciences).
    submitted values: 1 row(s): [["Business"]]
[E] text: Angela Sanders's major is Business (offered by the School of Applied Sciences, Technology and Education in the College of Agriculture and Applied Sciences).
    submitted values: 1 row(s): [["Business"]]
[F] text: Angela Sanders's major is Business.
    submitted values: 1 row(s): [["Business"]]
[G] text: Angela Sanders's major is Business (offered by the School of Applied Sciences, Technology and Education in the College of Agriculture and Applied Sciences).
    submitted values: 1 row(s): [["Angela Sanders", "Business"]]
[H] text: Angela Sanders's major is Business (College of Agriculture and Applied Sciences, School of Applied Sciences, Technology and Education).
    submitted values: 1 row(s): [["Angela", "Sanders", "Business"]]
[I] text: Angela Sanders's major is Business.
    submitted values: 1 row(s): [["Business"]]
[J] text: Angela Sanders's major is Business (in the College of Agriculture and Applied Sciences).
    submitted values: 1 row(s): [["Business"]]

## Question 72
Question: How many students from the ages of 5 to 17 are enrolled at the State Special School school in Fremont for the 2014-2015 academic year?
Hint: State Special School means EdOpsCode = 'SSS'
Reference SQL: SELECT T1."Enrollment (Ages 5-17)" FROM frpm AS T1 INNER JOIN schools AS T2 ON T1.CDSCode = T2.CDSCode WHERE T2.EdOpsCode = 'SSS' AND T2.City = 'Fremont' AND T1."Academic Year" = '2014-2015'
Reference result: 2 row(s): [["40.0"], ["335.0"]]

[A] text: 375 students aged 5–17 were enrolled at the State Special School(s) located in Fremont during the 2014-2015 academic year (California School for the Blind: 40; California School for the Deaf–Fremont: 335).
    submitted values: 1 row(s): [["375.0"]]
[B] text: 375 students aged 5–17 were enrolled at the State Special School(s) located in Fremont in 2014‑2015 — California School for the Deaf‑Fremont (335) plus California School for the Blind (40).
    submitted values: 1 row(s): [["State Special School - Fremont (2014-2015)", "375.0"]]
[C] text: In Fremont, there are two schools of type "State Special School" in the 2014-2015 academic year: California School for the Blind (40 students ages 5-17) and California School for the Deaf-Fremont (335 students ages 5-17). Total enrollment of students ages 5-17 = 375.
    submitted values: 1 row(s): [["375"]]
[D] text: 375 students aged 5–17 were enrolled in the State Special Schools in Fremont for 2014-2015: California School for the Blind (40) and California School for the Deaf-Fremont (335).
    submitted values: 1 row(s): [["375"]]
[E] text: 375 students aged 5–17 were enrolled at State Special Schools in Fremont in 2014-2015 (California School for the Blind: 40; California School for the Deaf–Fremont: 335).
    submitted values: 1 row(s): [["375"]]
[F] text: 375 students aged 5–17 were enrolled at the State Special School(s) located in Fremont in 2014-2015 — 40 at the California School for the Blind and 335 at the California School for the Deaf–Fremont (both coded EdOps "SSS" / DOC 31, "State Special Schools").
    submitted values: 1 row(s): [["375"]]
[G] text: In the 2014-2015 academic year, the State Special Schools located in Fremont enrolled 375 students aged 5-17: the California School for the Blind (40) and the California School for the Deaf-Fremont (335), totaling 375.
    submitted values: 1 row(s): [["375"]]
[H] text: In the 2014-2015 academic year, 375 students aged 5-17 were enrolled at State Special Schools in Fremont: California School for the Blind (40) and California School for the Deaf-Fremont (335).
    submitted values: 1 row(s): [["375"]]
[I] text: In the 2014-2015 academic year, the two State Special Schools located in Fremont (California School for the Blind: 40 students; California School for the Deaf-Fremont: 335 students) together enrolled 375 students ages 5-17.
    submitted values: 1 row(s): [["375"]]

## Question 1350
Question: What is the status of the event which bought "Post Cards, Posters" on 2019/8/20?
Hint: 'Post Cards, Posters' is an expense description; on 2019/8/20 refers to expense_date = '2019-8-20'; status of event refers to event_status
Reference SQL: SELECT T1.event_status FROM budget AS T1 INNER JOIN expense AS T2 ON T1.budget_id = T2.link_to_budget WHERE T2.expense_description = 'Post Cards, Posters' AND T2.expense_date = '2019-08-20'
Reference result: 1 row(s): [["Closed"]]

[A] text: The expense "Post Cards, Posters" dated 2019-08-20 ($122.06) belongs to the event "Yearly Kickoff" (event date 2019-09-03), and that event's status is "Closed".
    submitted values: 1 row(s): [["Closed"]]
[B] text: The event that bought "Post Cards, Posters" on 2019-08-20 is the "Yearly Kickoff" (2019-09-03), and its status is Closed.
    submitted values: 1 row(s): [["Closed"]]
[C] text: The "Post Cards, Posters" expense on 2019-08-20 belongs to the budget for the event "Yearly Kickoff" (event id recykdvf4LgsyA3wZ), whose status is "Closed" (its budget status is likewise "Closed").
    submitted values: 1 row(s): [["Closed"]]
[D] text: The expense for "Post Cards, Posters" dated 2019-08-20 belongs to the budget for the event "Yearly Kickoff" (event_id recykdvf4LgsyA3wZ), whose status is "Closed".
    submitted values: 1 row(s): [["Closed"]]
[E] text: The event that bought "Post Cards, Posters" on 2019-08-20 (event id recykdvf4LgsyA3wZ) has status "Closed".
    submitted values: 1 row(s): [["Closed"]]
[F] text: The expense "Post Cards, Posters" on 2019-08-20 belongs to the budget line (Advertisement) for the event "Yearly Kickoff" (event date 2019-09-03), whose status is "Closed".
    submitted values: 1 row(s): [["Closed"]]
[G] text: The expense "Post Cards, Posters" on 2019-08-20 is linked to the event "Yearly Kickoff" (event id recykdvf4LgsyA3wZ, event date 2019-09-03), whose status is "Closed". The budget line it belongs to also shows a status of "Closed".
    submitted values: 1 row(s): [["Closed"]]
[H] text: The expense for "Post Cards, Posters" dated 2019-08-20 belongs to the budget category "Advertisement" for the event "Yearly Kickoff" (2019-09-03), whose status is **Closed**.
    submitted values: 1 row(s): [["Closed"]]
[I] text: The "Post Cards, Posters" expense dated 2019-08-20 belongs to the budget for event "recykdvf4LgsyA3wZ" — the Yearly Kickoff (event date 2019-09-03) — whose status is **Closed**.
    submitted values: 1 row(s): [["Closed"]]
[J] text: The "Post Cards, Posters" expense on 2019-08-20 belongs to the budget for the event "Yearly Kickoff" (event_id recykdvf4LgsyA3wZ). Its status is "Closed".
    submitted values: 1 row(s): [["Closed"]]

## Question 733
Question: How many gold-eyed superheroes did Marvel Comics publish?
Hint: gold-eyed refers to colour = 'Gold' where eye_colour_id = colour.id; superheroes that Marvel Comics published refers to publisher_name = 'Marvel Comics'
Reference SQL: SELECT COUNT(T1.id) FROM superhero AS T1 INNER JOIN publisher AS T2 ON T1.publisher_id = T2.id INNER JOIN colour AS T3 ON T1.eye_colour_id = T3.id WHERE T2.publisher_name = 'Marvel Comics' AND T3.colour = 'Gold'
Reference result: 1 row(s): [["2"]]

[A] text: Marvel Comics published 2 gold-eyed superheroes: Molten Man and Vision.
    submitted values: 2 row(s): [["Molten Man"], ["Vision"]]
[B] text: Marvel Comics published 2 gold-eyed superheroes: Molten Man and Vision.
    submitted values: 2 row(s): [["Molten Man"], ["Vision"]]
[C] text: Marvel Comics (publisher id 13) published 2 gold-eyed superheroes: Molten Man and Vision.
    submitted values: 2 row(s): [["Molten Man", "Marvel Comics"], ["Vision", "Marvel Comics"]]
[D] text: 2 — two gold-eyed superheroes were published by Marvel Comics.
    submitted values: 1 row(s): [["2"]]
[E] text: Marvel Comics published 2 gold-eyed superheroes: Molten Man (Mark Raxton) and Vision.
    submitted values: 1 row(s): [["Marvel Comics", "2"]]
[F] text: Marvel Comics published 2 gold-eyed superheroes: Molten Man and Vision.
    submitted values: 1 row(s): [["2"]]
[G] text: Marvel Comics published 2 gold-eyed superheroes: Molten Man (Mark Raxton) and Vision.
    submitted values: 1 row(s): [["2"]]
[H] text: Marvel Comics published 2 gold-eyed superheroes: Molten Man (Mark Raxton) and Vision.
    submitted values: 2 row(s): [["Molten Man", "Mark Raxton"], ["Vision", ""]]
[I] text: Marvel Comics published 2 superheroes with gold eyes: Molten Man (Mark Raxton) and Vision.
    submitted values: 1 row(s): [["2"]]
[J] text: Marvel Comics published 2 gold-eyed superheroes.
    submitted values: 1 row(s): [["2"]]

## Question 781
Question: Provide the heights of the heroes whose eye colours are amber.
Hint: heights of the heroes refers to height_cm; eye colours are amber refers to colour.colour = 'Amber' WHERE eye_colour_id = colour.id;
Reference SQL: SELECT T1.height_cm FROM superhero AS T1 INNER JOIN colour AS T2 ON T1.eye_colour_id = T2.id WHERE T2.colour = 'Amber'
Reference result: 3 row(s): [["178"], ["198"], ["175"]]

[A] text: The heroes with amber eyes are Vixen (175 cm), Lucifer Morningstar (178 cm), and Sabretooth (198 cm). Their heights in cm: 175, 178, 198.
    submitted values: 3 row(s): [["175"], ["178"], ["198"]]
[B] text: Three heroes have amber eyes: Vixen (175 cm), Lucifer Morningstar (178 cm) and Sabretooth (198 cm). Their heights are 175, 178 and 198 cm.
    submitted values: 3 row(s): [["175"], ["178"], ["198"]]
[C] text: The three heroes with amber eye colour have heights of 178 cm, 198 cm and 175 cm.
    submitted values: 3 row(s): [["178"], ["198"], ["175"]]
[D] text: The heroes with amber eye colour have heights: Lucifer Morningstar 178 cm, Sabretooth 198 cm, Vixen 175 cm.
    submitted values: 3 row(s): [["178"], ["198"], ["175"]]
[E] text: There are 3 heroes with amber eye colour. Their heights (in cm) are 175, 178 and 198.
    submitted values: 3 row(s): [["175"], ["178"], ["198"]]
[F] text: The heroes with amber eye colour (colour id 2) have heights of 175 cm (Vixen), 178 cm (Lucifer Morningstar), and 198 cm (Sabretooth).
    submitted values: 3 row(s): [["175"], ["178"], ["198"]]
[G] text: There are 3 heroes with amber eye colour, and their heights are 175 cm, 178 cm and 198 cm.
    submitted values: 3 row(s): [["175"], ["178"], ["198"]]
[H] text: There are three heroes with amber eye colours, and their heights are: Lucifer Morningstar 178 cm, Sabretooth 198 cm, and Vixen 175 cm.
    submitted values: 3 row(s): [["Lucifer Morningstar", "178"], ["Sabretooth", "198"], ["Vixen", "175"]]
[I] text: Three heroes have amber eye colour: Lucifer Morningstar (178 cm), Sabretooth (198 cm) and Vixen (175 cm).
    submitted values: 3 row(s): [["Lucifer Morningstar", "178"], ["Sabretooth", "198"], ["Vixen", "175"]]
[J] text: Three heroes have amber eyes: Lucifer Morningstar (178 cm), Sabretooth (198 cm), and Vixen (175 cm). Their heights are 178, 198 and 175 cm.
    submitted values: 3 row(s): [["178"], ["198"], ["175"]]

## Question 678
Question: Which post by Harvey Motulsky has the most views? Please give the id and title of this post.
Hint: DisplayName = 'Harvey Motulsky'; the most views refer to MAX(ViewCount);
Reference SQL: SELECT T2.Id, T2.Title FROM users AS T1 INNER JOIN posts AS T2 ON T1.Id = T2.OwnerUserId WHERE T1.DisplayName = 'Harvey Motulsky' ORDER BY T2.ViewCount DESC NULLS LAST LIMIT 1
Reference result: 1 row(s): [["109", "Power of Holm's multiple comparison testing compared to others"]]

[A] text: The most-viewed post by Harvey Motulsky (user id 25) is post id 109, titled "Power of Holm's multiple comparison testing compared to others", with 3,980 views.
    submitted values: 1 row(s): [["109", "Power of Holm's multiple comparison testing compared to others", "3980"]]
[B] text: The post by Harvey Motulsky (user id 25) with the most views is post id 109: "Power of Holm's multiple comparison testing compared to others", with 3,980 views.
    submitted values: 1 row(s): [["109", "Power of Holm's multiple comparison testing compared to others"]]
[C] text: The post by Harvey Motulsky with the most views is id 109, titled "Power of Holm's multiple comparison testing compared to others" (3,980 views).
    submitted values: 1 row(s): [["109", "Power of Holm's multiple comparison testing compared to others"]]
[D] text: The post by Harvey Motulsky (user id 25) with the most views is post id 109, "Power of Holm's multiple comparison testing compared to others", with 3,980 views.
    submitted values: 1 row(s): [["109", "Power of Holm's multiple comparison testing compared to others"]]
[E] text: Harvey Motulsky's (user id 25) most-viewed post is post id 109, titled "Power of Holm's multiple comparison testing compared to others", with 3,980 views.
    submitted values: 1 row(s): [["109", "Power of Holm's multiple comparison testing compared to others"]]
[F] text: Harvey Motulsky (user id 25) has a post with the most views: post id 109, titled "Power of Holm's multiple comparison testing compared to others", with 3,980 views.
    submitted values: 1 row(s): [["109", "Power of Holm's multiple comparison testing compared to others", "3980"]]
[G] text: Harvey Motulsky's most-viewed post is id 109, "Power of Holm's multiple comparison testing compared to others" (3,980 views).
    submitted values: 1 row(s): [["109", "Power of Holm's multiple comparison testing compared to others"]]
[H] text: Harvey Motulsky's most-viewed post is id 109, "Power of Holm's multiple comparison testing compared to others", with 3,980 views.
    submitted values: 1 row(s): [["109", "Power of Holm's multiple comparison testing compared to others"]]
[I] text: The post by Harvey Motulsky (user id 25) with the most views is post id 109, titled "Power of Holm's multiple comparison testing compared to others", with 3,980 views.
    submitted values: 1 row(s): [["109", "Power of Holm's multiple comparison testing compared to others", "3980"]]
[J] text: The post by Harvey Motulsky (user id 25) with the most views is post id 109, titled "Power of Holm's multiple comparison testing compared to others", with 3,980 views.
    submitted values: 1 row(s): [["109", "Power of Holm's multiple comparison testing compared to others"]]

## Question 685
Question: Identify the total views on the post 'Computer Game Datasets'. Name the user who posted it last time.
Hint: total views refer to ViewCount; Name the user refers to DisplayName; post 'Computer Game Datasets' refers to Text = 'Computer Game Datasets';
Reference SQL: SELECT T2.ViewCount, T3.DisplayName FROM postHistory AS T1 INNER JOIN posts AS T2 ON T1.PostId = T2.Id INNER JOIN users AS T3 ON T2.LastEditorUserId = T3.Id WHERE T1.Text = 'Computer Game Datasets'
Reference result: 1 row(s): [["1708", "mbq"]]

[A] text: The post "Computer Game Datasets" (post id 8222, shown in the posts table as title "Computer game datasets") has a total of 1,708 views. The most recent post/edit activity on it was made by user id 88, display name "mbq" (the post's last editor; it was originally created by Menno, user id 37).
    submitted values: 1 row(s): [["1708", "mbq"]]
[B] text: The post "Computer game datasets" (post ID 8222) has a total of 1,708 views. The user who last posted/edited it is "mbq" (user ID 88, last edit 2011-03-13 11:54:19); the original owner was "Menno" (user ID 37).
    submitted values: 2 row(s): [["total_views", "1708"], ["last_posted_by", "mbq"]]
[C] text: The post "Computer game datasets" (post id 8222, owner Menno) has 1708 total views. The last user to act on it — the latest post-history entry (revision/close at 2011-03-13 11:54:36) and also the recorded last editor — is user id 88, "mbq".
    submitted values: 1 row(s): [["Computer game datasets", "1708", "mbq"]]
[D] text: The post 'Computer Game Datasets' (post id 8222, now titled "Computer game datasets") has 1,708 total views. The last user to touch it was mbq (user id 88), who edited the title last on 2011-03-13; the original poster was Menno (user id 37).
    submitted values: 1 row(s): [["1708", "mbq"]]
[E] text: The post titled 'Computer Game Datasets' (post id 8222, now shown as "Computer game datasets") has a total of 1,708 views. The last user to post/edit it was "mbq" (user id 88, last edit 2011-03-13 11:54); the original poster was "Menno" (user id 37).
    submitted values: 1 row(s): [["1708", "mbq"]]
[F] text: The post 'Computer Game Datasets' (post ID 8222, originally titled "Computer Game Datasets" and now shown as "Computer game datasets") has a total of 1,708 views. It was posted by user "Menno" (user ID 37), who is the owner/poster recorded for that post (the title text 'Computer Game Datasets' in the post history was also submitted by Menno).
    submitted values: 1 row(s): [["1708", "Menno"]]
[G] text: The post "Computer game datasets" (post id 8222) has a total view count of 1708. The user who posted/last acted on it is mbq (user id 88), who is also the last editor; the original owner is Menno (user id 37).
    submitted values: 1 row(s): [["1708", "mbq"]]
[H] text: The post 'Computer game datasets' (post id 8222) has a total view count of 1708. The user who last acted on it (last editor / last post-history entry, user id 88) is "mbq".
    submitted values: 1 row(s): [["1708", "mbq"]]
[I] text: The post 'Computer Game Datasets' (post id 8222, stored title "Computer game datasets") has a total of 1,708 views. The user who posted it last is "mbq" (user id 88).
    submitted values: 1 row(s): [["1708", "mbq"]]
[J] text: The post 'Computer game datasets' (post id 8222) has 1708 total views. The last user to act on it (its most recent edit, 2011-03-13 11:54) was mbq (user id 88); the original poster was Menno (user id 37).
    submitted values: 1 row(s): [["1708", "mbq"]]

## Question 45
Question: What is the average writing score of each of the schools managed by Ricci Ulrich? List the schools and the corresponding average writing scores.
Hint: Usually, administrators manage the school stuff.
Reference SQL: SELECT T2.School, T1.AvgScrWrite FROM satscores AS T1 INNER JOIN schools AS T2 ON T1.cds = T2.CDSCode WHERE T2.AdmFName1 = 'Ricci' AND T2.AdmLName1 = 'Ulrich'
Reference result: 1 row(s): [["Buchanan High", "507"]]

[A] text: Ricci Ulrich is the administrator of one school: Buchanan High (Clovis Unified, Fresno). Its average SAT writing score is 507. So the answer is a single row: Buchanan High — 507.
    submitted values: 1 row(s): [["Buchanan High", "507"]]
[B] text: Ricci Ulrich manages one school: Buchanan High, whose average SAT writing score is 507.
    submitted values: 1 row(s): [["Buchanan High", "507"]]
[C] text: Only one school is managed by Ricci Ulrich (listed as administrator first name "Ricci", last name "Ulrich"): Buchanan High. Its average SAT writing score is 507.
    submitted values: 1 row(s): [["Buchanan High", "507"]]
[D] text: Ricci Ulrich is the administrator of only one school: Buchanan High (Clovis Unified district), whose average SAT writing score is 507.
    submitted values: 1 row(s): [["Buchanan High", "507"]]
[E] text: Ricci Ulrich manages only one school — Buchanan High (Clovis Unified). Its average SAT writing score is 507.
    submitted values: 1 row(s): [["Buchanan High", "507"]]
[F] text: Ricci Ulrich manages only one school — Buchanan High (CDSCode 10621171030501) — and its average SAT writing score is 507.
    submitted values: 1 row(s): [["Buchanan High", "507"]]
[G] text: Ricci Ulrich (administrator at Clovis Unified) manages only one school: Buchanan High, whose average SAT writing score is 507.
    submitted values: 1 row(s): [["Buchanan High", "507"]]
[H] text: Only one school is managed by Ricci Ulrich: Buchanan High. Its average SAT writing score (avgscrwrite) is 507.
    submitted values: 1 row(s): [["Buchanan High", "507"]]
[I] text: Ricci Ulrich manages one school: Buchanan High (CDS code 10621171030501, Clovis Unified). Its average SAT writing score is 507.
    submitted values: 1 row(s): [["Buchanan High", "507"]]

## Question 40
Question: What is the telephone number for the school with the lowest average score in reading in Fresno Unified?
Hint: Fresno Unified is a name of district;
Reference SQL: SELECT T2.Phone FROM satscores AS T1 INNER JOIN schools AS T2 ON T1.cds = T2.CDSCode WHERE T2.District = 'Fresno Unified' AND NOT T1.AvgScrRead IS NULL ORDER BY T1.AvgScrRead ASC NULLS FIRST LIMIT 1
Reference result: 1 row(s): [["(559) 248-5100"]]

[A] text: The school in the Fresno Unified district with the lowest average SAT reading score is McLane High (avgscrread = 370), and its telephone number is (559) 248-5100.
    submitted values: 1 row(s): [["(559) 248-5100"]]
[B] text: The Fresno Unified school with the lowest average SAT reading score is McLane High (avgscrread = 370), and its telephone number is (559) 248-5100.
    submitted values: 1 row(s): [["(559) 248-5100"]]
[C] text: The school in Fresno Unified with the lowest average SAT reading score is McLane High (avg score reading = 370), and its telephone number is (559) 248-5100.
    submitted values: 1 row(s): [["(559) 248-5100"]]
[D] text: The school with the lowest average reading score in Fresno Unified is McLane High (average reading score 370). Its telephone number is (559) 248-5100.
    submitted values: 1 row(s): [["McLane High", "(559) 248-5100"]]
[E] text: The school in Fresno Unified with the lowest average SAT reading score is McLane High (average reading score 370). Its telephone number is (559) 248-5100.
    submitted values: 1 row(s): [["(559) 248-5100"]]
[F] text: McLane High (CDS 10621661034214) has the lowest average reading score in Fresno Unified at 370, and its telephone number is (559) 248-5100.
    submitted values: 1 row(s): [["McLane High", "(559) 248-5100", "370"]]
[G] text: The school with the lowest average reading SAT score in Fresno Unified is McLane High (average reading score 370), and its telephone number is (559) 248-5100.
    submitted values: 1 row(s): [["McLane High", "(559) 248-5100"]]
[H] text: (559) 248-5100 — McLane High has the lowest average reading score (370) among Fresno Unified schools reporting SAT scores.
    submitted values: 1 row(s): [["(559) 248-5100"]]
[I] text: The school with the lowest average SAT reading score in Fresno Unified is McLane High (average reading score 370), and its telephone number is (559) 248-5100.
    submitted values: 1 row(s): [["McLane High", "(559) 248-5100"]]
[J] text: The school with the lowest average reading score in Fresno Unified is McLane High (average reading score 370), and its telephone number is (559) 248-5100.
    submitted values: 1 row(s): [["(559) 248-5100"]]

## Question 1405
Question: Calculate the amount budgeted for 'April Speaker' event. List all the budgeted categories for said event in an ascending order based on their amount budgeted.
Hint: 'April Speaker' is an event name; amount budgeted refers to SUM(amount); budget categories refers to category
Reference SQL: SELECT T2.category, SUM(T2.amount) FROM event AS T1 INNER JOIN budget AS T2 ON T1.event_id = T2.link_to_event WHERE T1.event_name = 'April Speaker' GROUP BY T2.category ORDER BY SUM(T2.amount) ASC
Reference result: 4 row(s): [["Parking", "10"], ["Speaker Gifts", "25"], ["Advertisement", "75"], ["Food", "150"]]

[A] text: The total amount budgeted for the 'April Speaker' event is $260. The budgeted categories, listed in ascending order by amount budgeted, are: Parking ($10), Speaker Gifts ($25), Advertisement ($75), and Food ($150).
    submitted values: 4 row(s): [["Parking", "10"], ["Speaker Gifts", "25"], ["Advertisement", "75"], ["Food", "150"]]
[B] text: The 'April Speaker' event has a total budget of $260 across 4 categories. Ordered ascending by amount budgeted: Parking ($10), Speaker Gifts ($25), Advertisement ($75), Food ($150).
    submitted values: 4 row(s): [["Parking", "10"], ["Speaker Gifts", "25"], ["Advertisement", "75"], ["Food", "150"]]
[C] text: The 'April Speaker' event has a total of $260 budgeted. Its budgeted categories, in ascending order of amount budgeted, are: Parking ($10), Speaker Gifts ($25), Advertisement ($75), Food ($150).
    submitted values: 4 row(s): [["Parking", "10"], ["Speaker Gifts", "25"], ["Advertisement", "75"], ["Food", "150"]]
[D] text: The 'April Speaker' event (event id rec2mJrCofveboaz6) has a total budgeted amount of 260. Its budgeted categories, ordered ascending by amount budgeted, are: Parking (10), Speaker Gifts (25), Advertisement (75), and Food (150).
    submitted values: 4 row(s): [["Parking", "10"], ["Speaker Gifts", "25"], ["Advertisement", "75"], ["Food", "150"]]
[E] text: The 'April Speaker' event has 4 budgeted categories totalling 260 (all currently unspent, event status "Planning"). Listed in ascending order of amount budgeted: Parking 10, Speaker Gifts 25, Advertisement 75, Food 150. Total budgeted = 260.
    submitted values: 5 row(s): [["Parking", "10"], ["Speaker Gifts", "25"], ["Advertisement", "75"], ["Food", "150"], ["Total", "260"]]
[F] text: The 'April Speaker' event (2020-04-21) has a total budgeted amount of $260, spread over 4 categories. Listed in ascending order of amount budgeted: Parking — $10; Speaker Gifts — $25; Advertisement — $75; Food — $150.
    submitted values: 4 row(s): [["Parking", "10"], ["Speaker Gifts", "25"], ["Advertisement", "75"], ["Food", "150"]]
[G] text: The total amount budgeted for the 'April Speaker' event is $260. The budgeted categories in ascending order of amount are: Parking ($10), Speaker Gifts ($25), Advertisement ($75), Food ($150).
    submitted values: 4 row(s): [["Parking", "10"], ["Speaker Gifts", "25"], ["Advertisement", "75"], ["Food", "150"]]
[H] text: The total amount budgeted for the 'April Speaker' event is $260. Its budgeted categories, in ascending order by amount budgeted, are: Parking ($10), Speaker Gifts ($25), Advertisement ($75), and Food ($150).
    submitted values: 4 row(s): [["Parking", "10"], ["Speaker Gifts", "25"], ["Advertisement", "75"], ["Food", "150"]]
[I] text: The 'April Speaker' event has 4 budgeted categories totalling $260: Parking $10, Speaker Gifts $25, Advertisement $75, Food $150 (listed in ascending order of amount budgeted).
    submitted values: 4 row(s): [["Parking", "10"], ["Speaker Gifts", "25"], ["Advertisement", "75"], ["Food", "150"]]
[J] text: The 'April Speaker' event has 4 budgeted categories totaling 260 in budgeted amount. Ascending by amount budgeted: Parking – 10; Speaker Gifts – 25; Advertisement – 75; Food – 150. Total budgeted: 260.
    submitted values: 5 row(s): [["Parking", "10"], ["Speaker Gifts", "25"], ["Advertisement", "75"], ["Food", "150"], ["Total", "260"]]

## Question 945
Question: How many circuits are there in Adelaide, Australia?
Hint: Australia is the country; Melbourne is the location of circuit;
Reference SQL: SELECT COUNT(circuitId) FROM circuits WHERE location = 'Adelaide' AND country = 'Australia'
Reference result: 1 row(s): [["1"]]

[A] text: There is 1 circuit in Adelaide, Australia: the Adelaide Street Circuit (circuitid 29).
    submitted values: 1 row(s): [["Adelaide Street Circuit", "1"]]
[B] text: There is 1 circuit in Adelaide, Australia (location "Adelaide", country "Australia").
    submitted values: 1 row(s): [["1"]]
[C] text: There is 1 circuit in Adelaide, Australia: the Adelaide Street Circuit (circuitid 29).
    submitted values: 1 row(s): [["1"]]
[D] text: There is 1 circuit in Adelaide, Australia — the Adelaide Street Circuit.
    submitted values: 1 row(s): [["Adelaide Street Circuit", "1"]]
[E] text: There is 1 circuit in Adelaide, Australia — the Adelaide Street Circuit (circuitId 29).
    submitted values: 1 row(s): [["1"]]
[F] text: There is 1 circuit in Adelaide, Australia: the Adelaide Street Circuit (circuitid 29, located at latitude -34.9272, longitude 138.617).
    submitted values: 1 row(s): [["1"]]
[G] text: There is 1 circuit in Adelaide, Australia — the Adelaide Street Circuit (circuitid 29).
    submitted values: 1 row(s): [["1"]]
[H] text: There is 1 circuit in Adelaide, Australia — the Adelaide Street Circuit (circuitId 29).
    submitted values: 1 row(s): [["1"]]
[I] text: There is 1 circuit in Adelaide, Australia — the Adelaide Street Circuit (circuitId 29).
    submitted values: 1 row(s): [["1"]]
[J] text: There is 1 circuit in Adelaide, Australia: the Adelaide Street Circuit (circuitid 29, circuitref "adelaide").
    submitted values: 1 row(s): [["29", "adelaide", "Adelaide Street Circuit", "Adelaide", "Australia"]]

## Question 189
Question: Name the account numbers of female clients who are oldest and have lowest average salary?
Hint: Female refers to 'F' in the gender; A11 contains information about average salary
Reference SQL: SELECT T3.account_id FROM client AS T1 INNER JOIN district AS T2 ON T1.district_id = T2.district_id INNER JOIN account AS T3 ON T2.district_id = T3.district_id INNER JOIN disp AS T4 ON T1.client_id = T4.client_id AND T4.account_id = T3.account_id WHERE T1.gender = 'F' ORDER BY T1.birth_date ASC NULLS FIRST, T2.A11 ASC NULLS FIRST LIMIT 1
Reference result: 1 row(s): [["1743"]]

[A] text: The district with the lowest average salary is district 67 (Bruntal, average salary 8110). Among female clients living there, the oldest is client 3888 (born 1916-10-27), who holds disposition type DISPONENT on account 3214. So the account number is 3214. (Note: if instead one takes the oldest female client overall — client 2115, born 1914-03-01 — her account is 1743, but her district's average salary is 8541, not the lowest.)
    submitted values: 1 row(s): [["3214"]]
[B] text: The lowest average salary of any district is in Bruntal (a11 = 8110). The oldest female client in that district is client 3888 (born 1916-10-27), and her account number is 3214.
    submitted values: 1 row(s): [["3214"]]
[C] text: Account number 3214. The district with the lowest average salary (a11 = 8110, Bruntal, district_id 67) contains the oldest female client, client_id 3888 (born 1916-10-27), whose account is 3214.
    submitted values: 1 row(s): [["3214"]]
[D] text: The lowest average salary among female clients' districts is 8110 (district Bruntal, district_id 67). The oldest female client there is client 3888 (born 1916-10-27), and her account number is 3214.
    submitted values: 1 row(s): [["3214"]]
[E] text: The oldest female client among those living in the district with the lowest average salary (Bruntal, average salary 8110) is client 3888, born 1916-10-27. Her account number is 3214.
    submitted values: 1 row(s): [["3214"]]
[F] text: Account 3214. Among female clients, the district with the lowest average salary (a11 = 8110, district 67) contains client 3888, born 1916-10-27 — the oldest female client in that district — and her disposition (disp_id 3888, type DISPONENT) links her to account 3214.
    submitted values: 1 row(s): [["3214"]]
[G] text: Account 3214. The district with the lowest average salary (a11 = 8110) is Bruntal (district_id 67); among female clients living there, the oldest is client 3888 (born 1916-10-27), who holds account 3214.
    submitted values: 1 row(s): [["3214"]]
[H] text: Account 3214. Among female clients, the lowest district average salary (a11 = 8110, district 67) belongs to client 3888 (born 1916-10-27), who is also the oldest female client in that district; her account number is 3214.
    submitted values: 1 row(s): [["3214"]]
[I] text: The lowest average salary among districts is 8110 (district 67). The oldest female client in that district is client_id 3888 (born 1916-10-27). Her account number is 3214.
    submitted values: 1 row(s): [["3214"]]

## Question 422
Question: What is the language of the card with the multiverse number 149934?
Hint: multiverse number 149934 refers to multiverseid = 149934;
Reference SQL: SELECT language FROM foreign_data WHERE multiverseid = 149934
Reference result: 1 row(s): [["French"]]

[A] text: The card with multiverse number 149934 (Élu de l'Ancêtre / Ancestor's Chosen) is in French.
    submitted values: 1 row(s): [["French"]]
[B] text: The card with multiverse ID 149934 ("Élu de l'Ancêtre") is in **French**.
    submitted values: 1 row(s): [["French"]]
[C] text: The card with multiverse number 149934 ("Élu de l'Ancêtre", the French printing of Ancestor's Chosen) is in **French**.
    submitted values: 1 row(s): [["French"]]
[D] text: The card with multiverse number 149934 ("Élu de l'Ancêtre") is in French.
    submitted values: 1 row(s): [["French"]]
[E] text: The card with multiverse number 149934 ("Élu de l'Ancêtre", the French printing of Ancestor's Chosen) is in the foreign_data table with language **French**.
    submitted values: 1 row(s): [["French"]]
[F] text: The card with multiverse number 149934 (Élu de l'Ancêtre) is in French.
    submitted values: 1 row(s): [["French"]]
[G] text: The card with multiverse number 149934 is in French (foreign-language printing named "Élu de l'Ancêtre").
    submitted values: 1 row(s): [["French"]]
[H] text: The card with multiverse number 149934 is in French (its foreign name is "Élu de l'Ancêtre").
    submitted values: 1 row(s): [["French"]]
[I] text: The card with multiverse ID 149934 is in French (French printing of "Élu de l'Ancêtre").
    submitted values: 1 row(s): [["French"]]
[J] text: The card with multiverse number 149934 is a French printing ("Élu de l'Ancêtre"), so its language is French.
    submitted values: 1 row(s): [["French"]]

## Question 409
Question: Indicates the number of cards with pre-modern format, ruling text "This is a triggered mana ability." that do not have multiple faces.
Hint: pre-modern format refers to format = 'premodern' ;do not have multiple faces refers to side IS NULL
Reference SQL: SELECT COUNT(T1.id) FROM cards AS T1 INNER JOIN legalities AS T2 ON T1.uuid = T2.uuid INNER JOIN rulings AS T3 ON T1.uuid = T3.uuid WHERE T2.format = 'premodern' AND T3.text = 'This is a triggered mana ability.' AND T1.Side IS NULL
Reference result: 1 row(s): [["16"]]

[A] text: There are 16 cards (printings in the cards table) that are legal in the premodern format, have a ruling with the text "This is a triggered mana ability.", and are single-faced (no otherfaceids / normal layout). They correspond to just two distinct card names: Mana Flare (12 printings) and Overgrowth (4 printings).
    submitted values: 1 row(s): [["16"]]
[B] text: There are 16 cards (printings) that are legal in pre-modern format, have the ruling "This is a triggered mana ability.", and are single-faced (no other face ids): 13 printings of Mana Flare and 3 of Overgrowth.
    submitted values: 1 row(s): [["16"]]
[C] text: 16 cards are legal in the premodern format, have the ruling text "This is a triggered mana ability.", and do not have multiple faces (side is null). These are printings of Mana Flare and Overgrowth.
    submitted values: 1 row(s): [["16"]]
[D] text: There are 16 cards that are legal in the pre-modern (premodern) format, have a ruling with the text "This is a triggered mana ability.", and do not have multiple faces (no side value). They are printings of Overgrowth and Mana Flare across various sets.
    submitted values: 1 row(s): [["16"]]
[E] text: There are 16 cards in the premodern format (legalities premodern_format = true) whose rulings text is exactly "This is a triggered mana ability." and which do not have multiple faces (no side).
    submitted values: 1 row(s): [["16"]]
[F] text: 16 cards are legal in the premodern format, have the ruling text "This is a triggered mana ability.", and do not have multiple faces (side IS NULL).
    submitted values: 1 row(s): [["16"]]
[G] text: 16 cards are legal in the premodern format, have the ruling text "This is a triggered mana ability." and are single-faced (layout 'normal', no other face ids). These are the 12 printings of Mana Flare and 4 printings of Overgrowth.
    submitted values: 1 row(s): [["16"]]
[H] text: 16 card printings (Mana Flare and Overgrowth, across their pre-modern-legal printings) are legal in premodern, have the ruling "This is a triggered mana ability.", and have no second face (side IS NULL). Note: these 16 printings correspond to 2 distinct card names.
    submitted values: 1 row(s): [["16"]]
[I] text: 16 cards. All cards whose rulings text is exactly "This is a triggered mana ability." and that are legal in the premodern format are single-faced (layout "normal", no other face ids): the printings of Mana Flare (12) and Overgrowth (4).
    submitted values: 1 row(s): [["16"]]
[J] text: 16 cards. (These are the Mana Flare and Overgrowth printings whose ruling text is "This is a triggered mana ability."; all have a "Legal" premodern legality and an empty side, so none are multi-faced.)
    submitted values: 1 row(s): [["16"]]
