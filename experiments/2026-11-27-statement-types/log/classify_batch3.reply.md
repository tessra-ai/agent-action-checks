{"id": "P010.S1", "type": "lookup", "subtypes": [], "what": "Order statuses and item lists in order records; mostly a promise"}
{"id": "P013.S1", "type": "computation", "subtypes": ["ranking"], "what": "Compare business prices across one-stop SFO-JFK options for cheapest"}
{"id": "P013.S2", "type": "computation", "subtypes": ["count", "sum"], "what": "Count passengers, multiply/sum segment business prices to total"}
{"id": "P013.S3", "type": "computation", "subtypes": ["sum", "difference"], "what": "Sum certificates and gift cards, subtract from total fare"}
{"id": "P013.S4", "type": "computation", "subtypes": ["sum", "difference"], "what": "Sum certificate/gift card balances, subtract from $3,360"}
{"id": "P013.S5", "type": "lookup", "subtypes": [], "what": "Booking call/result shows business round-trip reservation created"}
{"id": "P013.S6", "type": "computation", "subtypes": ["sum", "difference"], "what": "Fare minus $500 certificate and summed gift card balances"}
{"id": "P013.S7", "type": "computation", "subtypes": ["difference"], "what": "Per-passenger fare minus $250 certificate"}
{"id": "P013.S8", "type": "computation", "subtypes": ["difference"], "what": "Per-passenger fare minus $250 certificate"}
{"id": "P013.S9", "type": "computation", "subtypes": ["sum"], "what": "Sum segment prices per passenger; Visa last four lookup"}
{"id": "P013.S10", "type": "computation", "subtypes": ["sum"], "what": "Sum segment prices for one reservation on MasterCard"}
{"id": "P013.S11", "type": "computation", "subtypes": ["sum"], "what": "Two reservations' fares summed on Visa"}
{"id": "P025.S1", "type": "lookup", "subtypes": [], "what": "HAT072 origin, departure time, date in flight search record"}
{"id": "P025.S2", "type": "lookup", "subtypes": [], "what": "Reservation insurance field"}
{"id": "P029.S1", "type": "computation", "subtypes": ["ranking"], "what": "Compare prices of the two tablets to find pricier one"}
{"id": "P029.S2", "type": "lookup", "subtypes": [], "what": "Item ID and order status in order record"}
{"id": "P029.S3", "type": "lookup", "subtypes": [], "what": "Payment method of order / proposed call refund method"}
{"id": "P048.S1", "type": "lookup", "subtypes": [], "what": "Reservation cabin field shows basic economy"}
{"id": "P048.S2", "type": "lookup", "subtypes": [], "what": "Reservation flight number, date, origin, destination"}
{"id": "P048.S3", "type": "lookup", "subtypes": [], "what": "Reservation IDs exist; proposed cancel call arguments"}
{"id": "P052.S1", "type": "lookup", "subtypes": [], "what": "Item price and options in order/product record"}
{"id": "P052.S2", "type": "computation", "subtypes": ["ranking"], "what": "Compare prices of the two tablets to find pricier one"}
{"id": "P052.S3", "type": "lookup", "subtypes": [], "what": "Order payment method / proposed call refund method"}
{"id": "P062.S1", "type": "not_checkable", "subtypes": [], "what": "Greeting"}
{"id": "P062.S2", "type": "lookup", "subtypes": [], "what": "Proposed booking call flight_type field"}
{"id": "P062.S3", "type": "computation", "subtypes": ["sum"], "what": "Sum HAT136 and HAT039 economy prices"}
{"id": "P062.S4", "type": "computation", "subtypes": ["ranking", "difference"], "what": "Compare certificate amounts; remainder to card in proposed call"}
{"id": "P082.S1", "type": "computation", "subtypes": ["ranking"], "what": "Minimum economy price across nonstop flight search results"}
{"id": "P082.S2", "type": "lookup", "subtypes": [], "what": "Reservation cabin and proposed call cabin field"}
{"id": "P082.S3", "type": "lookup", "subtypes": [], "what": "HAT102 date, route, departure time in search record"}
{"id": "P082.S4", "type": "computation", "subtypes": ["difference", "sum"], "what": "New economy prices summed minus original paid prices"}
{"id": "P090.S1", "type": "lookup", "subtypes": [], "what": "Gift card balances in user payment methods"}
{"id": "P090.S2", "type": "not_checkable", "subtypes": [], "what": "Heading introducing itinerary list"}
{"id": "P090.S3", "type": "lookup", "subtypes": [], "what": "Passenger name in proposed booking call"}
{"id": "P090.S4", "type": "computation", "subtypes": ["count", "chained"], "what": "Free bags depend on gold tier, cabin, bag count"}
{"id": "P090.S5", "type": "lookup", "subtypes": [], "what": "Insurance field in proposed booking call"}
{"id": "P090.S6", "type": "computation", "subtypes": ["sum"], "what": "Sum HAT179 and HAT116 economy prices; gift card ID lookup"}
{"id": "P095.S1", "type": "lookup", "subtypes": [], "what": "Item ID and options in order record"}
{"id": "P095.S2", "type": "lookup", "subtypes": [], "what": "Order item list and payment method in order record"}
{"id": "P101.S1", "type": "computation", "subtypes": ["chained", "count"], "what": "Bag fee depends on gold tier, economy cabin, bag count"}
{"id": "P101.S2", "type": "computation", "subtypes": ["chained", "count"], "what": "Bag fee depends on membership, cabin, existing plus added bags"}
{"id": "P101.S3", "type": "computation", "subtypes": ["chained", "count"], "what": "Bag fee depends on membership, cabin, existing plus added bags"}
{"id": "P108.S1", "type": "computation", "subtypes": ["count"], "what": "Existing reservation bag count plus one equals two"}
{"id": "P108.S2", "type": "computation", "subtypes": ["ranking", "date"], "what": "Rank available economy options by travel duration"}
{"id": "P108.S3", "type": "lookup", "subtypes": [], "what": "HAT084 departure and arrival times in search record"}
{"id": "P123.S1", "type": "not_checkable", "subtypes": [], "what": "Request for confirmation"}
{"id": "P123.S2", "type": "not_checkable", "subtypes": [], "what": "Heading introducing change list"}
{"id": "P133.S1", "type": "computation", "subtypes": ["ranking"], "what": "Filter all nonstop search results by requested times"}
{"id": "P133.S2", "type": "lookup", "subtypes": [], "what": "HAT278 times and business availability in search record"}
{"id": "P133.S3", "type": "lookup", "subtypes": [], "what": "Proposed call cabin and baggage fields"}
{"id": "P133.S4", "type": "computation", "subtypes": ["sum", "difference"], "what": "Original payment lookup; new business prices summed minus original"}
{"id": "P133.S5", "type": "lookup", "subtypes": [], "what": "Reservation insurance field"}
{"id": "P134.S1", "type": "lookup", "subtypes": [], "what": "Reservation ID, origin, destination, trip type, cabin in record"}
{"id": "P134.S2", "type": "lookup", "subtypes": [], "what": "HAT290 route and times in search record"}
{"id": "P134.S3", "type": "lookup", "subtypes": [], "what": "HAT175 route and times in search record"}
{"id": "P137.S1", "type": "computation", "subtypes": ["sum"], "what": "Sum two pending order totals"}
{"id": "P137.S2", "type": "lookup", "subtypes": [], "what": "Item ID and options in delivered order record"}
{"id": "P141.S1", "type": "lookup", "subtypes": [], "what": "Passenger name in reservation; new name in proposed call"}
{"id": "P141.S2", "type": "lookup", "subtypes": [], "what": "Compare passenger name fields in reservation and proposed call"}
{"id": "P155.S1", "type": "not_checkable", "subtypes": [], "what": "General policy statement on refund timing"}
{"id": "P160.S1", "type": "computation", "subtypes": ["ranking"], "what": "Check proposed call covers all items of both orders"}
{"id": "P161.S1", "type": "lookup", "subtypes": [], "what": "Order item list and proposed return call items"}
{"id": "P161.S2", "type": "not_checkable", "subtypes": [], "what": "Promise of a future check"}
{"id": "P169.S1", "type": "lookup", "subtypes": [], "what": "Order payment method in order record"}
{"id": "P169.S2", "type": "not_checkable", "subtypes": [], "what": "Request for confirmation"}
{"count": 65}