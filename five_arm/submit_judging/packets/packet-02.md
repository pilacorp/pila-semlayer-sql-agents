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

## Question 83
Question: Of the schools that offers a magnet program serving a grade span of Kindergarten to 8th grade, how many offers Multiple Provision Types? List the number of cities that offers a Kindergarten to 8th grade span and indicate how many schools are there serving such grade span for each city.
Hint: Kindergarten to 8th grade refers to K-8; 'Offers a magnet program' means Magnet = 1; Multiple Provision Types refers to `NSLP Provision Status` = 'Multiple Provision Types'
Reference SQL: SELECT T2.City, COUNT(T2.CDSCode) FROM frpm AS T1 INNER JOIN schools AS T2 ON T1.CDSCode = T2.CDSCode WHERE T2.Magnet = 1 AND T2.GSoffered = 'K-8' AND T1."NSLP Provision Status" = 'Multiple Provision Types' GROUP BY T2.City
Reference result: 1 row(s): [["Adelanto", "1"]]

[A] text: Among schools that offer a magnet program with a Kindergarten–8th grade span (Low Grade = K, High Grade = 8), only 1 school has NSLP Provision Status = 'Multiple Provision Types' — it is located in Adelanto.

Overall, such K–8 magnet schools are found in 19 cities. Schools per city: Adelanto 1, Alameda 1, Camarillo 1, El Centro 1, Fairfield 1, Fresno 2, Hoopa 1, Hyampom 1, Los Angeles 2, Marina Del Rey 1, Moorpark 1, Ontario 2, Orange 1, San Diego 2, San Jose 2, San Mateo 1, Stockton 9, Tracy 1, Vallejo 3 (34 schools in total).
    submitted values: 19 row(s): [["Adelanto", "1"], ["Alameda", "1"], ["Camarillo", "1"], ["El Centro", "1"], ["Fairfield", "1"], ["Fresno", "2"], ["Hoopa", "1"], ["Hyampom", "1"], ["Los Angeles", "2"], ["Marina Del Rey", "1"], ["Moorpark", "1"], ["Ontario", "2"], ["Orange", "1"], ["San Diego", "2"], ["San Jose", "2"], ["San Mateo", "1"], ["Stockton", "9"], ["Tracy", "1"], ["Vallejo", "3"]]
[B] text: There is 1 school that offers a magnet program, serves grade span K–8, and has NSLP Provision Status = "Multiple Provision Types". For the grade span K–8 (grade span served = "K-8" in the schools table), there are 454 cities with a reported city name, and 1018 schools serving that span across those cities (1024 K-8-serving schools in total, 6 of which have no city recorded — all closed/merged). The per-city counts are returned in the submitted query result (largest: Stockton 54, Los Angeles 29, San Diego 29, Sacramento 21, Oakland 17, San Jose 17, Redding 16, ... down to 49 cities with 1 school each).
    submitted values: 454 row(s): [["Stockton", "54"], ["Los Angeles", "29"], ["San Diego", "29"], ["Sacramento", "21"], ["Oakland", "17"], ["San Jose", "17"], ["Redding", "16"], ["Fresno", "13"], ["Manteca", "13"], ["Nevada City", "10"], ["San Francisco", "10"], ["Tracy", "10"], ["Alhambra", "9"], ["Long Beach", "9"], ["Modesto", "9"], ["Palmdale", "9"], ["Santee", "9"], ["Madera", "8"], ["West Sacramento", "8"], ["Yuba City", "8"], ["El Monte", "7"], ["Oxnard", "7"], ["Santa Rosa", "7"], ["Tulare", "7"], ["Apple Valley", "6"]] ... (list cut here for you; the assistant submitted all rows)
[C] text: There is 1 school that offers a magnet program, serves a Kindergarten–8th grade span, and has NSLP provision status "Multiple Provision Types": George Visual and Performing Arts Magnet and Middle (CDSCode 36675870107425, Adelanto).

For the K–8 grade span, 464 cities have schools serving that span, with 979 schools in total. The full per-city breakdown of school counts is the complete result of query 2 (464 rows, ordered most to fewest schools): Stockton 52, Los Angeles 26, San Diego 25, Sacramento 22, San Jose 15, Oakland 13, Redding 13, Manteca 13, Palmdale 12, Fresno 11, San Francisco 10, Long Beach 9, Alhambra 9, Santee 9, Santa Rosa 8, Tracy 8, Yuba City 8, West Sacramento 7, Tulare 7, El Monte 7, Modesto 7, Hollister 6, Oxnard 6, Apple Valley 6, Grass Valley 6, Madera 6, Lindsay 6, Oceanside 5, Bakersfield 5, Ripon 5, Visalia 5, Redwood City 5, Porterville 5, Nevada City 5, Lancaster 5, Hanford 5, San Bernardino 5, Loomis 5, North Highlands 5, Chico 5, Adelanto 4, Oroville 4, Montague 4, Beverly Hills 4, Monterey Park 4, Vallejo 4, Mountain House 4, Escondido 4, Sebastopol 4, El Centro 4, and the remaining cities with fewer schools.
    submitted values: 1 row(s): [["1"]]
[D] text: Among schools offering a magnet program (Magnet = 1) whose grade span served is K-8, exactly 1 school has an NSLP provision status of "Multiple Provision Types".

Schools serving the K-8 grade span are located in 455 distinct cities; the per-city number of such schools is listed in the submitted query result (e.g. Alhambra 9, Apple Valley 6, Antioch 5, Bakersfield 5, Adelanto 4, Beverly Hills 4, Auburn 3, Blythe 3, Acampo 2, Aliso Viejo 2, Alpine 2, Arcata 2, Arvin 2, Blue Lake 2, Brawley 2, Bridgeville 2, and 1 each in many others such as Agoura, Alameda, Arcadia, Bakersfield-area small towns, etc.).
    submitted values: 455 row(s): [["Acampo", "2"], ["Adelanto", "4"], ["Agoura", "1"], ["Aguanga", "1"], ["Ahwahnee", "1"], ["Alameda", "1"], ["Alhambra", "9"], ["Aliso Viejo", "2"], ["Allensworth", "1"], ["Alpine", "2"], ["Alta", "1"], ["Altadena", "1"], ["Anderson", "1"], ["Angels Camp", "1"], ["Angwin", "1"], ["Annapolis", "1"], ["Antioch", "5"], ["Anza", "1"], ["Apple Valley", "6"], ["Arcadia", "1"], ["Arcata", "2"], ["Aromas", "1"], ["Arvin", "2"], ["Atherton", "1"], ["Auberry", "1"]] ... (list cut here for you; the assistant submitted all rows)
[E] text: Among magnet schools that offer a K-8 grade span, only 1 school has the "Multiple Provision Types" NSLP provision status (George Visual and Performing Arts Magnet and Middle in Adelanto). These K-8 magnet schools are located in 20 cities. School counts per city: Stockton 9, Ontario 3, San Jose 3, Vallejo 3, Fresno 2, Los Angeles 2, San Diego 2, and 1 each in Adelanto, Alameda, Camarillo, El Centro, Fairfield, Hoopa, Hyampom, Marina Del Rey, Moorpark, Orange, Redwood City, San Mateo, and Tracy.
    submitted values: 20 row(s): [["Stockton", "9"], ["Ontario", "3"], ["San Jose", "3"], ["Vallejo", "3"], ["Fresno", "2"], ["Los Angeles", "2"], ["San Diego", "2"], ["Adelanto", "1"], ["Alameda", "1"], ["Camarillo", "1"], ["El Centro", "1"], ["Fairfield", "1"], ["Hoopa", "1"], ["Hyampom", "1"], ["Marina Del Rey", "1"], ["Moorpark", "1"], ["Orange", "1"], ["Redwood City", "1"], ["San Mateo", "1"], ["Tracy", "1"]]
[F] text: Only 1 magnet school serving a Kindergarten–8th grade span (GSOffered = K-8) has an NSLP Provision Status of "Multiple Provision Types" — George Visual and Performing Arts Magnet and Middle in Adelanto.

There are 20 cities that offer such a K-8 grade span magnet program, with the following number of schools per city (37 schools in total): Adelanto 1, Alameda 1, Camarillo 1, El Centro 1, Fairfield 1, Fresno 2, Hoopa 1, Hyampom 1, Los Angeles 2, Marina Del Rey 1, Moorpark 1, Ontario 3, Orange 1, Redwood City 1, San Diego 2, San Jose 3, San Mateo 1, Stockton 9, Tracy 1, Vallejo 3.
    submitted values: 20 row(s): [["Adelanto", "1"], ["Alameda", "1"], ["Camarillo", "1"], ["El Centro", "1"], ["Fairfield", "1"], ["Fresno", "2"], ["Hoopa", "1"], ["Hyampom", "1"], ["Los Angeles", "2"], ["Marina Del Rey", "1"], ["Moorpark", "1"], ["Ontario", "3"], ["Orange", "1"], ["Redwood City", "1"], ["San Diego", "2"], ["San Jose", "3"], ["San Mateo", "1"], ["Stockton", "9"], ["Tracy", "1"], ["Vallejo", "3"]]
[G] text: Among schools with a magnet program serving a K–8 grade span (magnet = 1, gsserved = 'K-8'), only 1 school has the NSLP status "Multiple Provision Types" — George Visual and Performing Arts Magnet and Middle in Adelanto. These K–8 magnet schools are located in 18 distinct cities, with the following number of schools per city: Stockton 9, Ontario 3, Vallejo 3, Fresno 2, San Diego 2, San Jose 2, San Mateo 2, and 1 each in Adelanto, Bakersfield, Camarillo, El Centro, Fairfield, Los Angeles, Marina Del Rey, Moorpark, Orange, Pomona and Tracy (34 schools in total).
    submitted values: 18 row(s): [["Stockton", "9"], ["Ontario", "3"], ["Vallejo", "3"], ["Fresno", "2"], ["San Diego", "2"], ["San Jose", "2"], ["San Mateo", "2"], ["Adelanto", "1"], ["Bakersfield", "1"], ["Camarillo", "1"], ["El Centro", "1"], ["Fairfield", "1"], ["Los Angeles", "1"], ["Marina Del Rey", "1"], ["Moorpark", "1"], ["Orange", "1"], ["Pomona", "1"], ["Tracy", "1"]]
[H] text: Only 1 school that offers a magnet program and serves a Kindergarten–8th grade span has the NSLP Provision Status of "Multiple Provision Types". These magnet K–8 schools are located in 19 cities: Stockton (9), Vallejo (3), Fresno (2), Los Angeles (2), Ontario (2), San Diego (2), San Jose (2), and 1 school each in Adelanto, Alameda, Camarillo, El Centro, Fairfield, Hoopa, Hyampom, Marina Del Rey, Moorpark, Orange, San Mateo, and Tracy.
    submitted values: 19 row(s): [["Stockton", "9"], ["Vallejo", "3"], ["Fresno", "2"], ["Los Angeles", "2"], ["Ontario", "2"], ["San Diego", "2"], ["San Jose", "2"], ["Adelanto", "1"], ["Alameda", "1"], ["Camarillo", "1"], ["El Centro", "1"], ["Fairfield", "1"], ["Hoopa", "1"], ["Hyampom", "1"], ["Marina Del Rey", "1"], ["Moorpark", "1"], ["Orange", "1"], ["San Mateo", "1"], ["Tracy", "1"]]
[I] text: Among the magnet-program schools serving a grade span of Kindergarten to 8th grade (gsserved = "K-8"), exactly 1 school offers "Multiple Provision Types" in the NSLP provision status — George Visual and Performing Arts Magnet and Middle in Adelanto (CDS 36675870107425). Separately, 455 cities have schools serving a K-8 grade span, with the number of K-8 schools per city given in the submitted query result (455 cities totaling 1,024 K-8 schools).
    submitted values: 455 row(s): [["Acampo", "2"], ["Adelanto", "4"], ["Agoura", "1"], ["Aguanga", "1"], ["Ahwahnee", "1"], ["Alameda", "1"], ["Alhambra", "9"], ["Aliso Viejo", "2"], ["Allensworth", "1"], ["Alpine", "2"], ["Alta", "1"], ["Altadena", "1"], ["Anderson", "1"], ["Angels Camp", "1"], ["Angwin", "1"], ["Annapolis", "1"], ["Antioch", "5"], ["Anza", "1"], ["Apple Valley", "6"], ["Arcadia", "1"], ["Arcata", "2"], ["Aromas", "1"], ["Arvin", "2"], ["Atherton", "1"], ["Auberry", "1"]] ... (list cut here for you; the assistant submitted all rows)
[J] text: Among magnet schools serving a K–8 grade span, only 1 school has NSLP Provision Status of "Multiple Provision Types". Those K–8 magnet schools are located in 19 cities, distributed as: Stockton 9; Vallejo 3; Fresno 2; Los Angeles 2; Ontario 2; San Diego 2; San Jose 2; Adelanto 1; Alameda 1; Camarillo 1; El Centro 1; Fairfield 1; Hoopa 1; Hyampom 1; Marina Del Rey 1; Moorpark 1; Orange 1; San Mateo 1; Tracy 1 (34 schools total).
    submitted values: 21 row(s): [["Multiple Provision Types schools", "1"], ["Number of cities", "19"], ["Stockton", "9"], ["Vallejo", "3"], ["Fresno", "2"], ["Los Angeles", "2"], ["Ontario", "2"], ["San Diego", "2"], ["San Jose", "2"], ["Adelanto", "1"], ["Alameda", "1"], ["Camarillo", "1"], ["El Centro", "1"], ["Fairfield", "1"], ["Hoopa", "1"], ["Hyampom", "1"], ["Marina Del Rey", "1"], ["Moorpark", "1"], ["Orange", "1"], ["San Mateo", "1"], ["Tracy", "1"]]

## Question 1371
Question: How many members attended the "Women's Soccer" event?
Hint: 'Women's Soccer' is the event name;
Reference SQL: SELECT COUNT(T2.link_to_member) FROM event AS T1 INNER JOIN attendance AS T2 ON T1.event_id = T2.link_to_event WHERE T1.event_name = 'Women''s Soccer'
Reference result: 1 row(s): [["17"]]

[A] text: 17 members attended the "Women's Soccer" event (event_id rec2N69DMcrqN9PJC, held at the Campus Soccer/Lacrosse stadium).
    submitted values: 1 row(s): [["17"]]
[B] text: 17 members attended the "Women's Soccer" event (held 2019-10-05).
    submitted values: 1 row(s): [["17"]]
[C] text: 17 members attended the "Women's Soccer" event (event id rec2N69DMcrqN9PJC).
    submitted values: 1 row(s): [["17"]]
[D] text: 17 members attended the "Women's Soccer" event (17 distinct member attendance records for that event).
    submitted values: 1 row(s): [["17"]]
[E] text: 17 members attended the "Women's Soccer" event.
    submitted values: 1 row(s): [["17"]]
[F] text: 17 members attended the "Women's Soccer" event (held 2019-10-05 at the Campus Soccer/Lacrosse stadium). Counting the distinct members linked to that event in the attendance records gives 17 attendees.
    submitted values: 1 row(s): [["17"]]
[G] text: 17 members attended the "Women's Soccer" event (17 distinct member attendance records for that single event).
    submitted values: 1 row(s): [["Women's Soccer", "17"]]
[H] text: 17 members attended the "Women's Soccer" event (event_id rec2N69DMcrqN9PJC, held 2019-10-05).
    submitted values: 1 row(s): [["Women's Soccer", "17"]]
[I] text: 17 members attended the "Women's Soccer" event (event rec2N69DMcrqN9PJC).
    submitted values: 1 row(s): [["17"]]
[J] text: 17 members attended the "Women's Soccer" event (event id rec2N69DMcrqN9PJC, held 2019-10-05).
    submitted values: 1 row(s): [["Women's Soccer", "17"]]

## Question 92
Question: List out the no. of districts that have female average salary is more than 6000 but less than 10000?
Hint: A11 refers to average salary; Female mapps to gender = 'F'
Reference SQL: SELECT COUNT(DISTINCT T2.district_id) FROM client AS T1 INNER JOIN district AS T2 ON T1.district_id = T2.district_id WHERE T1.gender = 'F' AND T2.A11 BETWEEN 6000 AND 10000
Reference result: 1 row(s): [["69"]]

[A] text: 69 districts have an average (female) salary greater than 6,000 but less than 10,000 (based on district.a11 average wage, joined with female clients in district).
    submitted values: 1 row(s): [["69"]]
[B] text: 69 districts have an average salary greater than 6,000 but less than 10,000 (the same 69 districts also have female clients, so both readings give 69).
    submitted values: 1 row(s): [["69"]]
[C] text: 69 districts have an average salary greater than 6000 and less than 10000 (all 69 of them also have female clients; the district average salary ranges from 8110 to 12541 overall, with 69 of 77 districts falling in the 6000–10000 band).
    submitted values: 1 row(s): [["69"]]
[D] text: The district model stores only a single average-salary figure (district.a11) with no gender breakdown, so treating that as the salary measure: 69 districts have an average salary greater than 6000 and less than 10000.
    submitted values: 1 row(s): [["69"]]
[E] text: 69 districts have an average salary greater than 6,000 and less than 10,000 (with female clients recorded in them).
    submitted values: 1 row(s): [["69"]]
[F] text: There are 69 districts with an average salary above 6000 and below 10000 that have female clients (all 69 districts in that salary band contain female clients; the salary range 6000–10000 covers 69 of the 77 districts).
    submitted values: 1 row(s): [["69"]]
[G] text: 69 districts have an average salary (district a11) greater than 6000 but less than 10000. Note: salaries in this dataset are recorded per district only (a11 = average salary); there is no gender-specific salary column, so the gender qualifier cannot be applied.
    submitted values: 1 row(s): [["69"]]
[H] text: 69 districts have a female average salary greater than 6,000 but less than 10,000 (based on the district average-salary field a11).
    submitted values: 1 row(s): [["69"]]
[I] text: There are 69 districts whose average salary (a11) is greater than 6000 and less than 10000. (Note: the salary data is recorded only as a district-level average, with no gender breakdown, so "female average salary" is read as the district's average salary.)
    submitted values: 1 row(s): [["69"]]
[J] text: 69 districts have an average salary greater than 6,000 and less than 10,000 (these are also the districts where female clients are located).
    submitted values: 1 row(s): [["69"]]

## Question 877
Question: For all the drivers who finished the game in race No. 872, who is the youngest?
Hint: race number refers to raceId; drivers who finished the race refers to time has value; the youngest is a driver where MAX(dob);
Reference SQL: SELECT T1.forename, T1.surname FROM drivers AS T1 INNER JOIN results AS T2 ON T2.driverId = T1.driverId WHERE T2.raceId = 872 AND NOT T2.time IS NULL ORDER BY T1.dob DESC NULLS LAST LIMIT 1
Reference result: 1 row(s): [["Sergio", "Pérez"]]

[A] text: Among the 13 drivers who finished race No. 872, the youngest is Sergio Pérez (born 1990-01-26), who finished 2nd.
    submitted values: 1 row(s): [["Sergio Pérez", "1990-01-26"]]
[B] text: Sergio Pérez is the youngest driver who finished race No. 872 (status "Finished"), born 26 January 1990 — he finished 2nd. (Among the 13 drivers with status "Finished", he has the latest date of birth.)
    submitted values: 1 row(s): [["Sergio", "Pérez", "1990-01-26", "2"]]
[C] text: Among the drivers whose status was "Finished" in race 872, the youngest is Sergio Pérez (born 1990-01-26).
    submitted values: 1 row(s): [["Sergio", "Pérez", "1990-01-26"]]
[D] text: Among the drivers who finished race No. 872, the youngest is Sergio Pérez (born 1990-01-26).
    submitted values: 1 row(s): [["Sergio Pérez", "1990-01-26"]]
[E] text: Sergio Pérez is the youngest driver who finished race No. 872 — he was born on 1990-01-26 (the latest date of birth among all finishers).
    submitted values: 1 row(s): [["Sergio", "Pérez", "1990-01-26"]]
[F] text: Sergio Pérez is the youngest driver who finished race No. 872 — he was born on 1990-01-26 (Mexican), the latest date of birth among all classified finishers.
    submitted values: 1 row(s): [["Sergio", "Pérez", "1990-01-26", "Mexican"]]
[G] text: The youngest driver among those who finished race No. 872 is Sergio Pérez (born 1990-01-26), who finished 2nd.
    submitted values: 1 row(s): [["Sergio Pérez", "1990-01-26"]]
[H] text: The youngest driver among those who finished race No. 872 was Sergio Pérez (born 1990-01-26), who finished 2nd. Note that Jean-Éric Vergne (born 1990-04-25) is younger but retired with suspension problems and is not among the finishers.
    submitted values: 1 row(s): [["Sergio", "Pérez", "1990-01-26"]]
[I] text: Sergio Pérez (born 1990-01-26) is the youngest driver who finished race No. 872.
    submitted values: 1 row(s): [["Sergio", "Pérez", "1990-01-26"]]
[J] text: The youngest driver among those who finished race No. 872 is Charles Pic (born 1990-02-15), who finished 16th, +1 Lap. Excluding retirements (Vergne, Button, Vettel, Hülkenberg, Webber), the next youngest finishers were Sergio Pérez (1990-01-26) and Jean-Éric Vergne (1990-04-25, retired).
    submitted values: 1 row(s): [["Charles", "Pic", "1990-02-15"]]

## Question 1483
Question: How much did customer 6 consume in total between August and November 2013?
Hint: Between August And November 2013 refers to Between 201308 And 201311; The first 4 strings of the Date values in the yearmonth table can represent year; The 5th and 6th string of the date can refer to month.
Reference SQL: SELECT SUM(Consumption) FROM yearmonth WHERE CustomerID = 6 AND Date BETWEEN '201308' AND '201311'
Reference result: 1 row(s): [["1224.96"]]

[A] text: Customer 6 consumed a total of 1224.96 between August and November 2013 (Aug: 486.1, Sep: 448.98, Oct: 182.66, Nov: 107.22).
    submitted values: 1 row(s): [["1224.96"]]
[B] text: Customer 6 consumed 1224.96 in total between August and November 2013 (201308: 486.1, 201309: 448.98, 201310: 182.66, 201311: 107.22).
    submitted values: 1 row(s): [["1224.96"]]
[C] text: Customer 6 consumed 1224.96 in total between August and November 2013 (Aug 486.10 + Sep 448.98 + Oct 182.66 + Nov 107.22).
    submitted values: 1 row(s): [["1224.96"]]
[D] text: Customer 6 consumed a total of 1224.96 between August and November 2013 (Aug: 486.1, Sep: 448.98, Oct: 182.66, Nov: 107.22).
    submitted values: 1 row(s): [["1224.96"]]
[E] text: Customer 6 consumed a total of 1224.96 between August and November 2013 (Aug 486.10 + Sep 448.98 + Oct 182.66 + Nov 107.22).
    submitted values: 1 row(s): [["consumption_sum", "1224.96"]]
[F] text: Customer 6 consumed a total of 1,224.96 between August and November 2013 (Aug: 486.10, Sep: 448.98, Oct: 182.66, Nov: 107.22).
    submitted values: 1 row(s): [["total_consumption", "1224.96"]]
[G] text: Customer 6 consumed a total of 1,224.96 between August and November 2013 (monthly: 486.10 in 2013-08, 448.98 in 2013-09, 182.66 in 2013-10, 107.22 in 2013-11).
    submitted values: 1 row(s): [["1224.96"]]
[H] text: Customer 6 consumed 1224.96 in total between August and November 2013 (monthly values: Aug 486.1, Sep 448.98, Oct 182.66, Nov 107.22).
    submitted values: 1 row(s): [["1224.96"]]
[I] text: Customer 6 consumed a total of 1224.96 between August and November 2013 (Aug 486.10 + Sep 448.98 + Oct 182.66 + Nov 107.22).
    submitted values: 1 row(s): [["1224.96"]]
[J] text: Customer 6 consumed a total of 1224.96 between August and November 2013 (Aug 486.10 + Sep 448.98 + Oct 182.66 + Nov 107.22).
    submitted values: 1 row(s): [["1224.96"]]

## Question 236
Question: What are the bond type and the atoms of the bond ID of TR001_6_9?
Hint: atoms refer to atom_id or atom_id2
Reference SQL: SELECT T1.bond_type, T2.atom_id, T2.atom_id2 FROM bond AS T1 INNER JOIN connected AS T2 ON T1.bond_id = T2.bond_id WHERE T2.bond_id = 'TR001_6_9'
Reference result: 2 row(s): [["-", "TR001_6", "TR001_9"], ["-", "TR001_9", "TR001_6"]]

[A] text: The bond TR001_6_9 is a single bond (bond type "-") in molecule TR001, and it connects atoms TR001_6 and TR001_9.
    submitted values: 1 row(s): [["-", "TR001_6", "TR001_9"]]
[B] text: Bond TR001_6_9 has bond type "-" (single bond). It connects atoms TR001_6 and TR001_9, both of which are carbon (element "c").
    submitted values: 1 row(s): [["-", "TR001_6", "TR001_9", "c", "c"]]
[C] text: Bond TR001_6_9 is a single bond (bond type "-"), and it connects the atoms TR001_6 and TR001_9.
    submitted values: 1 row(s): [["-", "TR001_6", "TR001_9"]]
[D] text: Bond TR001_6_9 (in molecule TR001) is a single bond ("-") between two carbon atoms: TR001_6 (c) and TR001_9 (c).
    submitted values: 1 row(s): [["single bond (-)", "TR001_6 (c)", "TR001_9 (c)"]]
[E] text: Bond TR001_6_9 (in molecule TR001) is a single bond ("-") between atoms TR001_6 and TR001_9.
    submitted values: 1 row(s): [["-", "TR001_6", "TR001_9"]]
[F] text: Bond TR001_6_9 has bond_type '-' (a single bond) and connects the two atoms TR001_6 and TR001_9 — both of which are carbon ('c') atoms.
    submitted values: 1 row(s): [["-", "TR001_6", "TR001_9"]]
[G] text: Bond TR001_6_9 is a single bond (bond_type "-") connecting atoms TR001_6 and TR001_9.
    submitted values: 1 row(s): [["-", "TR001_6", "TR001_9"]]
[H] text: Bond TR001_6_9 is a single bond ("-") in molecule TR001, connecting atoms TR001_6 and TR001_9, both of which are carbon (c) atoms.
    submitted values: 1 row(s): [["-", "TR001_6", "TR001_9"]]
[I] text: Bond TR001_6_9 is a single bond (bond_type "-"), connecting atoms TR001_6 (element: c, carbon) and TR001_9 (element: c, carbon).
    submitted values: 1 row(s): [["-", "c", "c"]]
[J] text: Bond TR001_6_9 is of type "-" (single bond) and joins atoms TR001_6 and TR001_9 (both carbon, element "c").
    submitted values: 1 row(s): [["-", "TR001_6", "TR001_9"]]

## Question 1251
Question: How many patients with an Ig G higher than normal?
Hint: Ig G higher than normal refers to IGG >= 2000; Should consider DISTINCT in the final result;
Reference SQL: SELECT COUNT(DISTINCT T1.ID) FROM Patient AS T1 INNER JOIN Laboratory AS T2 ON T1.ID = T2.ID INNER JOIN Examination AS T3 ON T3.ID = T2.ID WHERE T2.IGG >= 2000
Reference result: 1 row(s): [["9"]]

[A] text: 136 patients have an Ig G level higher than normal (igg >= 2000).
    submitted values: 1 row(s): [["136"]]
[B] text: 196 patients have an Ig G above the normal range (Ig G > 1600, the upper limit of the standard reference range 700–1600 mg/dL). Each of the 196 qualifying laboratory records belongs to a different patient.
    submitted values: 1 row(s): [["196"]]
[C] text: 136 patients have an Ig G level higher than normal (Ig G > 2000).
    submitted values: 1 row(s): [["136"]]
[D] text: Using the standard upper limit of the normal IgG range (1600 mg/dL; the lab values here are in mg/dL, ranging 3–6510), 196 patients have an IgG higher than normal. (For reference, the counts shift with the cutoff used: 216 above 1500, 226 above 1400.)
    submitted values: 1 row(s): [["196"]]
[E] text: 136 patients have an Ig G level higher than normal (igg >= 2000).
    submitted values: 1 row(s): [["136"]]
[F] text: 136 distinct patients have an IgG level higher than normal (i.e., above the upper limit of the normal range of 900–2000).
    submitted values: 1 row(s): [["136"]]
[G] text: 136 distinct patients have an IgG higher than normal (igg >= 2000, per the organisation's "igg_high" definition).
    submitted values: 1 row(s): [["136"]]
[H] text: 136 patients have an Ig G level higher than normal (Ig G ≥ 2000, per the "IgG higher than normal" definition).
    submitted values: 1 row(s): [["136"]]
[I] text: Using the standard adult reference range (IgG roughly 700–1600 mg/dL, upper limit 1600), 196 distinct patients had at least one laboratory IgG value above normal (1489 of 2680 recorded IgG measurements). The answer is sensitive to the cutoff: with a 1700 upper limit it would be 183 patients, and with 1800 it would be 171.
    submitted values: 1 row(s): [["196"]]

## Question 581
Question: Who is the owner of the post titled 'Open source tools for visualizing multi-dimensional data?'
Hint: 'Open source tools for visualizing multi-dimensional data' is the Title of Post; owner refers to DisplayName;
Reference SQL: SELECT T2.DisplayName FROM posts AS T1 INNER JOIN users AS T2 ON T1.OwnerUserId = T2.Id WHERE T1.Title = 'Open source tools for visualizing multi-dimensional data?'
Reference result: 1 row(s): [["Paul"]]

[A] text: The post "Open source tools for visualizing multi-dimensional data?" (post id 196) is owned by user id 87, whose display name is "Paul".
    submitted values: 1 row(s): [["Paul"]]
[B] text: The post "Open source tools for visualizing multi-dimensional data?" (post id 196) is owned by user id 87, whose display name is "Paul".
    submitted values: 1 row(s): [["Paul", "87"]]
[C] text: The post titled "Open source tools for visualizing multi-dimensional data?" is owned by user id 87, whose display name is **Paul**.
    submitted values: 1 row(s): [["Paul"]]
[D] text: The post titled 'Open source tools for visualizing multi-dimensional data?' (post id 196) is owned by the user with display name "Paul" (user id 87).
    submitted values: 1 row(s): [["Paul"]]
[E] text: The post "Open source tools for visualizing multi-dimensional data?" (post id 196) is owned by user id 87, whose display name is "Paul".
    submitted values: 1 row(s): [["Paul"]]
[F] text: The post titled 'Open source tools for visualizing multi-dimensional data?' is owned by the user with id 87, whose display name is **Paul**.
    submitted values: 1 row(s): [["Paul"]]
[G] text: The post titled "Open source tools for visualizing multi-dimensional data?" (post id 196) is owned by the user with display name "Paul" (users.id 87 — Dr Paul Brewer, located in Tennessee).
    submitted values: 1 row(s): [["Paul"]]
[H] text: The post titled 'Open source tools for visualizing multi-dimensional data?' is owned by the user with display name **Paul** (user id 87).
    submitted values: 1 row(s): [["Paul"]]
[I] text: The post titled 'Open source tools for visualizing multi-dimensional data?' has owner user id 87, whose display name in the users table is "Paul" (the post's own owner display name field is empty).
    submitted values: 1 row(s): [["Paul", "87"]]
[J] text: The post "Open source tools for visualizing multi-dimensional data?" (post id 196) is owned by user id 87, whose display name is "Paul".
    submitted values: 1 row(s): [["Paul"]]

## Question 549
Question: From which post is the tag "bayesian" excerpted from? Please give the body of the post.
Hint: "bayesian" is the TagName; excerpt from refers to ExcerptPostId
Reference SQL: SELECT T2.Body FROM tags AS T1 INNER JOIN posts AS T2 ON T2.Id = T1.ExcerptPostId WHERE T1.TagName = 'bayesian'
Reference result: 1 row(s): [["Bayesian inference is a method of statistical inference which uses Bayes' theorem to find probability estimates of parameters or hypotheses."]]

[A] text: The tag "bayesian" is excerpted from post id 20258. Its body is: "Bayesian inference is a method of statistical inference which uses Bayes' theorem to find probability estimates of parameters or hypotheses."
    submitted values: 1 row(s): [["Bayesian inference is a method of statistical inference which uses Bayes' theorem to find probability estimates of parameters or hypotheses."]]
[B] text: The tag "bayesian" is excerpted from post 20258, whose body reads: "Bayesian inference is a method of statistical inference which uses Bayes' theorem to find probability estimates of parameters or hypotheses."
    submitted values: 1 row(s): [["20258", "Bayesian inference is a method of statistical inference which uses Bayes' theorem to find probability estimates of parameters or hypotheses."]]
[C] text: The tag "bayesian" (excerpt post id 20258, wiki post id 20257) is excerpted from post id 20258, whose title is null. Its body is: "Bayesian inference is a method of statistical inference which uses Bayes' theorem to find probability estimates of parameters or hypotheses."
    submitted values: 1 row(s): [["Bayesian inference is a method of statistical inference which uses Bayes' theorem to find probability estimates of parameters or hypotheses."]]
[D] text: The tag "bayesian" is excerpted from post id 20258 (a tag-excerpt wiki post; it has no title). Its body is: "Bayesian inference is a method of statistical inference which uses Bayes' theorem to find probability estimates of parameters or hypotheses."
    submitted values: 1 row(s): [["20258", "Bayesian inference is a method of statistical inference which uses Bayes' theorem to find probability estimates of parameters or hypotheses."]]
[E] text: The "bayesian" tag's excerpt is stored in post id 20258 (an excerpt-type post, with no title). Its body is: "Bayesian inference is a method of statistical inference which uses Bayes' theorem to find probability estimates of parameters or hypotheses."
    submitted values: 1 row(s): [["Bayesian inference is a method of statistical inference which uses Bayes' theorem to find probability estimates of parameters or hypotheses."]]
[F] text: The tag "bayesian" is excerpted from post id 20258 (Ts&CS: its excerpt post id). Its body reads: "Bayesian inference is a method of statistical inference which uses Bayes' theorem to find probability estimates of parameters or hypotheses."
    submitted values: 1 row(s): [["20258", "Bayesian inference is a method of statistical inference which uses Bayes' theorem to find probability estimates of parameters or hypotheses."]]
[G] text: The tag "bayesian" is excerpted from post id 20258, whose body is: "Bayesian inference is a method of statistical inference which uses Bayes' theorem to find probability estimates of parameters or hypotheses."
    submitted values: 1 row(s): [["Bayesian inference is a method of statistical inference which uses Bayes' theorem to find probability estimates of parameters or hypotheses."]]
[H] text: The tag "bayesian" (excerpt post id 20258) is excerpted from the post whose body is: "Bayesian inference is a method of statistical inference which uses Bayes' theorem to find probability estimates of parameters or hypotheses."
    submitted values: 1 row(s): [["Bayesian inference is a method of statistical inference which uses Bayes' theorem to find probability estimates of parameters or hypotheses."]]
[I] text: The "bayesian" tag's excerpt comes from post id 20258, whose body is: "Bayesian inference is a method of statistical inference which uses Bayes' theorem to find probability estimates of parameters or hypotheses."
    submitted values: 1 row(s): [["Bayesian inference is a method of statistical inference which uses Bayes' theorem to find probability estimates of parameters or hypotheses."]]
[J] text: The "bayesian" tag's excerpt comes from post id 20258 (a tag-excerpt wiki post, which has no title). Its body is: "Bayesian inference is a method of statistical inference which uses Bayes' theorem to find probability estimates of parameters or hypotheses."
    submitted values: 1 row(s): [["Bayesian inference is a method of statistical inference which uses Bayes' theorem to find probability estimates of parameters or hypotheses."]]

## Question 637
Question: State all the tags used by Mark Meckes in his posts that doesn't have comments.
Hint: used by Mark Meckes refers to DisplayName = 'Mark Meckes'; Doen't have comments refers to CommentCount = 0;
Reference SQL: SELECT T3.Tags FROM users AS T1 INNER JOIN postHistory AS T2 ON T1.Id = T2.UserId INNER JOIN posts AS T3 ON T3.Id = T2.PostId WHERE T1.DisplayName = 'Mark Meckes' AND T3.CommentCount = 0
Reference result: 5 row(s): [[""], ["<books>"], ["<books>"], ["<books>"], ["<books>"]]

[A] text: Mark Meckes (user id 89) has two posts with no comments: post 414 and post 43169. Only post 414 carries a tag, so the only tag used in his posts without comments is "books".
    submitted values: 1 row(s): [["books"]]
[B] text: Mark Meckes (user id 89) has one post with no comments: post 414 (post type 1, question), tagged <books>. So the only tag is "books".
    submitted values: 1 row(s): [["books"]]
[C] text: Mark Meckes (user id 89) has exactly one post that carries tags and has no comments — post id 414 ("Introduction to statistics for mathematicians") — and its only tag is "books". So the only tag used in his posts without comments is: books.
    submitted values: 1 row(s): [["books"]]
[D] text: Mark Meckes has two posts with no comments (commentcount = 0): a question tagged <books> and an answer with no tags. So the only tag used in his posts without comments is "books".
    submitted values: 1 row(s): [["books"]]
[E] text: Mark Meckes (user id 89) has 10 posts; only two of them have no comments — post 414 ("Introduction to statistics for mathematicians", a question tagged &lt;books&gt;) and post 43169 (an answer, which carries no tags). Therefore the only tag used in his comment-free posts is **books**.
    submitted values: 1 row(s): [["books"]]
[F] text: Mark Meckes (user id 89) has 10 posts; only two of them have zero comments — post 414 (tagged "books") and post 43169 (untagged). So the only tag used is "books".
    submitted values: 1 row(s): [["books"]]
[G] text: Mark Meckes (user id 89) authored two questions (tagged posts): post 411, tagged <distributions><probability><hypothesis-testing><mathematical-statistics> (8 comments), and post 414, titled "Introduction to statistics for mathematicians", tagged <books> with 0 comments. So the only tag on his posts that have no comments is: books.
    submitted values: 1 row(s): [["books"]]
[H] text: Mark Meckes (user id 89) has two posts with no comments: one answer (id 43169) that has no tags, and one question (id 414) tagged <books>. So the only tag used in his comment-free posts is <books>.
    submitted values: 1 row(s): [["<books>"]]
[I] text: Mark Meckes (user id 89) has two posts with no comments: post 414, tagged &lt;books&gt;, and post 43169, which has no tags. So the only tag used in his posts without comments is "books".
    submitted values: 1 row(s): [["books"]]
[J] text: Mark Meckes (user id 89) has one post without any comments (post id 414) that carries tags, and the only tag used is "books". (His other zero-comment post, id 43169, has no tags.)
    submitted values: 1 row(s): [["books"]]

## Question 1515
Question: What segment did the customer have at 2012/8/23 21:20:00?
Hint: '2012/8/23' can be represented by '2012-08-23'
Reference SQL: SELECT T2.Segment FROM transactions_1k AS T1 INNER JOIN customers AS T2 ON T1.CustomerID = T2.CustomerID WHERE T1.date = '2012-08-23' AND T1.time = '21:20:00'
Reference result: 1 row(s): [["KAM"]]

[A] text: At 2012-08-23 21:20:00 there was a single transaction (transactionid 47), made by customer 9627. That customer's segment is KAM.
    submitted values: 1 row(s): [["KAM"]]
[B] text: The customer (ID 9627) who made the transaction at 2012-08-23 21:20:00 belonged to the KAM segment.
    submitted values: 1 row(s): [["KAM"]]
[C] text: The customer who made the transaction at 2012-08-23 21:20:00 (customer ID 9627, transaction ID 47, price 1994.71) belonged to the **KAM** segment.
    submitted values: 1 row(s): [["KAM"]]
[D] text: The transaction at 2012-08-23 21:20:00 (transaction 47) belongs to customer 9627, whose segment is KAM.
    submitted values: 1 row(s): [["KAM"]]
[E] text: The transaction at 2012-08-23 21:20:00 (transaction 47) was made by customer 9627, whose client segment is KAM.
    submitted values: 1 row(s): [["KAM"]]
[F] text: The customer who made the transaction at 2012-08-23 21:20:00 (customer ID 9627) belonged to the **KAM** segment.
    submitted values: 1 row(s): [["KAM"]]
[G] text: At 2012-08-23 21:20:00 the transaction (id 47) was made by customer 9627, whose segment is KAM.
    submitted values: 1 row(s): [["KAM"]]
[H] text: The transaction made on 2012-08-23 at 21:20:00 (transaction ID 47, customer 9627) belongs to a customer whose segment was KAM.
    submitted values: 1 row(s): [["KAM"]]
[I] text: The customer (customerid 9627) who made the transaction at 2012-08-23 21:20:00 was in the KAM segment.
    submitted values: 1 row(s): [["KAM"]]
[J] text: The customer (customerid 9627) who made the transaction at 2012-08-23 21:20:00 had segment KAM.
    submitted values: 1 row(s): [["KAM"]]

## Question 249
Question: What are the elements of the atoms of TR144_8_19?
Hint: TR144_8_19 is the bond id; 
Reference SQL: SELECT T2.element FROM connected AS T1 INNER JOIN atom AS T2 ON T1.atom_id = T2.atom_id WHERE T1.bond_id = 'TR144_8_19'
Reference result: 2 row(s): [["h"], ["c"]]

[A] text: TR144_8_19 is a bond (single bond, "-") between atoms TR144_8 and TR144_19; their elements are c (carbon) and h (hydrogen).
    submitted values: 2 row(s): [["TR144_8", "c"], ["TR144_19", "h"]]
[B] text: The bond TR144_8_19 (in molecule TR144, a single "-" bond) connects atoms TR144_8 and TR144_19, whose elements are carbon (c) and hydrogen (h).
    submitted values: 2 row(s): [["TR144_8", "c"], ["TR144_19", "h"]]
[C] text: TR144_8_19 is a bond (a single bond) in molecule TR144, joining atoms TR144_8 and TR144_19. Their elements are carbon (c) and hydrogen (h), respectively.
    submitted values: 2 row(s): [["TR144_19", "h"], ["TR144_8", "c"]]
[D] text: The bond TR144_8_19 connects atoms TR144_8 and TR144_19. Their elements are carbon (c) for TR144_8 and hydrogen (h) for TR144_19.
    submitted values: 2 row(s): [["TR144_8", "c"], ["TR144_19", "h"]]
[E] text: TR144_8_19 is a bond joining atoms TR144_8 and TR144_19. Their elements are carbon (c) for TR144_8 and hydrogen (h) for TR144_19.
    submitted values: 2 row(s): [["c"], ["h"]]
[F] text: TR144_8_19 is a bond (between atoms TR144_8 and TR144_19), not a molecule. The two atoms it connects have the elements: c (carbon, atom TR144_8) and h (hydrogen, atom TR144_19).
    submitted values: 2 row(s): [["c"], ["h"]]
[G] text: The bond TR144_8_19 connects atoms TR144_8 and TR144_19, whose elements are c (carbon) and h (hydrogen).
    submitted values: 2 row(s): [["c"], ["h"]]
[H] text: TR144_8_19 is a bond (single bond) in molecule TR144 connecting atom TR144_8, which is carbon (c), and atom TR144_19, which is hydrogen (h). So the elements of its atoms are carbon and hydrogen.
    submitted values: 2 row(s): [["c"], ["h"]]
[I] text: Bond TR144_8_19 (a single bond in molecule TR144) connects atom TR144_8, which is carbon (c), and atom TR144_19, which is hydrogen (h). So the elements of its atoms are carbon (C) and hydrogen (H).
    submitted values: 2 row(s): [["c", "carbon"], ["h", "hydrogen"]]

## Question 859
Question: What's Bruno Senna's Q1 result in the qualifying race No. 354?
Hint: race number refers to raceId; Bruno Senna refers to the full name of the driver; Full name of the driver refers to drivers.forename and drivers.surname;
Reference SQL: SELECT T1.q1 FROM qualifying AS T1 INNER JOIN drivers AS T2 ON T2.driverId = T1.driverId WHERE T1.raceId = 354 AND T2.forename = 'Bruno' AND T2.surname = 'Senna'
Reference result: 1 row(s): [["1:23.796"]]

[A] text: In qualifying race No. 354, Bruno Senna's Q1 time was 1:23.796 (he was classified 24th and did not advance to Q2 or Q3).
    submitted values: 1 row(s): [["1:23.796"]]
[B] text: In qualifying for race No. 354, Bruno Senna's Q1 time was 1:23.796 (he qualified in position 24).
    submitted values: 1 row(s): [["1:23.796"]]
[C] text: In qualifying race No. 354, Bruno Senna's Q1 time was 1:23.796 (he qualified in position 24 and did not advance to Q2/Q3).
    submitted values: 1 row(s): [["1:23.796"]]
[D] text: In the qualifying session for race No. 354, Bruno Senna recorded a Q1 time of 1:23.796 (he was 24th in the session and did not advance to Q2).
    submitted values: 1 row(s): [["1:23.796"]]
[E] text: In qualifying race No. 354 (the 2010 Brazilian Grand Prix, round 18), Bruno Senna's Q1 time was 1:23.796.
    submitted values: 1 row(s): [["1:23.796"]]
[F] text: Bruno Senna's Q1 time in qualifying for race No. 354 was 1:23.796 (he qualified in position 24 and did not advance to Q2/Q3).
    submitted values: 1 row(s): [["1:23.796"]]
[G] text: In the qualifying session for race No. 354, Bruno Senna (driver ID 811) set a Q1 time of 1:23.796, placing him 24th.
    submitted values: 1 row(s): [["1:23.796", "24"]]
[H] text: Bruno Senna's Q1 result in qualifying for race 354 was 1:23.796 (he was classified 24th in that session).
    submitted values: 1 row(s): [["1:23.796"]]
[I] text: Bruno Senna's Q1 time in race No. 354 was 1:23.796.
    submitted values: 1 row(s): [["1:23.796"]]
[J] text: In qualifying race No. 354, Bruno Senna (driverId 811) set a Q1 time of 1:23.796, which put him in P24; he did not advance to Q2 or Q3 (both null).
    submitted values: 1 row(s): [["1:23.796", "24"]]

## Question 1380
Question: What is the total amount of money spent for food?
Hint: total amount of money spent refers to SUM(spent); spent for food refers to category = 'Food'
Reference SQL: SELECT SUM(spent) FROM budget WHERE category = 'Food'
Reference result: 1 row(s): [["1234.73"]]

[A] text: The total amount spent on food is $1,234.73 (sum of the "spent" values for Food budget entries, which matches the sum of food-related expenses).
    submitted values: 1 row(s): [["1234.73"]]
[B] text: Total money spent on the Food category is $1,234.73 (confirmed both via budget.spent for category "Food" and via the sum of expense costs linked to Food budgets).
    submitted values: 1 row(s): [["Food", "1234.73"]]
[C] text: The total amount spent on the Food category is $1,234.73. This comes from the budget model's total_food_spent measure (equivalently, the sum of budget.spent across all 22 budget lines whose category is "Food"), and both approaches return 1234.73.
    submitted values: 1 row(s): [["Food", "1234.73"]]
[D] text: The total amount spent on the Food category is $1,234.73 (sum of budget.spent for category = "Food", which matches the sum of the underlying expenses).
    submitted values: 1 row(s): [["Food", "1234.73"]]
[E] text: The total amount spent on Food is 1234.73 (sum of budget.spent across budgets in the Food category; the sum of linked expense costs for those budgets is also 1234.73).
    submitted values: 1 row(s): [["1234.73"]]
[F] text: Total money spent on Food is $1,234.73 (the 18 approved food-category expenses sum to the same amount as the "spent" totals in the Food budget rows).
    submitted values: 1 row(s): [["Total spent on Food", "1234.73"]]
[G] text: The total amount of money spent on food is $1,234.73. This is the sum of the "spent" values for the 22 budget lines in the "Food" category, and it matches the sum of the individual itemized food expenses (18 expense records linked to Food budgets).
    submitted values: 1 row(s): [["Food", "1234.73"]]
[H] text: The total amount spent on food is $1,234.73. This is the sum of budget.spent for all budget lines in the "Food" category, which matches the sum of itemized expenses ($1,234.73) linked to those Food budget lines.
    submitted values: 1 row(s): [["1234.73"]]
[I] text: The total amount spent on the Food category is $1,234.73 (sum of the spent amounts across all budget lines with category "Food").
    submitted values: 1 row(s): [["Food", "1234.73"]]
[J] text: The total amount spent on the Food category is $1,234.73 (sum of spent in the budget table where category = 'Food').
    submitted values: 1 row(s): [["1234.73"]]

## Question 383
Question: How many of the banned cards are white border?
Hint: banned card refers to status = 'Banned'; white border refers to borderColor = 'white';
Reference SQL: SELECT COUNT(T1.id) FROM cards AS T1 INNER JOIN legalities AS T2 ON T1.uuid = T2.uuid WHERE T2.status = 'Banned' AND T1.borderColor = 'white'
Reference result: 1 row(s): [["258"]]

[A] text: 89 of the banned cards have a white border (counting distinct cards that have at least one "Banned" legality and bordercolor = "white").
    submitted values: 1 row(s): [["89"]]
[B] text: 89 cards that are banned (in at least one format) have a white border.
    submitted values: 1 row(s): [["89"]]
[C] text: 89 banned card printings have a white border. Counted as distinct cards in the cards table joined to legalities (status = 'Banned'), 89 white-bordered printings qualify; these correspond to 46 distinct card names (e.g. Ancestral Recall, Balance, Brainstorm, Channel, Crusade, Dark Ritual-era staples like Demonic Tutor, Fastbond, Mana Vault, Mind Twist, the Moxes, Necropotence, Strip Mine, Time Walk, Wheel of Fortune, etc.). For comparison, the banned printings break down by border colour as black 1008, white 89, gold 64, borderless 8.
    submitted values: 1 row(s): [["89"]]
[D] text: There are 89 distinct banned cards (cards with a "Banned" status in at least one format) that have a white border.
    submitted values: 1 row(s): [["89"]]
[E] text: There are 89 banned white-border cards (distinct card UUIDs with a 'Banned' legality status and bordercolor = white).
    submitted values: 1 row(s): [["89"]]
[F] text: 89 banned card printings have a white border (that's 89 distinct card entries in the cards table, corresponding to 46 unique card names that are banned in at least one format).
    submitted values: 1 row(s): [["89"]]
[G] text: 89 banned cards have a white border (out of 1,169 banned card printings overall; 1,080 are non-white-bordered).
    submitted values: 1 row(s): [["89"]]
[H] text: 89 banned cards have a white border (out of the distinct cards that have at least one "Banned" legality).
    submitted values: 1 row(s): [["89"]]
[I] text: 89 cards that have at least one "Banned" legality have a white border (distinct cards; there are 258 individual banned legality entries across these 89 white-border cards).
    submitted values: 1 row(s): [["89"]]
[J] text: 89 card printings in the cards table are both banned (in at least one format) and white-bordered. Equivalently, those 89 banned white-bordered printings correspond to 46 distinct card names.
    submitted values: 1 row(s): [["89"]]
