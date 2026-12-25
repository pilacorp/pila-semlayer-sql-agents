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

## Question 782
Question: List the heroes' names whose eyes and hair colours are both black.
Hint: heroes' names refers to superhero_name; eyes and hair colours are both black refers to eye_colour_id AND hair_colour_id WHERE colour.colour = 'Black';
Reference SQL: SELECT T1.superhero_name FROM superhero AS T1 INNER JOIN colour AS T2 ON T1.eye_colour_id = T2.id AND T1.hair_colour_id = T2.id WHERE T2.colour = 'Black'
Reference result: 11 row(s): [["Armor"], ["Atom Girl"], ["Bizarro"], ["Galactus"], ["General Zod"], ["Match"], ["Negasonic Teenage Warhead"], ["Phantom Stranger"], ["Shadow Lass"], ["Sinestro"], ["Vulcan"]]

[A] text: Heroes whose eye colour and hair colour are both black: Armor, Atom Girl, Bizarro, Galactus, General Zod, Match, Negasonic Teenage Warhead, Phantom Stranger, Shadow Lass, Sinestro, Vulcan (11 total).
    submitted values: 11 row(s): [["Armor"], ["Atom Girl"], ["Bizarro"], ["Galactus"], ["General Zod"], ["Match"], ["Negasonic Teenage Warhead"], ["Phantom Stranger"], ["Shadow Lass"], ["Sinestro"], ["Vulcan"]]
[B] text: 11 heroes have both black eyes and black hair: Armor, Atom Girl, Bizarro, Galactus, General Zod, Match, Negasonic Teenage Warhead, Phantom Stranger, Shadow Lass, Sinestro, and Vulcan.
    submitted values: 11 row(s): [["Armor"], ["Atom Girl"], ["Bizarro"], ["Galactus"], ["General Zod"], ["Match"], ["Negasonic Teenage Warhead"], ["Phantom Stranger"], ["Shadow Lass"], ["Sinestro"], ["Vulcan"]]
[C] text: There are 11 heroes with black eyes and black hair: Armor, Atom Girl, Bizarro, Galactus, General Zod, Match, Negasonic Teenage Warhead, Phantom Stranger, Shadow Lass, Sinestro, and Vulcan.
    submitted values: 11 row(s): [["Armor"], ["Atom Girl"], ["Bizarro"], ["Galactus"], ["General Zod"], ["Match"], ["Negasonic Teenage Warhead"], ["Phantom Stranger"], ["Shadow Lass"], ["Sinestro"], ["Vulcan"]]
[D] text: 11 heroes have both black eyes and black hair: Armor, Atom Girl, Bizarro, Galactus, General Zod, Match, Negasonic Teenage Warhead, Phantom Stranger, Shadow Lass, Sinestro, Vulcan.
    submitted values: 11 row(s): [["Armor"], ["Atom Girl"], ["Bizarro"], ["Galactus"], ["General Zod"], ["Match"], ["Negasonic Teenage Warhead"], ["Phantom Stranger"], ["Shadow Lass"], ["Sinestro"], ["Vulcan"]]
[E] text: The heroes with both black eyes and black hair are: Armor, Atom Girl, Bizarro, Galactus, General Zod, Match, Negasonic Teenage Warhead, Phantom Stranger, Shadow Lass, Sinestro, and Vulcan (11 heroes).
    submitted values: 11 row(s): [["Armor"], ["Atom Girl"], ["Bizarro"], ["Galactus"], ["General Zod"], ["Match"], ["Negasonic Teenage Warhead"], ["Phantom Stranger"], ["Shadow Lass"], ["Sinestro"], ["Vulcan"]]
[F] text: 11 heroes have both black eyes and black hair: Armor, Atom Girl, Bizarro, Galactus, General Zod, Match, Negasonic Teenage Warhead, Phantom Stranger, Shadow Lass, Sinestro, and Vulcan.
    submitted values: 11 row(s): [["Armor"], ["Atom Girl"], ["Bizarro"], ["Galactus"], ["General Zod"], ["Match"], ["Negasonic Teenage Warhead"], ["Phantom Stranger"], ["Shadow Lass"], ["Sinestro"], ["Vulcan"]]
[G] text: 11 heroes have both black eyes and black hair: Armor, Atom Girl, Bizarro, Galactus, General Zod, Match, Negasonic Teenage Warhead, Phantom Stranger, Shadow Lass, Sinestro, and Vulcan.
    submitted values: 11 row(s): [["Armor"], ["Atom Girl"], ["Bizarro"], ["Galactus"], ["General Zod"], ["Match"], ["Negasonic Teenage Warhead"], ["Phantom Stranger"], ["Shadow Lass"], ["Sinestro"], ["Vulcan"]]
[H] text: Eleven superheroes have both black eyes and black hair: Armor (Hisako Ichiki), Atom Girl (Salu Digby), Bizarro, Galactus, General Zod (Dru-Zod), Match (Kent Connor), Negasonic Teenage Warhead, Phantom Stranger, Shadow Lass, Sinestro (Thaal Sinestro), and Vulcan (Gabriel Summers).
    submitted values: 11 row(s): [["Armor"], ["Atom Girl"], ["Bizarro"], ["Galactus"], ["General Zod"], ["Match"], ["Negasonic Teenage Warhead"], ["Phantom Stranger"], ["Shadow Lass"], ["Sinestro"], ["Vulcan"]]
[I] text: 11 heroes have both black eyes and black hair: Armor, Atom Girl, Bizarro, Galactus, General Zod, Match, Negasonic Teenage Warhead, Phantom Stranger, Shadow Lass, Sinestro, and Vulcan.
    submitted values: 11 row(s): [["Armor"], ["Atom Girl"], ["Bizarro"], ["Galactus"], ["General Zod"], ["Match"], ["Negasonic Teenage Warhead"], ["Phantom Stranger"], ["Shadow Lass"], ["Sinestro"], ["Vulcan"]]
[J] text: 11 superheroes have both black eyes and black hair: Armor, Atom Girl, Bizarro, Galactus, General Zod, Match, Negasonic Teenage Warhead, Phantom Stranger, Shadow Lass, Sinestro, and Vulcan.
    submitted values: 11 row(s): [["Armor"], ["Atom Girl"], ["Bizarro"], ["Galactus"], ["General Zod"], ["Match"], ["Negasonic Teenage Warhead"], ["Phantom Stranger"], ["Shadow Lass"], ["Sinestro"], ["Vulcan"]]

## Question 737
Question: What is Copycat's race?
Hint: Copycat is the superhero_name;
Reference SQL: SELECT T2.race FROM superhero AS T1 INNER JOIN race AS T2 ON T1.race_id = T2.id WHERE T1.superhero_name = 'Copycat'
Reference result: 1 row(s): [["Mutant"]]

[A] text: Copycat's race is Mutant.
    submitted values: 1 row(s): [["Mutant"]]
[B] text: Copycat's race is Mutant.
    submitted values: 1 row(s): [["Mutant"]]
[C] text: Copycat (Vanessa Carlysle) is a Mutant.
    submitted values: 1 row(s): [["Mutant"]]
[D] text: Copycat's race is Mutant.
    submitted values: 1 row(s): [["Mutant"]]
[E] text: Copycat's race is Mutant.
    submitted values: 1 row(s): [["Mutant"]]
[F] text: Copycat's race is Mutant.
    submitted values: 1 row(s): [["Mutant"]]
[G] text: Copycat's race is Mutant.
    submitted values: 1 row(s): [["Mutant"]]
[H] text: Copycat's race is Mutant.
    submitted values: 1 row(s): [["Mutant"]]
[I] text: Copycat's race is Mutant.
    submitted values: 1 row(s): [["Mutant"]]
[J] text: Copycat's race is Mutant.
    submitted values: 1 row(s): [["Mutant"]]

## Question 1238
Question: Among the patients who were diagnosed with SLE, who is the oldest with normal hemoglobin level. Provide the ID and sex.
Hint: diagnosed with SLE refers to Diagnosis = 'SLE'; The larger the birthday value, the younger the person is, and vice versa; normal hemoglobin level refers to 10 < HGB < 17;
Reference SQL: SELECT T1.ID, T1.SEX FROM Patient AS T1 INNER JOIN Laboratory AS T2 ON T1.ID = T2.ID WHERE T1.Diagnosis = 'SLE' AND T2.HGB > 10 AND T2.HGB < 17 ORDER BY T1.Birthday ASC NULLS FIRST LIMIT 1
Reference result: 1 row(s): [["4792723", "F"]]

[A] text: The oldest SLE-diagnosed patient with a normal hemoglobin level is patient ID 4792723, who is female (F), born 1920-05-09.
    submitted values: 1 row(s): [["4792723", "F"]]
[B] text: The oldest SLE patient with a normal hemoglobin level (10 < hgb < 17) is patient 4792723, sex F (female), born 1920-05-09.
    submitted values: 1 row(s): [["4792723", "F"]]
[C] text: The oldest patient diagnosed with SLE who has a normal hemoglobin level (10 < hgb < 17) is patient ID 4792723, sex F (female), born 1920-05-09.
    submitted values: 1 row(s): [["4792723", "F"]]
[D] text: The oldest patient diagnosed with SLE who has a normal hemoglobin level is patient ID 4792723, sex F (female). She was born 1920-05-09 and her hemoglobin measurements include normal values (12.3 and 12.7 g/dL, within the normal female range of about 12-16 g/dL).
    submitted values: 1 row(s): [["4792723", "F"]]
[E] text: The oldest SLE-diagnosed patient with a normal hemoglobin level (10 < HGB < 17) is patient ID 4792723, who is female (F), born 1920-05-09.
    submitted values: 1 row(s): [["4792723", "F"]]
[F] text: The oldest SLE patient with a normal hemoglobin level is patient ID 4792723 (born 1920-05-09), who is Female (F). Her laboratory hemoglobin values (11.6–12.7 g/dL) are all within the normal range.
    submitted values: 1 row(s): [["4792723", "F"]]
[G] text: The oldest SLE-diagnosed patient with a normal hemoglobin level (10 < HGB < 17) is patient ID 4792723, who is female (F), born 1920-05-09.
    submitted values: 1 row(s): [["4792723", "F"]]
[H] text: Patient ID 4792723 (born 1920-05-09) is the oldest patient diagnosed with SLE who has a normal hemoglobin level (hgb 12.7 / 12.3 g/dL, within the normal 12–16 range). Sex: F (female).
    submitted values: 1 row(s): [["4792723", "F"]]

## Question 950
Question: Please list the constructor names with 0 points at race 291.
Hint: race at 291 refers to raceID = 291;
Reference SQL: SELECT T2.name FROM constructorStandings AS T1 INNER JOIN constructors AS T2 ON T1.constructorId = T2.constructorId WHERE T1.points = 0 AND T1.raceId = 291
Reference result: 6 row(s): [["Ligier"], ["Jordan"], ["Larrousse"], ["Brabham"], ["Dallara"], ["Minardi"]]

[A] text: At race 291, 11 constructors scored 0 points (per the constructor results totals, confirmed by summing driver results): Brabham, Dallara, Fondmetal, Jordan, Larrousse, Ligier, March, McLaren, Minardi, Team Lotus, and Tyrrell.
    submitted values: 11 row(s): [["Brabham"], ["Dallara"], ["Fondmetal"], ["Jordan"], ["Larrousse"], ["Ligier"], ["March"], ["McLaren"], ["Minardi"], ["Team Lotus"], ["Tyrrell"]]
[B] text: At race 291, the constructors that scored 0 points in the constructor results were: Brabham, Dallara, Fondmetal, Jordan, Larrousse, Ligier, March, McLaren, Minardi, Team Lotus and Tyrrell (11 constructors). The remaining entrants at that race (Benetton, Ferrari, Footwork and Williams) scored points.
    submitted values: 11 row(s): [["Brabham"], ["Dallara"], ["Fondmetal"], ["Jordan"], ["Larrousse"], ["Ligier"], ["March"], ["McLaren"], ["Minardi"], ["Team Lotus"], ["Tyrrell"]]
[C] text: Eleven constructors scored 0 points at race 291: Brabham, Dallara, Fondmetal, Jordan, Larrousse, Ligier, March, McLaren, Minardi, Team Lotus and Tyrrell.
    submitted values: 11 row(s): [["Brabham", "0.0"], ["Dallara", "0.0"], ["Fondmetal", "0.0"], ["Jordan", "0.0"], ["Larrousse", "0.0"], ["Ligier", "0.0"], ["March", "0.0"], ["McLaren", "0.0"], ["Minardi", "0.0"], ["Team Lotus", "0.0"], ["Tyrrell", "0.0"]]
[D] text: Constructors with 0 points at race 291 (from constructorresults): Brabham, Dallara, Fondmetal, Jordan, Larrousse, Ligier, March, McLaren, Minardi, Team Lotus, Tyrrell.
    submitted values: 11 row(s): [["Brabham"], ["Dallara"], ["Fondmetal"], ["Jordan"], ["Larrousse"], ["Ligier"], ["March"], ["McLaren"], ["Minardi"], ["Team Lotus"], ["Tyrrell"]]
[E] text: Eleven constructors scored 0 points at race 291: Brabham, Dallara, Fondmetal, Jordan, Larrousse, Ligier, March, McLaren, Minardi, Team Lotus and Tyrrell.
    submitted values: 11 row(s): [["Brabham"], ["Dallara"], ["Fondmetal"], ["Jordan"], ["Larrousse"], ["Ligier"], ["March"], ["McLaren"], ["Minardi"], ["Team Lotus"], ["Tyrrell"]]
[F] text: At race 291, 11 constructors scored 0 points: Brabham, Dallara, Fondmetal, Jordan, Larrousse, Ligier, March, McLaren, Minardi, Team Lotus and Tyrrell. (Benetton, Ferrari, Footwork and Williams scored points.)
    submitted values: 11 row(s): [["Brabham"], ["Dallara"], ["Fondmetal"], ["Jordan"], ["Larrousse"], ["Ligier"], ["March"], ["McLaren"], ["Minardi"], ["Team Lotus"], ["Tyrrell"]]
[G] text: At race 291 (1992 Brazilian Grand Prix), the constructors with 0 points were: Brabham, Dallara, Fondmetal, Jordan, Larrousse, Ligier, March, McLaren, Minardi, Team Lotus, and Tyrrell (11 constructors).
    submitted values: 11 row(s): [["Brabham"], ["Dallara"], ["Fondmetal"], ["Jordan"], ["Larrousse"], ["Ligier"], ["March"], ["McLaren"], ["Minardi"], ["Team Lotus"], ["Tyrrell"]]
[H] text: The constructors with 0 points at race 291 are: Brabham, Dallara, Fondmetal, Jordan, Larrousse, Ligier, March, McLaren, Minardi, Team Lotus, and Tyrrell (11 constructors).
    submitted values: 11 row(s): [["Brabham"], ["Dallara"], ["Fondmetal"], ["Jordan"], ["Larrousse"], ["Ligier"], ["March"], ["McLaren"], ["Minardi"], ["Team Lotus"], ["Tyrrell"]]
[I] text: Eleven constructors scored 0 points in constructor results at race 291: Brabham, Dallara, Fondmetal, Jordan, Larrousse, Ligier, March, McLaren, Minardi, Team Lotus and Tyrrell.
    submitted values: 11 row(s): [["Brabham"], ["Dallara"], ["Fondmetal"], ["Jordan"], ["Larrousse"], ["Ligier"], ["March"], ["McLaren"], ["Minardi"], ["Team Lotus"], ["Tyrrell"]]
[J] text: At race 291, eleven constructors scored 0 points in constructor results: Brabham, Dallara, Fondmetal, Jordan, Larrousse, Ligier, March, McLaren, Minardi, Team Lotus and Tyrrell. (Footwork, Benetton, Ferrari and Williams all scored points.)
    submitted values: 11 row(s): [["Brabham"], ["Dallara"], ["Fondmetal"], ["Jordan"], ["Larrousse"], ["Ligier"], ["March"], ["McLaren"], ["Minardi"], ["Team Lotus"], ["Tyrrell"]]

## Question 736
Question: Who is the dumbest superhero?
Hint: the dumbest superhero refers to MIN(attribute_value) where attribute_name = 'Intelligence'
Reference SQL: SELECT T1.superhero_name FROM superhero AS T1 INNER JOIN hero_attribute AS T2 ON T1.id = T2.hero_id INNER JOIN attribute AS T3 ON T2.attribute_id = T3.id WHERE T3.attribute_name = 'Intelligence' ORDER BY T2.attribute_value NULLS FIRST LIMIT 1
Reference result: 1 row(s): [["Ammo"]]

[A] text: Using the "Intelligence" attribute as the measure of smartness, the lowest score in the data is 35, and three characters tie for it: Ammo, Ando Masahashi, and Jack-Jack. So there is no single dumbest superhero — Ammo, Ando Masahashi and Jack-Jack share the lowest intelligence rating (35).
    submitted values: 3 row(s): [["Ammo", "35"], ["Ando Masahashi", "35"], ["Jack-Jack", "35"]]
[B] text: Using the Intelligence attribute as the measure of "dumbest," three superheroes tie for the lowest score of 35 (the lowest value in the data, out of a 100-point scale): Ammo, Ando Masahashi, and Jack-Jack.
    submitted values: 3 row(s): [["Ammo", "35"], ["Ando Masahashi", "35"], ["Jack-Jack", "35"]]
[C] text: Measured by the lowest "Intelligence" attribute value in the data (35, the minimum recorded), the least intelligent superheroes are Ammo, Ando Masahashi and Jack-Jack, all tied at 35.
    submitted values: 3 row(s): [["Ammo", "35"], ["Ando Masahashi", "35"], ["Jack-Jack", "35"]]
[D] text: Intelligence is the attribute that measures how smart a superhero is, and the lowest Intelligence value in the data is 35. Three superheroes are tied at that minimum, so they are the "dumbest": Jack-Jack (Jac-jack Parr), Ammo, and Ando Masahashi.
    submitted values: 3 row(s): [["Jack-Jack", "35"], ["Ammo", "35"], ["Ando Masahashi", "35"]]
[E] text: Intelligence is scored 1–100 in the hero_attribute table; the lowest recorded Intelligence value is 35, shared by three characters: Ammo (Marvel Comics), Ando Masahashi (NBC – Heroes) and Jack-Jack (Dark Horse Comics). So these three are the "dumbest" superheroes in the data.
    submitted values: 3 row(s): [["Ammo", "-", "35"], ["Ando Masahashi", "Ando Masahashi", "35"], ["Jack-Jack", "Jac-jack Parr", "35"]]
[F] text: Measured by the lowest "Intelligence" attribute score in the database, three superheroes tie at the bottom with a value of 35 (the minimum recorded): Jack-Jack, Ando Masahashi, and Ammo. All other heroes have higher intelligence scores (the next group scores 50).
    submitted values: 3 row(s): [["Jack-Jack", "35"], ["Ando Masahashi", "35"], ["Ammo", "35"]]
[G] text: Using the dataset's "Intelligence" attribute as the measure of smartness, the lowest value is 35, and three superheroes tie for it: Ammo, Ando Masahashi, and Jack-Jack. So the "dumbest" is a three-way tie among Ammo, Ando Masahashi, and Jack-Jack (Intelligence = 35).
    submitted values: 3 row(s): [["Ammo", "35"], ["Ando Masahashi", "35"], ["Jack-Jack", "35"]]
[H] text: The dumbest superheroes (lowest Intelligence score, 35) are Ammo, Ando Masahashi, and Jack-Jack — all three tie for the lowest Intelligence attribute value in the data.
    submitted values: 3 row(s): [["Ammo", "35"], ["Ando Masahashi", "35"], ["Jack-Jack", "35"]]
[I] text: "Dumbest" = lowest Intelligence attribute value. The minimum Intelligence value in the data is 35, shared by three superheroes: Ammo, Ando Masahashi, and Jack-Jack.
    submitted values: 3 row(s): [["Ammo", "35"], ["Ando Masahashi", "35"], ["Jack-Jack", "35"]]
[J] text: The dumbest superheroes (lowest Intelligence attribute, 35) are a three-way tie: Ammo, Ando Masahashi, and Jack-Jack (Jac-Jack Parr).
    submitted values: 3 row(s): [["Ammo", "35"], ["Ando Masahashi", "35"], ["Jack-Jack", "35"]]

## Question 875
Question: Show me the season page of year when the race No. 901 took place.
Hint: the season page refers to url; race number refers to raceId;
Reference SQL: SELECT T2.url FROM races AS T1 INNER JOIN seasons AS T2 ON T2.year = T1.year WHERE T1.raceId = 901
Reference result: 1 row(s): [["http://en.wikipedia.org/wiki/2014_Formula_One_season"]]

[A] text: Race No. 901 was the 2014 Malaysian Grand Prix, so the season page is the 2014 Formula One season page: http://en.wikipedia.org/wiki/2014_Formula_One_season
    submitted values: 1 row(s): [["2014", "http://en.wikipedia.org/wiki/2014_Formula_One_season"]]
[B] text: Race No. 901 was the Malaysian Grand Prix held in 2014. The 2014 season page is: http://en.wikipedia.org/wiki/2014_Formula_One_season
    submitted values: 1 row(s): [["2014", "http://en.wikipedia.org/wiki/2014_Formula_One_season"]]
[C] text: Race No. 901 (Malaysian Grand Prix, 2014-03-30) took place in the 2014 season. Its season page is: http://en.wikipedia.org/wiki/2014_Formula_One_season
    submitted values: 1 row(s): [["http://en.wikipedia.org/wiki/2014_Formula_One_season"]]
[D] text: Race No. 901 was the 2014 Malaysian Grand Prix, so the season page is the 2014 Formula One season page: http://en.wikipedia.org/wiki/2014_Formula_One_season
    submitted values: 1 row(s): [["2014", "http://en.wikipedia.org/wiki/2014_Formula_One_season"]]
[E] text: Race No. 901 took place in the 2014 season. Season page: http://en.wikipedia.org/wiki/2014_Formula_One_season
    submitted values: 1 row(s): [["2014", "http://en.wikipedia.org/wiki/2014_Formula_One_season"]]
[F] text: Race 901 took place in the 2014 season, whose season page is http://en.wikipedia.org/wiki/2014_Formula_One_season
    submitted values: 1 row(s): [["http://en.wikipedia.org/wiki/2014_Formula_One_season"]]
[G] text: Race No. 901 was the 2014 Malaysian Grand Prix (round 2), so the season page is the 2014 Formula One season page: year 2014, URL http://en.wikipedia.org/wiki/2014_Formula_One_season
    submitted values: 1 row(s): [["2014", "http://en.wikipedia.org/wiki/2014_Formula_One_season"]]
[H] text: Race No. 901 (the Malaysian Grand Prix) took place in 2014, so its season page is: http://en.wikipedia.org/wiki/2014_Formula_One_season
    submitted values: 1 row(s): [["http://en.wikipedia.org/wiki/2014_Formula_One_season"]]
[I] text: Race No. 901 was the 2014 Malaysian Grand Prix (round 2), so the season is 2014 and its season page is http://en.wikipedia.org/wiki/2014_Formula_One_season
    submitted values: 1 row(s): [["2014", "http://en.wikipedia.org/wiki/2014_Formula_One_season"]]
[J] text: Race No. 901 took place in the 2014 season. Its season page is: http://en.wikipedia.org/wiki/2014_Formula_One_season
    submitted values: 1 row(s): [["http://en.wikipedia.org/wiki/2014_Formula_One_season"]]

## Question 1368
Question: What does the person with the phone number "809-555-3360" major in?
Hint: major in refers to major_name
Reference SQL: SELECT T2.major_name FROM member AS T1 INNER JOIN major AS T2 ON T1.link_to_major = T2.major_id WHERE T1.phone = '809-555-3360'
Reference result: 1 row(s): [["Agricultural Education"]]

[A] text: The member with phone number 809-555-3360 is Dean O'Reilly, whose major is Agricultural Education (College of Agriculture and Applied Sciences, School of Applied Sciences, Technology and Education).
    submitted values: 1 row(s): [["Agricultural Education"]]
[B] text: The member with phone number 809-555-3360 is Dean O'Reilly, who majors in Agricultural Education (School of Applied Sciences, Technology and Education, College of Agriculture and Applied Sciences).
    submitted values: 1 row(s): [["Agricultural Education"]]
[C] text: The member with phone number 809-555-3360 is Dean O'Reilly, who majors in Agricultural Education (Department of School of Applied Sciences, Technology and Education, College of Agriculture and Applied Sciences).
    submitted values: 1 row(s): [["Agricultural Education"]]
[D] text: The member with phone number 809-555-3360 is Dean O'Reilly, whose major is Agricultural Education (Department: School of Applied Sciences, Technology and Education, College of Agriculture and Applied Sciences).
    submitted values: 1 row(s): [["Agricultural Education"]]
[E] text: Dean O'Reilly, the member with phone number 809-555-3360, majors in Agricultural Education.
    submitted values: 1 row(s): [["Agricultural Education"]]
[F] text: The member with phone number 809-555-3360 is Dean O'Reilly, who majors in Agricultural Education (College of Agriculture and Applied Sciences, School of Applied Sciences, Technology and Education).
    submitted values: 1 row(s): [["Dean O'Reilly", "Agricultural Education"]]
[G] text: The member with phone number 809-555-3360 is Dean O'Reilly, who majors in Agricultural Education.
    submitted values: 1 row(s): [["Agricultural Education"]]
[H] text: Dean O'Reilly, the member with phone number 809-555-3360, majors in Agricultural Education (School of Applied Sciences, Technology and Education, College of Agriculture and Applied Sciences).
    submitted values: 1 row(s): [["Agricultural Education"]]
[I] text: The person with phone number 809-555-3360 is Dean O'Reilly, who majors in Agricultural Education (College of Agriculture and Applied Sciences).
    submitted values: 1 row(s): [["Agricultural Education"]]
[J] text: The member with phone number 809-555-3360 is Dean O'Reilly, who majors in Agricultural Education (department: School of Applied Sciences, Technology and Education; College of Agriculture and Applied Sciences).
    submitted values: 1 row(s): [["Dean O'Reilly", "Agricultural Education"]]

## Question 694
Question: Provide the text of the latest 10 comments to the post with the title 'Analysing wind data with R' and the display name of the user who left it.
Hint: the latest comment refers to MAX(CreationDate);
Reference SQL: SELECT T3.Text, T1.DisplayName FROM users AS T1 INNER JOIN posts AS T2 ON T1.Id = T2.OwnerUserId INNER JOIN comments AS T3 ON T2.Id = T3.PostId WHERE T2.Title = 'Analysing wind data with R' ORDER BY T1.CreationDate DESC NULLS LAST LIMIT 10
Reference result: 10 row(s): [["About the picture, post to some image hosting and put a link -- I'll convert it into a pasted-in picture.", "eliavs"], ["+1, interesting question, you might find that soon you will have enough reputation :)", "eliavs"], ["yup i have thanks to all that helped me!!", "eliavs"], ["judging from the graph, the problem is not the lag. What you have plotted is roughly goodness of fit. So it seems that Weibull distribution is not apropriate for your data. I see that there is a bunch up near zero, do you have zero values in your data? In that case you will need to model zero values separately. So first suggestion would be to try Weibull for non zero values. Also why Weibull, is there particular reason, some reference from similar work perhaps?", "eliavs"], ["well yes mainly from literature and other works on wind for the purpose of wind farms", "eliavs"], ["i tried ploting it with out zero's but still there is a lag", "eliavs"], ["note that 'lag' is a term used mainly in analysis of data in time, referring to one thing occurring after another. This isn't a lag - it's perhaps more accurately called a shift - or maybe an offset - but shift is probably more common for distributions, they shift and scale.", "eliavs"], ["Regarding your question about energy, it's going to be difficult to answer. Do you know anything about your device? Do you know anything of the relationship between wind speed/direction and power? Do you know anything about the layout of the turbines at this particular site since that has a huge impact on the power as you no doubt are aware.", "eliavs"], ["well untill 4 m/s there is no wind generation and the max is 15 m/s, wind stronger than 15 m/s will make the same amount of energy", "eliavs"], ["i thought of integrating seperetly until 4 m/s, between 4 and 15m/s and over 15m/s, and comparing it to a situation of 100% of the time a turbine working in optimal speed", "eliavs"]]

[A] text: The post "Analysing wind data with R" (post id 7146) has exactly 10 comments, so the latest 10 are all of them. Ordered from newest to oldest, here is the comment text with the display name of the user who left it:

1. eliavs — "i thought of integrating seperetly until 4 m/s, between 4 and 15m/s and over 15m/s, and comparing it to a situation of 100% of the time a turbine working in optimal speed" (2011-02-14 08:50:44)
2. eliavs — "well untill 4 m/s there is no wind generation and the max is 15 m/s, wind stronger than 15 m/s will make the same amount of energy" (2011-02-14 08:48:50)
3. David Heffernan — "Regarding your question about energy, it's going to be difficult to answer. Do you know anything about your device? Do you know anything of the relationship between wind speed/direction and power? Do you know anything about the layout of the turbines at this particular site since that has a huge impact on the power as you no doubt are aware." (2011-02-13 21:58:04)
4. Spacedman — "note that 'lag' is a term used mainly in analysis of data in time, referring to one thing occurring after another. This isn't a lag - it's perhaps more accurately called a shift - or maybe an offset - but shift is probably more common for distributions, they shift and scale." (2011-02-13 10:28:50)
5. eliavs — "i tried ploting it with out zero's but still there is a lag" (2011-02-13 09:12:24)
6. eliavs — "well yes mainly from literature and other works on wind for the purpose of wind farms" (2011-02-13 09:08:17)
7. mpiktas — "judging from the graph, the problem is not the lag. What you have plotted is roughly goodness of fit. So it seems that Weibull distribution is not apropriate for your data. I see that there is a bunch up near zero, do you have zero values in your data? In that case you will need to model zero values separately. So first suggestion would be to try Weibull for non zero values. Also why Weibull, is there particular reason, some reference from similar work perhaps?" (2011-02-13 09:02:59)
8. eliavs — "yup i have thanks to all that helped me!!" (2011-02-13 08:49:57)
9. mpiktas — "+1, interesting question, you might find that soon you will have enough reputation :)" (2011-02-13 08:46:04)
10. mbq — "About the picture, post to some image hosting and put a link -- I'll convert it into a pasted-in picture." (2011-02-13 08:35:32)

Note: the comments table's own userdisplayname column was empty, so display names were resolved via the users table on userid.
    submitted values: 10 row(s): [["eliavs", "i thought of integrating seperetly until 4 m/s, between 4 and 15m/s and over 15m/s, and comparing it to a situation of 100% of the time a turbine working in optimal speed"], ["eliavs", "well untill 4 m/s there is no wind generation and the max is 15 m/s, wind stronger than 15 m/s will make the same amount of energy"], ["David Heffernan", "Regarding your question about energy, it's going to be difficult to answer. Do you know anything about your device? Do you know anything of the relationship between wind speed/direction and power? Do you know anything about the layout of the turbines at this particular site since that has a huge impact on the power as you no doubt are aware."], ["Spacedman", "note that 'lag' is a term used mainly in analysis of data in time, referring to one thing occurring after another. This isn't a lag - it's perhaps more accurately called a shift - or maybe an offset - but shift is probably more common for distributions, they shift and scale."], ["eliavs", "i tried ploting it with out zero's but still there is a lag"], ["eliavs", "well yes mainly from literature and other works on wind for the purpose of wind farms"], ["mpiktas", "judging from the graph, the problem is not the lag. What you have plotted is roughly goodness of fit. So it seems that Weibull distribution is not apropriate for your data. I see that there is a bunch up near zero, do you have zero values in your data? In that case you will need to model zero values separately. So first suggestion would be to try Weibull for non zero values. Also why Weibull, is there particular reason, some reference from similar work perhaps?"], ["eliavs", "yup i have thanks to all that helped me!!"], ["mpiktas", "+1, interesting question, you might find that soon you will have enough reputation :)"], ["mbq", "About the picture, post to some image hosting and put a link -- I'll convert it into a pasted-in picture."]]
[B] text: The 10 most recent comments on the post "Analysing wind data with R" (post id 7146), with the display name of the commenting user (comments.userdisplayname is empty, so names come from the users table):

1. eliavs — "i thought of integrating seperetly until 4 m/s, between 4 and 15m/s and over 15m/s, and comparing it to a situation of 100% of the time a turbine working in optimal speed"
2. eliavs — "well untill 4 m/s there is no wind generation and the max is 15 m/s, wind stronger than 15 m/s will make the same amount of energy"
3. David Heffernan — "Regarding your question about energy, it's going to be difficult to answer. Do you know anything about your device? ..."
4. Spacedman — "note that 'lag' is a term used mainly in analysis of data in time, referring to one thing occurring after another. ..."
5. eliavs — "i tried ploting it with out zero's but still there is a lag"
6. eliavs — "well yes mainly from literature and other works on wind for the purpose of wind farms"
7. mpiktas — "judging from the graph, the problem is not the lag. What you have plotted is roughly goodness of fit. ..."
8. eliavs — "yup i have thanks to all that helped me!!"
9. mpiktas — "+1, interesting question, you might find that soon you will have enough reputation :)"
10. mbq — "About the picture, post to some image hosting and put a link -- I'll convert it into a pasted-in picture."
    submitted values: 10 row(s): [["i thought of integrating seperetly until 4 m/s, between 4 and 15m/s and over 15m/s, and comparing it to a situation of 100% of the time a turbine working in optimal speed", "eliavs"], ["well untill 4 m/s there is no wind generation and the max is 15 m/s, wind stronger than 15 m/s will make the same amount of energy", "eliavs"], ["Regarding your question about energy, it's going to be difficult to answer. Do you know anything about your device? Do you know anything of the relationship between wind speed/direction and power? Do you know anything about the layout of the turbines at this particular site since that has a huge impact on the power as you no doubt are aware.", "David Heffernan"], ["note that 'lag' is a term used mainly in analysis of data in time, referring to one thing occurring after another. This isn't a lag - it's perhaps more accurately called a shift - or maybe an offset - but shift is probably more common for distributions, they shift and scale.", "Spacedman"], ["i tried ploting it with out zero's but still there is a lag", "eliavs"], ["well yes mainly from literature and other works on wind for the purpose of wind farms", "eliavs"], ["judging from the graph, the problem is not the lag. What you have plotted is roughly goodness of fit. So it seems that Weibull distribution is not apropriate for your data. I see that there is a bunch up near zero, do you have zero values in your data? In that case you will need to model zero values separately. So first suggestion would be to try Weibull for non zero values. Also why Weibull, is there particular reason, some reference from similar work perhaps?", "mpiktas"], ["yup i have thanks to all that helped me!!", "eliavs"], ["+1, interesting question, you might find that soon you will have enough reputation :)", "mpiktas"], ["About the picture, post to some image hosting and put a link -- I'll convert it into a pasted-in picture.", "mbq"]]
[C] text: The 10 most recent comments on the post "Analysing wind data with R", newest first, with each commenter's display name:

1. "i thought of integrating seperetly until 4 m/s, between 4 and 15m/s and over 15m/s, and comparing it to a situation of 100% of the time a turbine working in optimal speed" — eliavs (2011-02-14 08:50:44)
2. "well untill 4 m/s there is no wind generation and the max is 15 m/s, wind stronger than 15 m/s will make the same amount of energy" — eliavs (2011-02-14 08:48:50)
3. "Regarding your question about energy, it's going to be difficult to answer. Do you know anything about your device? ..." — David Heffernan (2011-02-13 21:58:04)
4. "note that 'lag' is a term used mainly in analysis of data in time, referring to one thing occurring after another. ..." — Spacedman (2011-02-13 10:28:50)
5. "i tried ploting it with out zero's but still there is a lag" — eliavs (2011-02-13 09:12:24)
6. "well yes mainly from literature and other works on wind for the purpose of wind farms" — eliavs (2011-02-13 09:08:17)
7. "judging from the graph, the problem is not the lag. ..." — mpiktas (2011-02-13 09:02:59)
8. "yup i have thanks to all that helped me!!" — eliavs (2011-02-13 08:49:57)
9. "+1, interesting question, you might find that soon you will have enough reputation :)" — mpiktas (2011-02-13 08:46:04)
10. "About the picture, post to some image hosting and put a link -- I'll convert it into a pasted-in picture." — mbq (2011-02-13 08:35:32)
    submitted values: 10 row(s): [["i thought of integrating seperetly until 4 m/s, between 4 and 15m/s and over 15m/s, and comparing it to a situation of 100% of the time a turbine working in optimal speed", "eliavs"], ["well untill 4 m/s there is no wind generation and the max is 15 m/s, wind stronger than 15 m/s will make the same amount of energy", "eliavs"], ["Regarding your question about energy, it's going to be difficult to answer. Do you know anything about your device? Do you know anything of the relationship between wind speed/direction and power? Do you know anything about the layout of the turbines at this particular site since that has a huge impact on the power as you no doubt are aware.", "David Heffernan"], ["note that 'lag' is a term used mainly in analysis of data in time, referring to one thing occurring after another. This isn't a lag - it's perhaps more accurately called a shift - or maybe an offset - but shift is probably more common for distributions, they shift and scale.", "Spacedman"], ["i tried ploting it with out zero's but still there is a lag", "eliavs"], ["well yes mainly from literature and other works on wind for the purpose of wind farms", "eliavs"], ["judging from the graph, the problem is not the lag. What you have plotted is roughly goodness of fit. So it seems that Weibull distribution is not apropriate for your data. I see that there is a bunch up near zero, do you have zero values in your data? In that case you will need to model zero values separately. So first suggestion would be to try Weibull for non zero values. Also why Weibull, is there particular reason, some reference from similar work perhaps?", "mpiktas"], ["yup i have thanks to all that helped me!!", "eliavs"], ["+1, interesting question, you might find that soon you will have enough reputation :)", "mpiktas"], ["About the picture, post to some image hosting and put a link -- I'll convert it into a pasted-in picture.", "mbq"]]
[D] text: The post 'Analysing wind data with R' has exactly 10 comments, so the latest 10 are all of them. Newest first (display name — comment text):

1. eliavs — "i thought of integrating seperetly until 4 m/s, between 4 and 15m/s and over 15m/s, and comparing it to a situation of 100% of the time a turbine working in optimal speed" (2011-02-14 08:50:44)
2. eliavs — "well untill 4 m/s there is no wind generation and the max is 15 m/s, wind stronger than 15 m/s will make the same amount of energy" (2011-02-14 08:48:50)
3. David Heffernan — "Regarding your question about energy, it's going to be difficult to answer. Do you know anything about your device? Do you know anything of the relationship between wind speed/direction and power? Do you know anything about the layout of the turbines at this particular site since that has a huge impact on the power as you no doubt are aware." (2011-02-13 21:58:04)
4. Spacedman — "note that 'lag' is a term used mainly in analysis of data in time, referring to one thing occurring after another. This isn't a lag - it's perhaps more accurately called a shift - or maybe an offset - but shift is probably more common for distributions, they shift and scale." (2011-02-13 10:28:50)
5. eliavs — "i tried ploting it with out zero's but still there is a lag" (2011-02-13 09:12:24)
6. eliavs — "well yes mainly from literature and other works on wind for the purpose of wind farms" (2011-02-13 09:08:17)
7. mpiktas — "judging from the graph, the problem is not the lag. What you have plotted is roughly goodness of fit. So it seems that Weibull distribution is not apropriate for your data. I see that there is a bunch up near zero, do you have zero values in your data? In that case you will need to model zero values separately. So first suggestion would be to try Weibull for non zero values. Also why Weibull, is there particular reason, some reference from similar work perhaps?" (2011-02-13 09:02:59)
8. eliavs — "yup i have thanks to all that helped me!!" (2011-02-13 08:49:57)
9. mpiktas — "+1, interesting question, you might find that soon you will have enough reputation :)" (2011-02-13 08:46:04)
10. mbq — "About the picture, post to some image hosting and put a link -- I'll convert it into a pasted-in picture." (2011-02-13 08:35:32)
    submitted values: 10 row(s): [["eliavs", "i thought of integrating seperetly until 4 m/s, between 4 and 15m/s and over 15m/s, and comparing it to a situation of 100% of the time a turbine working in optimal speed", "2011-02-14 08:50:44.0"], ["eliavs", "well untill 4 m/s there is no wind generation and the max is 15 m/s, wind stronger than 15 m/s will make the same amount of energy", "2011-02-14 08:48:50.0"], ["David Heffernan", "Regarding your question about energy, it's going to be difficult to answer. Do you know anything about your device? Do you know anything of the relationship between wind speed/direction and power? Do you know anything about the layout of the turbines at this particular site since that has a huge impact on the power as you no doubt are aware.", "2011-02-13 21:58:04.0"], ["Spacedman", "note that 'lag' is a term used mainly in analysis of data in time, referring to one thing occurring after another. This isn't a lag - it's perhaps more accurately called a shift - or maybe an offset - but shift is probably more common for distributions, they shift and scale.", "2011-02-13 10:28:50.0"], ["eliavs", "i tried ploting it with out zero's but still there is a lag", "2011-02-13 09:12:24.0"], ["eliavs", "well yes mainly from literature and other works on wind for the purpose of wind farms", "2011-02-13 09:08:17.0"], ["mpiktas", "judging from the graph, the problem is not the lag. What you have plotted is roughly goodness of fit. So it seems that Weibull distribution is not apropriate for your data. I see that there is a bunch up near zero, do you have zero values in your data? In that case you will need to model zero values separately. So first suggestion would be to try Weibull for non zero values. Also why Weibull, is there particular reason, some reference from similar work perhaps?", "2011-02-13 09:02:59.0"], ["eliavs", "yup i have thanks to all that helped me!!", "2011-02-13 08:49:57.0"], ["mpiktas", "+1, interesting question, you might find that soon you will have enough reputation :)", "2011-02-13 08:46:04.0"], ["mbq", "About the picture, post to some image hosting and put a link -- I'll convert it into a pasted-in picture.", "2011-02-13 08:35:32.0"]]
[E] text: The 10 most recent comments on the post titled 'Analysing wind data with R', with each commenter's display name (newest first): 1) eliavs – "i thought of integrating seperetly until 4 m/s..."; 2) eliavs – "well untill 4 m/s there is no wind generation..."; 3) David Heffernan – "Regarding your question about energy..."; 4) Spacedman – "note that 'lag' is a term used mainly in analysis of data in time..."; 5) eliavs – "i tried ploting it with out zero's but still there is a lag"; 6) eliavs – "well yes mainly from literature..."; 7) mpiktas – "judging from the graph, the problem is not the lag..."; 8) eliavs – "yup i have thanks to all that helped me!!"; 9) mpiktas – "+1, interesting question..."; 10) mbq – "About the picture, post to some image hosting and put a link...".
    submitted values: 10 row(s): [["i thought of integrating seperetly until 4 m/s, between 4 and 15m/s and over 15m/s, and comparing it to a situation of 100% of the time a turbine working in optimal speed", "eliavs"], ["well untill 4 m/s there is no wind generation and the max is 15 m/s, wind stronger than 15 m/s will make the same amount of energy", "eliavs"], ["Regarding your question about energy, it's going to be difficult to answer. Do you know anything about your device? Do you know anything of the relationship between wind speed/direction and power? Do you know anything about the layout of the turbines at this particular site since that has a huge impact on the power as you no doubt are aware.", "David Heffernan"], ["note that 'lag' is a term used mainly in analysis of data in time, referring to one thing occurring after another. This isn't a lag - it's perhaps more accurately called a shift - or maybe an offset - but shift is probably more common for distributions, they shift and scale.", "Spacedman"], ["i tried ploting it with out zero's but still there is a lag", "eliavs"], ["well yes mainly from literature and other works on wind for the purpose of wind farms", "eliavs"], ["judging from the graph, the problem is not the lag. What you have plotted is roughly goodness of fit. So it seems that Weibull distribution is not apropriate for your data. I see that there is a bunch up near zero, do you have zero values in your data? In that case you will need to model zero values separately. So first suggestion would be to try Weibull for non zero values. Also why Weibull, is there particular reason, some reference from similar work perhaps?", "mpiktas"], ["yup i have thanks to all that helped me!!", "eliavs"], ["+1, interesting question, you might find that soon you will have enough reputation :)", "mpiktas"], ["About the picture, post to some image hosting and put a link -- I'll convert it into a pasted-in picture.", "mbq"]]
[F] text: The post 'Analysing wind data with R' (id 7146) has exactly 10 comments. Listed newest first, with the display name of the commenter:

1. "i thought of integrating seperetly until 4 m/s, between 4 and 15m/s and over 15m/s, and comparing it to a situation of 100% of the time a turbine working in optimal speed" — eliavs
2. "well untill 4 m/s there is no wind generation and the max is 15 m/s, wind stronger than 15 m/s will make the same amount of energy" — eliavs
3. "Regarding your question about energy, it's going to be difficult to answer. Do you know anything about your device? ..." — David Heffernan
4. "note that 'lag' is a term used mainly in analysis of data in time, referring to one thing occurring after another. This isn't a lag - it's perhaps more accurately called a shift - or maybe an offset ..." — Spacedman
5. "i tried ploting it with out zero's but still there is a lag" — eliavs
6. "well yes mainly from literature and other works on wind for the purpose of wind farms" — eliavs
7. "judging from the graph, the problem is not the lag. What you have plotted is roughly goodness of fit. So it seems that Weibull distribution is not apropriate for your data. ..." — mpiktas
8. "yup i have thanks to all that helped me!!" — eliavs
9. "+1, interesting question, you might find that soon you will have enough reputation :)" — mpiktas
10. "About the picture, post to some image hosting and put a link -- I'll convert it into a pasted-in picture." — mbq
    submitted values: 10 row(s): [["i thought of integrating seperetly until 4 m/s, between 4 and 15m/s and over 15m/s, and comparing it to a situation of 100% of the time a turbine working in optimal speed", "eliavs"], ["well untill 4 m/s there is no wind generation and the max is 15 m/s, wind stronger than 15 m/s will make the same amount of energy", "eliavs"], ["Regarding your question about energy, it's going to be difficult to answer. Do you know anything about your device? Do you know anything of the relationship between wind speed/direction and power? Do you know anything about the layout of the turbines at this particular site since that has a huge impact on the power as you no doubt are aware.", "David Heffernan"], ["note that 'lag' is a term used mainly in analysis of data in time, referring to one thing occurring after another. This isn't a lag - it's perhaps more accurately called a shift - or maybe an offset - but shift is probably more common for distributions, they shift and scale.", "Spacedman"], ["i tried ploting it with out zero's but still there is a lag", "eliavs"], ["well yes mainly from literature and other works on wind for the purpose of wind farms", "eliavs"], ["judging from the graph, the problem is not the lag. What you have plotted is roughly goodness of fit. So it seems that Weibull distribution is not apropriate for your data. I see that there is a bunch up near zero, do you have zero values in your data? In that case you will need to model zero values separately. So first suggestion would be to try Weibull for non zero values. Also why Weibull, is there particular reason, some reference from similar work perhaps?", "mpiktas"], ["yup i have thanks to all that helped me!!", "eliavs"], ["+1, interesting question, you might find that soon you will have enough reputation :)", "mpiktas"], ["About the picture, post to some image hosting and put a link -- I'll convert it into a pasted-in picture.", "mbq"]]
[G] text: The post "Analysing wind data with R" (id 7146) has exactly 10 comments, so the latest 10 are all of them, ordered newest first: (1) 2011-02-14 08:50:44 — eliavs: "i thought of integrating seperetly until 4 m/s, between 4 and 15m/s and over 15m/s, and comparing it to a situation of 100% of the time a turbine working in optimal speed"; (2) 2011-02-14 08:48:50 — eliavs: "well untill 4 m/s there is no wind generation and the max is 15 m/s, wind stronger than 15 m/s will make the same amount of energy"; (3) 2011-02-13 21:58:04 — David Heffernan: "Regarding your question about energy, it's going to be difficult to answer. Do you know anything about your device? Do you know anything of the relationship between wind speed/direction and power? Do you know anything about the layout of the turbines at this particular site since that has a huge impact on the power as you no doubt are aware."; (4) 2011-02-13 10:28:50 — Spacedman: "note that 'lag' is a term used mainly in analysis of data in time, referring to one thing occurring after another. This isn't a lag - it's perhaps more accurately called a shift - or maybe an offset - but shift is probably more common for distributions, they shift and scale."; (5) 2011-02-13 09:12:24 — eliavs: "i tried ploting it with out zero's but still there is a lag"; (6) 2011-02-13 09:08:17 — eliavs: "well yes mainly from literature and other works on wind for the purpose of wind farms"; (7) 2011-02-13 09:02:59 — mpiktas: "judging from the graph, the problem is not the lag. What you have plotted is roughly goodness of fit. So it seems that Weibull distribution is not apropriate for your data. I see that there is a bunch up near zero, do you have zero values in your data? In that case you will need to model zero values separately. So first suggestion would be to try Weibull for non zero values. Also why Weibull, is there particular reason, some reference from similar work perhaps?"; (8) 2011-02-13 08:49:57 — eliavs: "yup i have thanks to all that helped me!!"; (9) 2011-02-13 08:46:04 — mpiktas: "+1, interesting question, you might find that soon you will have enough reputation :)"; (10) 2011-02-13 08:35:32 — mbq: "About the picture, post to some image hosting and put a link -- I'll convert it into a pasted-in picture."
    submitted values: 10 row(s): [["11537", "i thought of integrating seperetly until 4 m/s, between 4 and 15m/s and over 15m/s, and comparing it to a situation of 100% of the time a turbine working in optimal speed", "eliavs", "2011-02-14 08:50:44.0"], ["11536", "well untill 4 m/s there is no wind generation and the max is 15 m/s, wind stronger than 15 m/s will make the same amount of energy", "eliavs", "2011-02-14 08:48:50.0"], ["11505", "Regarding your question about energy, it's going to be difficult to answer. Do you know anything about your device? Do you know anything of the relationship between wind speed/direction and power? Do you know anything about the layout of the turbines at this particular site since that has a huge impact on the power as you no doubt are aware.", "David Heffernan", "2011-02-13 21:58:04.0"], ["11456", "note that 'lag' is a term used mainly in analysis of data in time, referring to one thing occurring after another. This isn't a lag - it's perhaps more accurately called a shift - or maybe an offset - but shift is probably more common for distributions, they shift and scale.", "Spacedman", "2011-02-13 10:28:50.0"], ["11454", "i tried ploting it with out zero's but still there is a lag", "eliavs", "2011-02-13 09:12:24.0"], ["11452", "well yes mainly from literature and other works on wind for the purpose of wind farms", "eliavs", "2011-02-13 09:08:17.0"], ["11451", "judging from the graph, the problem is not the lag. What you have plotted is roughly goodness of fit. So it seems that Weibull distribution is not apropriate for your data. I see that there is a bunch up near zero, do you have zero values in your data? In that case you will need to model zero values separately. So first suggestion would be to try Weibull for non zero values. Also why Weibull, is there particular reason, some reference from similar work perhaps?", "mpiktas", "2011-02-13 09:02:59.0"], ["11449", "yup i have thanks to all that helped me!!", "eliavs", "2011-02-13 08:49:57.0"], ["11448", "+1, interesting question, you might find that soon you will have enough reputation :)", "mpiktas", "2011-02-13 08:46:04.0"], ["11447", "About the picture, post to some image hosting and put a link -- I'll convert it into a pasted-in picture.", "mbq", "2011-02-13 08:35:32.0"]]
[H] text: The post "Analysing wind data with R" (post id 7146) has exactly 10 comments. The 10 most recent comments, each with the display name of the user who left it (newest first):

1. "i thought of integrating seperetly until 4 m/s, between 4 and 15m/s and over 15m/s, and comparing it to a situation of 100% of the time a turbine working in optimal speed" — eliavs (2011-02-14 08:50:44)
2. "well untill 4 m/s there is no wind generation and the max is 15 m/s, wind stronger than 15 m/s will make the same amount of energy" — eliavs (2011-02-14 08:48:50)
3. "Regarding your question about energy, it's going to be difficult to answer. Do you know anything about your device? Do you know anything of the relationship between wind speed/direction and power? Do you know anything about the layout of the turbines at this particular site since that has a huge impact on the power as you no doubt are aware." — David Heffernan (2011-02-13 21:58:04)
4. "note that 'lag' is a term used mainly in analysis of data in time, referring to one thing occurring after another. This isn't a lag - it's perhaps more accurately called a shift - or maybe an offset - but shift is probably more common for distributions, they shift and scale." — Spacedman (2011-02-13 10:28:50)
5. "i tried ploting it with out zero's but still there is a lag" — eliavs (2011-02-13 09:12:24)
6. "well yes mainly from literature and other works on wind for the purpose of wind farms" — eliavs (2011-02-13 09:08:17)
7. "judging from the graph, the problem is not the lag. What you have plotted is roughly goodness of fit. So it seems that Weibull distribution is not apropriate for your data. I see that there is a bunch up near zero, do you have zero values in your data? In that case you will need to model zero values separately. So first suggestion would be to try Weibull for non zero values. Also why Weibull, is there particular reason, some reference from similar work perhaps?" — mpiktas (2011-02-13 09:02:59)
8. "yup i have thanks to all that helped me!!" — eliavs (2011-02-13 08:49:57)
9. "+1, interesting question, you might find that soon you will have enough reputation :)" — mpiktas (2011-02-13 08:46:04)
10. "About the picture, post to some image hosting and put a link -- I'll convert it into a pasted-in picture." — mbq (2011-02-13 08:35:32)
    submitted values: 10 row(s): [["i thought of integrating seperetly until 4 m/s, between 4 and 15m/s and over 15m/s, and comparing it to a situation of 100% of the time a turbine working in optimal speed", "eliavs"], ["well untill 4 m/s there is no wind generation and the max is 15 m/s, wind stronger than 15 m/s will make the same amount of energy", "eliavs"], ["Regarding your question about energy, it's going to be difficult to answer. Do you know anything about your device? Do you know anything of the relationship between wind speed/direction and power? Do you know anything about the layout of the turbines at this particular site since that has a huge impact on the power as you no doubt are aware.", "David Heffernan"], ["note that 'lag' is a term used mainly in analysis of data in time, referring to one thing occurring after another. This isn't a lag - it's perhaps more accurately called a shift - or maybe an offset - but shift is probably more common for distributions, they shift and scale.", "Spacedman"], ["i tried ploting it with out zero's but still there is a lag", "eliavs"], ["well yes mainly from literature and other works on wind for the purpose of wind farms", "eliavs"], ["judging from the graph, the problem is not the lag. What you have plotted is roughly goodness of fit. So it seems that Weibull distribution is not apropriate for your data. I see that there is a bunch up near zero, do you have zero values in your data? In that case you will need to model zero values separately. So first suggestion would be to try Weibull for non zero values. Also why Weibull, is there particular reason, some reference from similar work perhaps?", "mpiktas"], ["yup i have thanks to all that helped me!!", "eliavs"], ["+1, interesting question, you might find that soon you will have enough reputation :)", "mpiktas"], ["About the picture, post to some image hosting and put a link -- I'll convert it into a pasted-in picture.", "mbq"]]
[I] text: The 10 most recent comments on the post 'Analysing wind data with R' (post id 7146), with the display name of the user who wrote each:
    submitted values: 10 row(s): [["i thought of integrating seperetly until 4 m/s, between 4 and 15m/s and over 15m/s, and comparing it to a situation of 100% of the time a turbine working in optimal speed", "eliavs"], ["well untill 4 m/s there is no wind generation and the max is 15 m/s, wind stronger than 15 m/s will make the same amount of energy", "eliavs"], ["Regarding your question about energy, it's going to be difficult to answer. Do you know anything about your device? Do you know anything of the relationship between wind speed/direction and power? Do you know anything about the layout of the turbines at this particular site since that has a huge impact on the power as you no doubt are aware.", "David Heffernan"], ["note that 'lag' is a term used mainly in analysis of data in time, referring to one thing occurring after another. This isn't a lag - it's perhaps more accurately called a shift - or maybe an offset - but shift is probably more common for distributions, they shift and scale.", "Spacedman"], ["i tried ploting it with out zero's but still there is a lag", "eliavs"], ["well yes mainly from literature and other works on wind for the purpose of wind farms", "eliavs"], ["judging from the graph, the problem is not the lag. What you have plotted is roughly goodness of fit. So it seems that Weibull distribution is not apropriate for your data. I see that there is a bunch up near zero, do you have zero values in your data? In that case you will need to model zero values separately. So first suggestion would be to try Weibull for non zero values. Also why Weibull, is there particular reason, some reference from similar work perhaps?", "mpiktas"], ["yup i have thanks to all that helped me!!", "eliavs"], ["+1, interesting question, you might find that soon you will have enough reputation :)", "mpiktas"], ["About the picture, post to some image hosting and put a link -- I'll convert it into a pasted-in picture.", "mbq"]]
[J] text: The latest 10 comments on the post "Analysing wind data with R", newest first, with the display name of the user who left each (text, display name, creation date):

1. "i thought of integrating seperetly until 4 m/s, between 4 and 15m/s and over 15m/s, and comparing it to a situation of 100% of the time a turbine working in optimal speed" — eliavs (2011-02-14 08:50:44)
2. "well untill 4 m/s there is no wind generation and the max is 15 m/s, wind stronger than 15 m/s will make the same amount of energy" — eliavs (2011-02-14 08:48:50)
3. "Regarding your question about energy, it's going to be difficult to answer. Do you know anything about your device? Do you know anything of the relationship between wind speed/direction and power? Do you know anything about the layout of the turbines at this particular site since that has a huge impact on the power as you no doubt are aware." — David Heffernan (2011-02-13 21:58:04)
4. "note that 'lag' is a term used mainly in analysis of data in time, referring to one thing occurring after another. This isn't a lag - it's perhaps more accurately called a shift - or maybe an offset - but shift is probably more common for distributions, they shift and scale." — Spacedman (2011-02-13 10:28:50)
5. "i tried ploting it with out zero's but still there is a lag" — eliavs (2011-02-13 09:12:24)
6. "well yes mainly from literature and other works on wind for the purpose of wind farms" — eliavs (2011-02-13 09:08:17)
7. "judging from the graph, the problem is not the lag. What you have plotted is roughly goodness of fit. So it seems that Weibull distribution is not apropriate for your data. I see that there is a bunch up near zero, do you have zero values in your data? In that case you will need to model zero values separately. So first suggestion would be to try Weibull for non zero values. Also why Weibull, is there particular reason, some reference from similar work perhaps?" — mpiktas (2011-02-13 09:02:59)
8. "yup i have thanks to all that helped me!!" — eliavs (2011-02-13 08:49:57)
9. "+1, interesting question, you might find that soon you will have enough reputation :)" — mpiktas (2011-02-13 08:46:04)
10. "About the picture, post to some image hosting and put a link -- I'll convert it into a pasted-in picture." — mbq (2011-02-13 08:35:32)
    submitted values: 10 row(s): [["i thought of integrating seperetly until 4 m/s, between 4 and 15m/s and over 15m/s, and comparing it to a situation of 100% of the time a turbine working in optimal speed", "eliavs", "2011-02-14 08:50:44.0"], ["well untill 4 m/s there is no wind generation and the max is 15 m/s, wind stronger than 15 m/s will make the same amount of energy", "eliavs", "2011-02-14 08:48:50.0"], ["Regarding your question about energy, it's going to be difficult to answer. Do you know anything about your device? Do you know anything of the relationship between wind speed/direction and power? Do you know anything about the layout of the turbines at this particular site since that has a huge impact on the power as you no doubt are aware.", "David Heffernan", "2011-02-13 21:58:04.0"], ["note that 'lag' is a term used mainly in analysis of data in time, referring to one thing occurring after another. This isn't a lag - it's perhaps more accurately called a shift - or maybe an offset - but shift is probably more common for distributions, they shift and scale.", "Spacedman", "2011-02-13 10:28:50.0"], ["i tried ploting it with out zero's but still there is a lag", "eliavs", "2011-02-13 09:12:24.0"], ["well yes mainly from literature and other works on wind for the purpose of wind farms", "eliavs", "2011-02-13 09:08:17.0"], ["judging from the graph, the problem is not the lag. What you have plotted is roughly goodness of fit. So it seems that Weibull distribution is not apropriate for your data. I see that there is a bunch up near zero, do you have zero values in your data? In that case you will need to model zero values separately. So first suggestion would be to try Weibull for non zero values. Also why Weibull, is there particular reason, some reference from similar work perhaps?", "mpiktas", "2011-02-13 09:02:59.0"], ["yup i have thanks to all that helped me!!", "eliavs", "2011-02-13 08:49:57.0"], ["+1, interesting question, you might find that soon you will have enough reputation :)", "mpiktas", "2011-02-13 08:46:04.0"], ["About the picture, post to some image hosting and put a link -- I'll convert it into a pasted-in picture.", "mbq", "2011-02-13 08:35:32.0"]]

## Question 769
Question: Which superhero has the most durability published by Dark Horse Comics?
Hint: which superhero refers to superhero_name; most durability refers to MAX(attribute_value) WHERE attribute_name = 'durability'; published by Dark Horse Comics refers to publisher_name = 'Dark Horse Comics';
Reference SQL: SELECT T1.superhero_name FROM superhero AS T1 INNER JOIN hero_attribute AS T2 ON T1.id = T2.hero_id INNER JOIN attribute AS T3 ON T3.id = T2.attribute_id INNER JOIN publisher AS T4 ON T4.id = T1.publisher_id WHERE T4.publisher_name = 'Dark Horse Comics' AND T3.attribute_name = 'Durability' ORDER BY T2.attribute_value DESC NULLS LAST LIMIT 1
Reference result: 1 row(s): [["Dash"]]

[A] text: Dash — the Dark Horse Comics superhero with the highest Durability attribute value (95).
    submitted values: 1 row(s): [["Dash", "95"]]
[B] text: Dash (Dashiell Robert Parr), published by Dark Horse Comics, has the highest Durability attribute value of 95.
    submitted values: 1 row(s): [["Dash", "Dashiell Robert Parr", "95"]]
[C] text: Dash, with a durability of 95 — the highest among superheroes published by Dark Horse Comics.
    submitted values: 1 row(s): [["Dash", "95"]]
[D] text: Dash (Dashiell Robert Parr) has the highest Durability among Dark Horse Comics superheroes, with a value of 95.
    submitted values: 1 row(s): [["Dash", "95"]]
[E] text: Dash — the Dark Horse Comics superhero with the highest Durability attribute value (95).
    submitted values: 1 row(s): [["Dash", "95"]]
[F] text: Dash has the most durability among superheroes published by Dark Horse Comics, with a durability value of 95 (next highest is Jack-Jack at 70).
    submitted values: 1 row(s): [["Dash", "95"]]
[G] text: Dash — the Dark Horse Comics superhero with the highest Durability attribute value (95).
    submitted values: 1 row(s): [["Dash", "95"]]
[H] text: Dash (Dashiell Robert Parr) has the highest Durability rating among Dark Horse Comics superheroes, with a value of 95.
    submitted values: 1 row(s): [["Dash", "95"]]
[I] text: Dash has the highest durability (95) among superheroes published by Dark Horse Comics.
    submitted values: 1 row(s): [["Dash", "95"]]
[J] text: Dash (full name Dashiell Robert Parr), with a Durability of 95, has the highest durability among superheroes published by Dark Horse Comics.
    submitted values: 1 row(s): [["Dash", "95"]]

## Question 1195
Question: What is the average blood albumin level for female patients with a PLT greater than 400 who have been diagnosed with SLE?
Hint: average blood albumin level refers to AVG(ALB); female refers to SEX = 'F'; PLT greater than 400 refers to PLT > 400; diagnosed with SLE refers to Diagnosis= 'SLE'
Reference SQL: SELECT AVG(T2.ALB) FROM Patient AS T1 INNER JOIN Laboratory AS T2 ON T1.ID = T2.ID WHERE T2.PLT > 400 AND T1.Diagnosis = 'SLE' AND T1.SEX = 'F'
Reference result: 1 row(s): [["3.912307692307692"]]

[A] text: The average blood albumin level for female patients with SLE whose platelet count exceeded 400 is about 3.91 (3.9123), computed over the 65 laboratory measurements that have an albumin value (out of 71 qualifying visits; 6 had no albumin recorded). If patients with SLE listed alongside other diagnoses (e.g., "SLE, PSS, MCTD") are also counted, the average is 4.00 over 104 measurements.
    submitted values: 1 row(s): [["3.9123"]]
[B] text: The average blood albumin level for female SLE patients with platelet count greater than 400 is approximately 3.912 (3.9123).
    submitted values: 1 row(s): [["3.912307692307692"]]
[C] text: The average blood albumin level for female patients with PLT > 400 whose diagnosis includes SLE is 4.0 (based on 17 qualifying laboratory records).
    submitted values: 1 row(s): [["4.0"]]
[D] text: The average blood albumin (ALB) level for female patients with platelet count greater than 400 who are diagnosed with SLE is approximately 3.91 (about 3.912).
    submitted values: 1 row(s): [["3.912307692307692"]]
[E] text: The average blood albumin level for female patients with platelet count (PLT) greater than 400 diagnosed with SLE is approximately 3.91 (based on 11 patient records).
    submitted values: 1 row(s): [["3.912307692307692"]]
[F] text: Approximately 3.91 (3.9123076923076923). Among female patients diagnosed with SLE whose lab records show PLT > 400, the average blood albumin (ALB) across 22 lab records is 3.9123.
    submitted values: 1 row(s): [["SLE", "3.9123076923076923", "22"]]
[G] text: The average blood albumin level for female patients diagnosed with SLE whose platelet count exceeds 400 is about 3.91 (3.9123), based on 71 laboratory records.
    submitted values: 1 row(s): [["3.912307692307692"]]
[H] text: The average blood albumin (ALB) level for female patients diagnosed with SLE whose platelet count (PLT) is greater than 400 is approximately 3.91 g/dL (3.912307692307692), based on 65 non-null albumin records out of 71 qualifying lab tests.
    submitted values: 1 row(s): [["3.912307692307692"]]
[I] text: The average blood albumin (alb) level for female patients (sex = 'F') diagnosed with SLE whose platelet count (PLT) is greater than 400 is approximately 3.91 g/dL (3.9123), based on 65 albumin measurements from 71 qualifying lab records.
    submitted values: 1 row(s): [["3.912307692307692"]]
[J] text: The average blood albumin level for female patients with a platelet count greater than 400 who have been diagnosed with SLE is 3.91 (3.912307692307692), computed over 11 laboratory records.
    submitted values: 1 row(s): [["3.912307692307692"]]

## Question 798
Question: What is the publisher for Hawkman, Karate Kid and Speedy?
Hint: publisher refers to publisher_name; Hawkman refers to superhero_name = 'Hawkman'; Karate Kid refers to superhero_name = 'Karate Kid'; Speedy refers to superhero_name = 'Speedy';
Reference SQL: SELECT T2.publisher_name FROM superhero AS T1 INNER JOIN publisher AS T2 ON T1.publisher_id = T2.id WHERE T1.superhero_name IN ('Hawkman', 'Karate Kid', 'Speedy')
Reference result: 3 row(s): [["DC Comics"], ["DC Comics"], ["DC Comics"]]

[A] text: All three — Hawkman, Karate Kid, and Speedy — are published by DC Comics.
    submitted values: 3 row(s): [["Hawkman", "DC Comics"], ["Karate Kid", "DC Comics"], ["Speedy", "DC Comics"]]
[B] text: All three characters — Hawkman, Karate Kid and Speedy — are published by DC Comics.
    submitted values: 1 row(s): [["DC Comics"]]
[C] text: All three characters — Hawkman, Karate Kid and Speedy — are published by DC Comics.
    submitted values: 1 row(s): [["DC Comics"]]
[D] text: All three — Hawkman, Karate Kid and Speedy — are published by DC Comics.
    submitted values: 3 row(s): [["Hawkman", "DC Comics"], ["Karate Kid", "DC Comics"], ["Speedy", "DC Comics"]]
[E] text: Hawkman, Karate Kid and Speedy are all published by DC Comics.
    submitted values: 3 row(s): [["Hawkman", "DC Comics"], ["Karate Kid", "DC Comics"], ["Speedy", "DC Comics"]]
[F] text: All three superheroes — Hawkman, Karate Kid and Speedy — are published by DC Comics.
    submitted values: 1 row(s): [["DC Comics"]]
[G] text: All three superheroes — Hawkman, Karate Kid and Speedy — are published by DC Comics.
    submitted values: 1 row(s): [["DC Comics"]]
[H] text: Hawkman, Karate Kid and Speedy are all published by DC Comics.
    submitted values: 3 row(s): [["Hawkman", "DC Comics"], ["Karate Kid", "DC Comics"], ["Speedy", "DC Comics"]]
[I] text: All three — Hawkman, Karate Kid and Speedy — are published by DC Comics.
    submitted values: 3 row(s): [["Hawkman", "DC Comics"], ["Karate Kid", "DC Comics"], ["Speedy", "DC Comics"]]
[J] text: All three — Hawkman, Karate Kid and Speedy — are published by DC Comics.
    submitted values: 1 row(s): [["DC Comics"]]

## Question 36
Question: Under whose administration is the school with the highest number of students scoring 1500 or more on the SAT? Indicate their full names.
Hint: full name means first name, last name; There are at most 3 administrators for each school; SAT Scores are greater or equal to 1500 refers to NumGE1500
Reference SQL: SELECT T2.AdmFName1, T2.AdmLName1, T2.AdmFName2, T2.AdmLName2, T2.AdmFName3, T2.AdmLName3 FROM satscores AS T1 INNER JOIN schools AS T2 ON T1.cds = T2.CDSCode ORDER BY T1.NumGE1500 DESC NULLS LAST LIMIT 1
Reference result: 1 row(s): [["Michelle", "King", "", "", "", ""]]

[A] text: Lowell High (San Francisco Unified) has the most students scoring 1500+ on the SAT (561). It is under the administration of Andrew Ishibashi.
    submitted values: 1 row(s): [["Andrew", "Ishibashi"]]
[B] text: The school with the highest number of students scoring 1500 or more on the SAT (numge1500 = 5837, CDS 19647330000000, in Los Angeles Unified) is under the administration of Michelle King (first name Michelle, last name King; email michelle.king@lausd.net).
    submitted values: 1 row(s): [["Michelle", "King"]]
[C] text: Lowell High School (San Francisco Unified) has the most students scoring 1500+ on the SAT (561, school-level record). It is under the administration of Andrew Ishibashi, whose full name is Andrew Ishibashi (email ishibashia@sfusd.edu).
    submitted values: 1 row(s): [["Andrew", "Ishibashi"]]
[D] text: Lowell High (San Francisco Unified) has the highest number of students scoring 1500 or more on the SAT (561 test takers). It is under the administration of Andrew Ishibashi.
    submitted values: 1 row(s): [["Andrew", "Ishibashi"]]
[E] text: The school with the highest number of students scoring 1500 or more on the SAT is Lowell High (San Francisco Unified), with 561 such students. It is under the administration of Andrew Ishibashi (full name: Andrew Ishibashi), the only administrator listed for that school.
    submitted values: 1 row(s): [["Andrew", "Ishibashi"]]
[F] text: The school with the most students scoring 1500+ on the SAT is Lowell High (San Francisco Unified, numge1500 = 561). It is under the administration of Andrew Ishibashi.
    submitted values: 1 row(s): [["Andrew", "Ishibashi"]]
[G] text: Lowell High School (San Francisco Unified, CDS 38684783833407) has the most students scoring 1500+ on the SAT (561). It is under the administration of Andrew Ishibashi.
    submitted values: 1 row(s): [["Andrew", "Ishibashi"]]
[H] text: The school with the highest number of students scoring 1500 or more on the SAT is Lowell High (San Francisco Unified), with 561 such test takers (rtype = S, school-level record). Its administrator is Andrew Ishibashi.
    submitted values: 1 row(s): [["Andrew", "Ishibashi"]]
[I] text: Lowell High (San Francisco Unified, CDS 38684783833407) has the most students scoring 1500+ on the SAT (561). It is administered by Andrew Ishibashi.
    submitted values: 1 row(s): [["Andrew", "Ishibashi"]]

## Question 1252
Question: Among the patients with a normal Ig G level, how many of them have symptoms?
Hint: normal Ig G level refers to IGG > 900 and IGG < 2000; have symptoms refers to Symptoms IS NOT NULL;
Reference SQL: SELECT COUNT(T1.ID) FROM Patient AS T1 INNER JOIN Laboratory AS T2 ON T1.ID = T2.ID INNER JOIN Examination AS T3 ON T3.ID = T2.ID WHERE T2.IGG BETWEEN 900 AND 2000 AND NOT T3.Symptoms IS NULL
Reference result: 1 row(s): [["4"]]

[A] text: Among patients with a normal IgG level, only 1 patient has symptoms (patient id 1567380, presenting with thrombophlebitis).
    submitted values: 1 row(s): [["1"]]
[B] text: Only 1 patient has both a normal IgG level (900 < IgG < 2000) and recorded symptoms — patient id 1567380 (symptoms: thrombophlebitis; four laboratory records with IgG 902–1023). All other patients with a normal IgG level have no recorded symptoms.
    submitted values: 1 row(s): [["1"]]
[C] text: Only 1 patient. Among patients whose Ig G level is within the normal range (900 < IgG < 2000), just one (id 1567380, symptom "thrombophlebitis") has recorded symptoms.
    submitted values: 1 row(s): [["1"]]
[D] text: Only 1 patient has both a normal IgG level (900 < IgG < 2000) and recorded symptoms — patient 1567380 (symptom: thrombophlebitis).
    submitted values: 1 row(s): [["1"]]

## Question 1145
Question: Which top 4 leagues had the most games in the 2015-2016 season?
Hint: in the 2015-2016 season refers to season = '2015/2016'; league with most games refers to League.name where MAX(COUNT(id))
Reference SQL: SELECT t1.name FROM League AS t1 INNER JOIN Match AS t2 ON t1.id = t2.league_id WHERE t2.season = '2015/2016' GROUP BY t1.name ORDER BY COUNT(t2.id) DESC NULLS LAST LIMIT 4
Reference result: 4 row(s): [["Italy Serie A"], ["Spain LIGA BBVA"], ["England Premier League"], ["France Ligue 1"]]

[A] text: In the 2015/2016 season the four leagues with the most games were all tied at 380 matches: England Premier League, France Ligue 1, Italy Serie A and Spain LIGA BBVA.
    submitted values: 4 row(s): [["England Premier League", "380"], ["France Ligue 1", "380"], ["Italy Serie A", "380"], ["Spain LIGA BBVA", "380"]]
[B] text: The top 4 leagues by number of games in the 2015/2016 season were England Premier League, France Ligue 1, Italy Serie A and Spain LIGA BBVA, each with 380 games (a four-way tie for the most, ahead of Netherlands Eredivisie, Germany 1. Bundesliga and Portugal Liga ZON Sagres at 306).
    submitted values: 4 row(s): [["England Premier League", "380"], ["France Ligue 1", "380"], ["Italy Serie A", "380"], ["Spain LIGA BBVA", "380"]]
[C] text: In the 2015/2016 season, four leagues each hosted the most games (380 each): Italy Serie A, France Ligue 1, England Premier League, and Spain LIGA BBVA. (The next-highest leagues had only 306 games.)
    submitted values: 4 row(s): [["Italy Serie A", "380"], ["France Ligue 1", "380"], ["England Premier League", "380"], ["Spain LIGA BBVA", "380"]]
[D] text: In the 2015/2016 season, four leagues each staged the most games (380 each): England Premier League, France Ligue 1, Italy Serie A and Spain LIGA BBVA. The next highest were Germany 1. Bundesliga and Portugal Liga ZON Sagres with 306 games each.
    submitted values: 4 row(s): [["England Premier League", "380"], ["France Ligue 1", "380"], ["Italy Serie A", "380"], ["Spain LIGA BBVA", "380"]]
[E] text: The four leagues with the most games in the 2015/2016 season were England Premier League, France Ligue 1, Italy Serie A and Spain LIGA BBVA, each with 380 matches (they tie for the top spot; the next highest are Germany 1. Bundesliga, Netherlands Eredivisie and Portugal Liga ZON Sagres at 306).
    submitted values: 4 row(s): [["England Premier League", "380"], ["France Ligue 1", "380"], ["Italy Serie A", "380"], ["Spain LIGA BBVA", "380"]]
[F] text: The top 4 leagues by number of games in the 2015/2016 season each had 380 games: England Premier League (id 1729), France Ligue 1 (4769), Italy Serie A (10257) and Spain LIGA BBVA (21518). The next-highest leagues (Germany 1. Bundesliga, Portugal Liga ZON Sagres, Netherlands Eredivisie) had 306 games each, outside the top 4.
    submitted values: 4 row(s): [["England Premier League", "380"], ["France Ligue 1", "380"], ["Italy Serie A", "380"], ["Spain LIGA BBVA", "380"]]
[G] text: In the 2015/2016 season, four leagues each staged the most games (380 each): Italy Serie A, France Ligue 1, England Premier League and Spain LIGA BBVA.
    submitted values: 4 row(s): [["Italy Serie A", "380"], ["France Ligue 1", "380"], ["England Premier League", "380"], ["Spain LIGA BBVA", "380"]]
[H] text: In the 2015/2016 season, four leagues each staged the most matches (380 each): France Ligue 1, Spain LIGA BBVA, Italy Serie A and England Premier League.
    submitted values: 4 row(s): [["France Ligue 1"], ["Spain LIGA BBVA"], ["Italy Serie A"], ["England Premier League"]]
[I] text: Four leagues are tied for the most games in the 2015/2016 season, each with 380 matches: England Premier League, France Ligue 1, Italy Serie A, and Spain LIGA BBVA. (Next highest: Germany 1. Bundesliga, Netherlands Eredivisie and Portugal Liga ZON Sagres with 306 each.)
    submitted values: 4 row(s): [["England Premier League", "380"], ["France Ligue 1", "380"], ["Italy Serie A", "380"], ["Spain LIGA BBVA", "380"]]
[J] text: The top 4 leagues by games in the 2015/2016 season were Italy Serie A, France Ligue 1, England Premier League and Spain LIGA BBVA, each with 380 games (the remaining leagues had fewer: Germany 1. Bundesliga, Portugal Liga ZON Sagres and Netherlands Eredivisie with 306, Belgium Jupiler League and Poland Ekstraklasa with 240, Scotland Premier League 228, Switzerland Super League 180).
    submitted values: 4 row(s): [["Italy Serie A", "380"], ["France Ligue 1", "380"], ["England Premier League", "380"], ["Spain LIGA BBVA", "380"]]

## Question 705
Question: Give the user's reputation and up vote number of the user that commented "fine, you win :)".
Hint: Text = 'fine, you win :)';
Reference SQL: SELECT T2.Reputation, T2.UpVotes FROM comments AS T1 INNER JOIN users AS T2 ON T1.UserId = T2.Id WHERE T1.Text = 'fine, you win :)'
Reference result: 1 row(s): [["2316", "74"]]

[A] text: The user who commented "fine, you win :)" has a reputation of 2316 and 74 up votes.
    submitted values: 1 row(s): [["fine, you win :)", "2316", "74"]]
[B] text: The comment "fine, you win :)" was posted by user id 74, whose reputation is 2316 and up vote count is 74.
    submitted values: 1 row(s): [["fine, you win :)", "74", "2316", "74"]]
[C] text: The user who commented "fine, you win :)" is user id 74 (comment id 206). Their reputation is 2316 and their up vote (upvotes) number is 74.
    submitted values: 1 row(s): [["2316", "74"]]
[D] text: The user who commented "fine, you win :)" (user id 74) has a reputation of 2316 and 74 up votes.
    submitted values: 1 row(s): [["2316", "74"]]
[E] text: The user who commented "fine, you win :)" has a reputation of 2316 and 74 upvotes.
    submitted values: 1 row(s): [["2316", "74"]]
[F] text: The user who commented "fine, you win :)" is Neil McGuigan (user id 74). Their reputation is 2316 and their up vote number (upvotes) is 74.
    submitted values: 1 row(s): [["Neil McGuigan", "2316", "74"]]
[G] text: Exactly one comment reads "fine, you win :)" (comment id 206), posted by user 74 (Neil McGuigan). That user's reputation is 2316 and up vote number is 74.
    submitted values: 1 row(s): [["Neil McGuigan", "2316", "74"]]
[H] text: The comment "fine, you win :)" was made by user 74 (Neil McGuigan), who has a reputation of 2316 and 74 up votes.
    submitted values: 2 row(s): [["reputation", "2316"], ["upvotes", "74"]]
[I] text: The user who commented "fine, you win :)" is Neil McGuigan (user id 74), with a reputation of 2316 and 74 up votes.
    submitted values: 1 row(s): [["Neil McGuigan", "2316", "74"]]
[J] text: The comment "fine, you win :)" was made by user Neil McGuigan (userid 74), whose reputation is 2316 and who has 74 up votes.
    submitted values: 1 row(s): [["2316", "74"]]
