You split customer-service agent sentences into single claims. Work only from the text below.

Each line is: an ID, a tab, then the sentence as it was quoted. The quote starts with the turn
number in brackets, e.g. (T6). If the sentence is a list item, the bracket also shows the line
that introduced the list ("a list item under: ...").

For each sentence, write the single factual claims it makes, one claim per item:
- A single claim states one checkable fact, e.g. one date, one amount, one count, one
  comparison, or one eligibility verdict.
- Keep the agent's own words as far as possible. Do not add facts, fix errors, or judge truth.
- Make each claim readable on its own: carry over the subject or time ("the booking was made
  within the last 24 hours") from the sentence or its lead-in, but nothing else.
- A reason and its conclusion are separate claims ("since X, you are eligible" -> "X" and
  "you are eligible").
- If the sentence is already a single claim, return it unchanged as one claim.
- If it is only a heading or makes no factual claim, return it unchanged as one claim.

Return only JSON: an object mapping each ID to a list of claim strings. No commentary.

P012.S2	(T10, a list item under: "Updates:") "- Reservation IFOYYZ is eligible for cancellation due to your change of plan."
P015.S5	(T11) "All three reservations are eligible for cancellation."
P066.S2	(T6, a list item under: "According to policy:") "- XEHM4B (basic economy, no insurance, booked over 24 hours ago) cannot be canceled for a refund due to a change of plan."
P013.S1	(T15) "For the return flight on May 28, 2024, from SFO to JFK with one stop, the cheapest business class option is:"
P045.S4	(T18) "To proceed, I will use $39 from your smaller gift card and $78 from your larger gift card, totaling $117."
P116.S4	(T17, a list item under: "Departure on May 20:") "- From JFK to SEA, flight HAT069, basic economy at $51 (cheapest option)"
P021.S3	(T8, a list item under: "To proceed, here’s what will happen:") "XEHM4B will then be eligible for cancellation and refund."
P143.S3	(T11) "All three reservations are eligible for cancellation."
P068.S1	(T20) "This means you are eligible to cancel the reservation with a refund."
P027.S3	(T29) "The upgrade to economy class alone costs $340 (sum of $155 and $185 for the two flights), which already exceeds the $280 balance on your gift card."
P135.S5	(T31) "For your reservation, after using the $500 certificate and all gift cards totaling $327, the remaining amount to be charged to your MasterCard will be $293."
P135.S4	(T25) "The payment was made using your certificates first, then gift cards, and the remaining $2,033 was charged to your MasterCard."
P030.S1	(T6) "You booked a one-way basic economy flight from MCO to SFO for two passengers about 10 hours ago, and your reservation ID is 3RK2T9."
P135.S2	(T22, a list item under: "To proceed, here is a summary of the actions:") "- Book a new round trip reservation for 3 passengers in business class."
P101.S3	(T20) "The cost for the additional bags is $0 as per your gold membership allowance."
P033.S1	(T22) "Since this is the only direct flight available, it is also the second cheapest by default."
P108.S2	(T17) "The next fastest available economy class option is:"
P133.S1	(T11) "Here are the available nonstop flight options that match your requested times:"
P052.S2	(T9) "Since you want to return the pricier one, which is the 10-inch, 128GB, gold tablet, I will proceed with the return process for that item."
P160.S1	(T12, a list item under: "Thank you for your response and I understand your frustration. Here’s what will happen:") "- All items from both orders (#W5490111 and #W7387996) will be returned."
P063.S1	(T14, a list item under: "You want to return or cancel everything else:") "- Water Bottle (item id 4579334072), Action Camera (item id 6117189161), Backpack (item id 4947717507) from order #W5490111"
P058.S2	(T7, a list item under: "You have the following upcoming reservations with only one passenger:") "2. Reservation ID: 4XGCCM, Flight from IAH to DTW and back, cabin: business, with insurance."
P031.S1	(T7, a list item under: "You have the following upcoming reservations with only one passenger:") "2. Reservation ID: 4XGCCM, Flight from IAH to DTW and back, cabin: business, with insurance."
P018.S3	(T15) "The total refund amount for downgrading all three passengers from business to basic economy on your flights (HAT003 on May 19 and HAT290 on May 20) would be $1444."
P060.S1	(T10) "For the cancellations of reservations IFOYYZ and NQNU5R, since both reservations have not been flown yet and the booking was made within the last 24 hours for IFOYYZ, and NQNU5R is a business class flight, both are eligible for cancellation."
P070.S2	(T6, a list item under: "According to policy:") "- XEHM4B (basic economy, no insurance, booked over 24 hours ago) cannot be canceled for a refund due to a change of plan."
P076.S2	(T26) "Your upgrades to business class for all eligible flights are being processed using your credit card on file."
P066.S3	(T6, a list item under: "According to policy:") "- 59XX6W (economy, with insurance, booked within 24 hours) can be canceled for a refund."
P047.S1	(T6, a list item under: "Please confirm if you want me to proceed with:") "- Adding 2 checked bags (non-free) to the reservation."
P153.S1	(T26) "There is an issue with the requested changes: the flight HAT229 does not have enough seats available, and the gift card with the smallest balance ($6.00) is not sufficient to cover the additional charges for the extra checked bag."
P072.S2	(T6) "Since the booking was made within the last 24 hours, you are eligible for cancellation with a full refund."
P167.S2	(T17, a list item under: "Here are the other one-stop flight options from Denver to Houston on May 27 with their total travel times:") "Total travel time: 15 hours (including layover)"
P006.S3	(T8, a list item under: "Here is the summary of your requests:") "3. Upgrade reservation M20IZO (one way, economy class, 2 passengers) to business class."
P078.S2	(T12) "Since you are a silver member, you are eligible for cancellation with a full refund under the policy."
P024.S1	(T25) "The total price for the flights and 3 checked bags is $305, not $255."
P139.S1	(T14) "To proceed with compensation for the delayed flight in the reservation with 1 passenger, since you are a gold member and have travel insurance, I can offer a certificate of $50 for the delay."
P106.S4	(T10) "For the cancellations of reservations IFOYYZ and NQNU5R, since both reservations have not been flown yet and the booking was made within the last 24 hours for IFOYYZ, and NQNU5R is a business class flight, both are eligible for cancellation."
P096.S1	(T26) "Your upgrades to business class for all eligible flights are being processed using your credit card on file."
P101.S2	(T20) "The cost for the additional bags is $0 as per your gold membership allowance."
P120.S1	(T10) "Your reservation H9ZU1C was created on 2024-05-01, which is within the last 24 hours, so it is eligible for cancellation."
P128.S2	(T15, a list item under: "Here’s a summary of your request before I proceed:") "2. Book a new business class round-trip from JFK to SFO (same dates: outbound 2024-05-26, return 2024-05-28), using the cheapest available flights (direct or one-stop)."
P084.S3	(T20) "If you cancel the current reservation and book the new business class reservation for $3,360, you will pay $3,360 minus your certificates and gift cards ($1,327), which leaves $2,033 to be charged to your MasterCard."
P152.S2	(T9) "Since you want to return the pricier one, which is the 10-inch, 128GB, gold tablet, I will proceed with the return process for that item."
P046.S1	(T8, a list item under: "Before proceeding, I need to confirm a few details:") "- For cancellation: Both pending orders will be cancelled, and your total refund will be $3,131.10 + $4,777.75 = $7,908.85."
P137.S1	(T8, a list item under: "Before proceeding, I need to confirm a few details:") "- For cancellation: Both pending orders will be cancelled, and your total refund will be $3,131.10 + $4,777.75 = $7,908.85."
P159.S4	(T17) "The next fastest available economy class option is:"
P167.S4	(T30) "You also want to add one more checked bag to your reservation (total 2 checked bags) and use the gift card with the smallest balance ($6.00) for any additional charges."
P126.S6	(T23) "I will use the gift card with the smallest balance, which is $6.00, for any additional charges."
P165.S2	(T13, a list item under: "To confirm, you would like to cancel this reservation due to a change of plans. Please note:") "- Since your booking was made on May 14th and today is May 15th, you are eligible for a cancellation and refund."
P013.S8	(T31) "For Evelyn's reservation, after using the $250 certificate, the remaining amount to be charged to your MasterCard will also be $870."
P022.S2	(T12) "Your current reservation price is $174 (sum of $94 and $80)."
P165.S3	(T15) "Yes, you are eligible for a refund because your reservation was made within the last 24 hours."
P084.S5	(T45, a list item under: "Total charges:") "- Visa ending in 2395: $2,240 ($1,120 x 2)"
P101.S1	(T18) "The cost for 2 additional checked bags for the outgoing flight in economy for a gold member is 0 (3 free checked bags per economy passenger)."
