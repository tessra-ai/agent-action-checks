{"id": "P003.S1", "type": "not_checkable", "subtypes": [], "what": "Heading introducing a list; no claim by itself"}
{"id": "P003.S2", "type": "lookup", "subtypes": [], "what": "Order #W9389413 payment_history amount and status delivered"}
{"id": "P011.S1", "type": "not_checkable", "subtypes": [], "what": "Lists cancellation reason options; policy paraphrase"}
{"id": "P011.S2", "type": "computation", "subtypes": ["sum", "difference"], "what": "Sum certificate and gift card balances, subtract from $3,360 fare"}
{"id": "P011.S3", "type": "lookup", "subtypes": [], "what": "Reservation K1NW8N exists for user; reason is customer-stated"}
{"id": "P011.S4", "type": "lookup", "subtypes": [], "what": "Flight HAT023 date, origin, destination in search/proposed call"}
{"id": "P011.S5", "type": "computation", "subtypes": ["sum", "difference"], "what": "Sum certificates and gift card balances, remainder of total fare"}
{"id": "P015.S1", "type": "not_checkable", "subtypes": [], "what": "Restates customer's travel plan"}
{"id": "P015.S2", "type": "lookup", "subtypes": [], "what": "Reservation 5BGGWZ route and date fields"}
{"id": "P015.S3", "type": "not_checkable", "subtypes": [], "what": "Request for cancellation reason; a question"}
{"id": "P015.S4", "type": "not_checkable", "subtypes": [], "what": "Statement of intent and customer-stated reason"}
{"id": "P015.S5", "type": "computation", "subtypes": ["chained", "date"], "what": "Each reservation's cabin, insurance, creation date versus cancellation policy"}
{"id": "P015.S6", "type": "not_checkable", "subtypes": [], "what": "Confirmation question to customer"}
{"id": "P036.S1", "type": "not_checkable", "subtypes": [], "what": "Cancellation reason option list item"}
{"id": "P036.S2", "type": "not_checkable", "subtypes": [], "what": "Restates customer-stated cancellation reason"}
{"id": "P036.S3", "type": "not_checkable", "subtypes": [], "what": "Offer of further help"}
{"id": "P036.S4", "type": "lookup", "subtypes": [], "what": "Reservation 9HBUV8 route, date, insurance fields"}
{"id": "P036.S5", "type": "not_checkable", "subtypes": [], "what": "Restates customer-stated cancellation reason"}
{"id": "P047.S1", "type": "computation", "subtypes": ["chained"], "what": "Non-free status depends on gold tier, economy cabin, passenger count"}
{"id": "P049.S1", "type": "lookup", "subtypes": [], "what": "Reservation N6F783 route and date fields"}
{"id": "P055.S1", "type": "lookup", "subtypes": [], "what": "Bag count in proposed update call"}
{"id": "P065.S1", "type": "lookup", "subtypes": [], "what": "Order #W2890441 water bottle item price and status"}
{"id": "P073.S1", "type": "lookup", "subtypes": [], "what": "Passenger names in proposed booking call"}
{"id": "P073.S2", "type": "lookup", "subtypes": [], "what": "Baggage field in proposed booking call"}
{"id": "P073.S3", "type": "lookup", "subtypes": [], "what": "Insurance field in proposed booking call"}
{"id": "P073.S4", "type": "lookup", "subtypes": [], "what": "Gift card balance in user profile payment methods"}
{"id": "P078.S1", "type": "lookup", "subtypes": [], "what": "Reservation M20IZO trip type, date, route, passengers, cabin"}
{"id": "P078.S2", "type": "computation", "subtypes": ["chained"], "what": "Eligibility chains membership, cabin, insurance, booking date per policy"}
{"id": "P080.S1", "type": "lookup", "subtypes": [], "what": "HAT033 basic economy price in flight search"}
{"id": "P080.S2", "type": "computation", "subtypes": ["difference"], "what": "Compare new $73 fare against original reservation price"}
{"id": "P080.S3", "type": "not_checkable", "subtypes": [], "what": "Heading introducing confirmation details"}
{"id": "P084.S1", "type": "computation", "subtypes": ["ranking"], "what": "Compare business prices across one-stop options for cheapest"}
{"id": "P084.S2", "type": "lookup", "subtypes": [], "what": "Reservation payment_history payment method"}
{"id": "P084.S3", "type": "computation", "subtypes": ["sum", "difference"], "what": "Sum certificate and gift card balances, subtract from $3,360"}
{"id": "P084.S4", "type": "lookup", "subtypes": [], "what": "MasterCard charge amount in proposed call payments"}
{"id": "P084.S5", "type": "computation", "subtypes": ["sum"], "what": "Multiply per-passenger fare by two, match Visa payment"}
{"id": "P092.S1", "type": "lookup", "subtypes": [], "what": "Reservation D1EW9B route and date fields"}
{"id": "P114.S1", "type": "not_checkable", "subtypes": [], "what": "Lists cancellation reason options"}
{"id": "P114.S2", "type": "lookup", "subtypes": [], "what": "Reservation IFOYYZ route, cabin, passengers, insurance, created_at"}
{"id": "P114.S3", "type": "lookup", "subtypes": [], "what": "Reservation NQNU5R route, cabin, passengers, insurance, created_at"}
{"id": "P120.S1", "type": "computation", "subtypes": ["date"], "what": "created_at versus current time within 24 hours"}
{"id": "P124.S1", "type": "lookup", "subtypes": [], "what": "Order #W9389413 items and delivered status"}
{"id": "P127.S1", "type": "computation", "subtypes": ["sum"], "what": "Sum economy segment prices for each itinerary"}
{"id": "P127.S2", "type": "not_checkable", "subtypes": [], "what": "Confirmation request to customer"}
{"id": "P127.S3", "type": "lookup", "subtypes": [], "what": "HAT110 route and times in flight search"}
{"id": "P127.S4", "type": "lookup", "subtypes": [], "what": "HAT172 route and times in flight search"}
{"id": "P129.S1", "type": "not_checkable", "subtypes": [], "what": "Question to customer"}
{"id": "P129.S2", "type": "lookup", "subtypes": [], "what": "HAT268 price in reservation and business price in search"}
{"id": "P129.S3", "type": "computation", "subtypes": ["sum", "difference"], "what": "Sum business minus paid prices across eligible flights and passengers"}
{"id": "P140.S1", "type": "lookup", "subtypes": [], "what": "Reservation M20IZO fields and card ending 7334 in profile"}
{"id": "P140.S2", "type": "not_checkable", "subtypes": [], "what": "Request for customer confirmation"}
{"id": "P143.S1", "type": "not_checkable", "subtypes": [], "what": "Request for cancellation reason"}
{"id": "P143.S2", "type": "not_checkable", "subtypes": [], "what": "Statement of intent and customer-stated reason"}
{"id": "P143.S3", "type": "computation", "subtypes": ["chained", "date"], "what": "Each reservation's cabin, insurance, creation date versus cancellation policy"}
{"id": "P143.S4", "type": "not_checkable", "subtypes": [], "what": "Confirmation question to customer"}
{"id": "P150.S1", "type": "not_checkable", "subtypes": [], "what": "Heading introducing planned actions"}
{"id": "P150.S2", "type": "computation", "subtypes": ["sum", "count"], "what": "Sum business segment prices times two passengers"}
{"id": "P150.S3", "type": "computation", "subtypes": ["difference"], "what": "Business total minus $498 paid in payment_history"}
{"id": "P150.S4", "type": "computation", "subtypes": ["chained"], "what": "Gold tier with cabin determines free bag allowance"}
{"id": "P150.S5", "type": "not_checkable", "subtypes": [], "what": "Confirmation question to customer"}
{"count": 61}