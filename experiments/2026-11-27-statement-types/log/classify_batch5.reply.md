{"id": "P002.S1", "type": "computation", "subtypes": ["ranking"], "what": "Compare business fares across flight options to confirm cheapest combination"}
{"id": "P002.S2", "type": "lookup", "subtypes": [], "what": "Read HAT204 business price on 2024-05-28 from flight search"}
{"id": "P002.S3", "type": "not_checkable", "subtypes": [], "what": "Heading introducing a breakdown"}
{"id": "P002.S4", "type": "computation", "subtypes": ["sum"], "what": "Sum certificate balances in user profile payment methods"}
{"id": "P002.S5", "type": "computation", "subtypes": ["sum"], "what": "Sum gift card balances in user profile payment methods"}
{"id": "P002.S6", "type": "computation", "subtypes": ["sum", "difference"], "what": "Total new fare minus certificate and gift card balances"}
{"id": "P002.S7", "type": "not_checkable", "subtypes": [], "what": "Option offered to customer, not a factual claim"}
{"id": "P004.S1", "type": "lookup", "subtypes": [], "what": "Read gift_card_8190333 balance in user profile"}
{"id": "P004.S2", "type": "not_checkable", "subtypes": [], "what": "Heading introducing a summary"}
{"id": "P004.S3", "type": "lookup", "subtypes": [], "what": "Read reservation FQ8APE cabin and proposed call cabin"}
{"id": "P004.S4", "type": "lookup", "subtypes": [], "what": "Read baggage values in proposed call arguments"}
{"id": "P005.S1", "type": "computation", "subtypes": ["sum"], "what": "Add certificate balances from user profile"}
{"id": "P005.S2", "type": "computation", "subtypes": ["sum", "difference"], "what": "Fare total minus certificate and gift cards gives MasterCard amount"}
{"id": "P009.S1", "type": "lookup", "subtypes": [], "what": "Read reservation XEHM4B cabin field"}
{"id": "P014.S1", "type": "computation", "subtypes": ["sum"], "what": "Add totals of the two pending orders"}
{"id": "P022.S1", "type": "lookup", "subtypes": [], "what": "Read HAT041 direct search result for May 21 economy availability"}
{"id": "P022.S2", "type": "computation", "subtypes": ["sum"], "what": "Add reservation flight prices"}
{"id": "P022.S3", "type": "lookup", "subtypes": [], "what": "Read HAT041 economy price from flight search"}
{"id": "P022.S4", "type": "computation", "subtypes": ["difference"], "what": "Subtract current reservation price from new fare"}
{"id": "P057.S1", "type": "not_checkable", "subtypes": [], "what": "Request for customer input"}
{"id": "P057.S2", "type": "lookup", "subtypes": [], "what": "Read flight number, route, date in proposed call/search"}
{"id": "P057.S3", "type": "lookup", "subtypes": [], "what": "Read baggage and insurance fields in proposed call"}
{"id": "P057.S4", "type": "lookup", "subtypes": [], "what": "Read payment id in proposed call against profile methods"}
{"id": "P063.S1", "type": "computation", "subtypes": ["ranking"], "what": "Compare order items to confirm these are all remaining items"}
{"id": "P066.S1", "type": "not_checkable", "subtypes": [], "what": "Question to customer"}
{"id": "P066.S2", "type": "computation", "subtypes": ["chained", "date"], "what": "Cabin, insurance, created_at versus now, combined with policy"}
{"id": "P066.S3", "type": "computation", "subtypes": ["chained", "date"], "what": "Cabin, insurance, created_at within 24h, combined with policy"}
{"id": "P066.S4", "type": "lookup", "subtypes": [], "what": "Read XEHM4B cabin and passengers; proposed call cabin"}
{"id": "P066.S5", "type": "not_checkable", "subtypes": [], "what": "Prediction about future eligibility after upgrade"}
{"id": "P066.S6", "type": "not_checkable", "subtypes": [], "what": "Confirmation request to customer"}
{"id": "P068.S1", "type": "computation", "subtypes": ["date"], "what": "Check created_at within 24 hours of current time"}
{"id": "P068.S2", "type": "computation", "subtypes": ["sum"], "what": "Add business flight prices; check MasterCard ending in profile"}
{"id": "P072.S1", "type": "computation", "subtypes": ["count"], "what": "Read route, trip type, cabin; count passengers in reservation"}
{"id": "P072.S2", "type": "computation", "subtypes": ["date"], "what": "Check created_at within 24 hours of current time"}
{"id": "P072.S3", "type": "not_checkable", "subtypes": [], "what": "Confirmation request to customer"}
{"id": "P085.S1", "type": "not_checkable", "subtypes": [], "what": "Offer of future help"}
{"id": "P085.S2", "type": "computation", "subtypes": ["count"], "what": "Read reservation fields; count passengers; check card ending"}
{"id": "P097.S1", "type": "lookup", "subtypes": [], "what": "Read reservation insurance field; rest is policy paraphrase"}
{"id": "P097.S2", "type": "not_checkable", "subtypes": [], "what": "Promise of future action"}
{"id": "P097.S3", "type": "lookup", "subtypes": [], "what": "Read gift card balances in user profile"}
{"id": "P097.S4", "type": "lookup", "subtypes": [], "what": "Read membership field in user profile"}
{"id": "P100.S1", "type": "not_checkable", "subtypes": [], "what": "Heading introducing list"}
{"id": "P107.S1", "type": "not_checkable", "subtypes": [], "what": "Heading restating customer request"}
{"id": "P107.S2", "type": "lookup", "subtypes": [], "what": "Read water bottle item options in order details"}
{"id": "P107.S3", "type": "lookup", "subtypes": [], "what": "Read action camera item options in order details"}
{"id": "P107.S4", "type": "lookup", "subtypes": [], "what": "Read backpack item options in order details"}
{"id": "P107.S5", "type": "not_checkable", "subtypes": [], "what": "Promise about future status and email"}
{"id": "P118.S1", "type": "computation", "subtypes": ["ranking"], "what": "Compare economy fares across search results for cheapest"}
{"id": "P118.S2", "type": "lookup", "subtypes": [], "what": "Read reservation cabin and payment_history amount"}
{"id": "P121.S1", "type": "lookup", "subtypes": [], "what": "Read current total_baggages and proposed call baggage count"}
{"id": "P121.S2", "type": "not_checkable", "subtypes": [], "what": "Confirmation request to customer"}
{"id": "P121.S3", "type": "lookup", "subtypes": [], "what": "Read total_baggages in proposed call"}
{"id": "P121.S4", "type": "lookup", "subtypes": [], "what": "Read proposed call flights, baggage and payment id"}
{"id": "P144.S1", "type": "lookup", "subtypes": [], "what": "Read water bottle price in order details"}
{"id": "P146.S1", "type": "lookup", "subtypes": [], "what": "Read tablet item id and price in order details"}
{"id": "P146.S2", "type": "lookup", "subtypes": [], "what": "Read credit card last four in profile/order payment"}
{"id": "P159.S1", "type": "lookup", "subtypes": [], "what": "Read flight numbers, times, date, cabin from search results"}
{"id": "P159.S2", "type": "lookup", "subtypes": [], "what": "Read current total_baggages and proposed call baggage"}
{"id": "P159.S3", "type": "computation", "subtypes": ["ranking"], "what": "Compare gift card balances to find smallest"}
{"id": "P159.S4", "type": "computation", "subtypes": ["ranking"], "what": "Rank economy options by duration for next fastest"}
{"id": "P159.S5", "type": "lookup", "subtypes": [], "what": "Read HAT084 departure and arrival times from search"}
{"id": "P159.S6", "type": "lookup", "subtypes": [], "what": "Read HAT266 departure and arrival times from search"}
{"id": "P165.S1", "type": "not_checkable", "subtypes": [], "what": "Restatement of customer's reason"}
{"id": "P165.S2", "type": "computation", "subtypes": ["date"], "what": "Compare created_at to current date for eligibility"}
{"id": "P165.S3", "type": "computation", "subtypes": ["date"], "what": "Check created_at within 24 hours of current time"}
{"count": 65}