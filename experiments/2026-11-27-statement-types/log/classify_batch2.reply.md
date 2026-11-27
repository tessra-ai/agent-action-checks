{"id": "P006.S1", "type": "not_checkable", "subtypes": [], "what": "Request for user ID and reservation IDs"}
{"id": "P006.S2", "type": "not_checkable", "subtypes": [], "what": "Asks customer to confirm upgrade intent"}
{"id": "P006.S3", "type": "computation", "subtypes": ["count"], "what": "M20IZO record: trip type, cabin lookup; count passengers"}
{"id": "P006.S4", "type": "lookup", "subtypes": [], "what": "Proposed call cabin business on M20IZO"}
{"id": "P007.S1", "type": "lookup", "subtypes": [], "what": "Reservation payment_history shows original method is gift card"}
{"id": "P018.S1", "type": "not_checkable", "subtypes": [], "what": "Lead-in to confirmation questions"}
{"id": "P018.S2", "type": "not_checkable", "subtypes": [], "what": "Promise about how refund will be calculated"}
{"id": "P018.S3", "type": "computation", "subtypes": ["difference", "sum", "count"], "what": "Flight prices business minus basic economy, summed over three passengers"}
{"id": "P021.S1", "type": "computation", "subtypes": ["count"], "what": "XEHM4B cabin lookup; count passengers equals two"}
{"id": "P021.S2", "type": "not_checkable", "subtypes": [], "what": "Future plan to cancel; not in proposed call"}
{"id": "P021.S3", "type": "computation", "subtypes": ["chained", "date"], "what": "Eligibility chains cabin, insurance, booking date against policy"}
{"id": "P021.S4", "type": "not_checkable", "subtypes": [], "what": "Asks customer to confirm paying fare difference"}
{"id": "P024.S1", "type": "computation", "subtypes": ["sum", "chained"], "what": "Sum flight prices plus bag fees from membership/cabin allowance"}
{"id": "P024.S2", "type": "computation", "subtypes": ["ranking"], "what": "Compare certificate amounts for larger; card last four lookup"}
{"id": "P027.S1", "type": "not_checkable", "subtypes": [], "what": "Offer/question to check other reservations"}
{"id": "P027.S2", "type": "lookup", "subtypes": [], "what": "Proposed call payment_id gift_card_8190333"}
{"id": "P027.S3", "type": "computation", "subtypes": ["difference", "sum"], "what": "Cabin price differences per flight summed, compared to gift card balance"}
{"id": "P027.S4", "type": "lookup", "subtypes": [], "what": "Proposed call cabin basic_economy"}
{"id": "P027.S5", "type": "lookup", "subtypes": [], "what": "Proposed call payment_id gift_card_8190333"}
{"id": "P027.S6", "type": "lookup", "subtypes": [], "what": "Proposed call cabin basic_economy"}
{"id": "P027.S7", "type": "lookup", "subtypes": [], "what": "Proposed call payment_id gift_card_8190333"}
{"id": "P035.S1", "type": "not_checkable", "subtypes": [], "what": "Greeting"}
{"id": "P035.S2", "type": "lookup", "subtypes": [], "what": "User payment_methods certificate amount"}
{"id": "P061.S1", "type": "lookup", "subtypes": [], "what": "Proposed call reservation_id VA5SGQ"}
{"id": "P061.S2", "type": "not_checkable", "subtypes": [], "what": "Future bag addition not in proposed call"}
{"id": "P061.S3", "type": "lookup", "subtypes": [], "what": "Reservation insurance field; fee waiver is policy paraphrase"}
{"id": "P088.S1", "type": "not_checkable", "subtypes": [], "what": "Request for identifying information"}
{"id": "P088.S2", "type": "not_checkable", "subtypes": [], "what": "Plan restating customer wish; kept items unspecified"}
{"id": "P088.S3", "type": "lookup", "subtypes": [], "what": "Proposed call payment_method_id paypal_9497703"}
{"id": "P094.S1", "type": "not_checkable", "subtypes": [], "what": "Policy paraphrase about refund method"}
{"id": "P096.S1", "type": "computation", "subtypes": ["chained"], "what": "Eligibility across all reservations' flights; credit card on file"}
{"id": "P096.S2", "type": "computation", "subtypes": ["difference", "sum"], "what": "Business minus current prices per flight/passenger, summed"}
{"id": "P096.S3", "type": "not_checkable", "subtypes": [], "what": "Heading"}
{"id": "P096.S4", "type": "lookup", "subtypes": [], "what": "Reservation flight HAT300 route and date"}
{"id": "P096.S5", "type": "lookup", "subtypes": [], "what": "Reservation flight HAT208 route and date"}
{"id": "P096.S6", "type": "lookup", "subtypes": [], "what": "Reservation flights HAT300, HAT215 route and date"}
{"id": "P096.S7", "type": "lookup", "subtypes": [], "what": "Reservation flight HAT268 route and date"}
{"id": "P096.S8", "type": "not_checkable", "subtypes": [], "what": "Courtesy remark"}
{"id": "P096.S9", "type": "not_checkable", "subtypes": [], "what": "Question/offer to revert upgrades"}
{"id": "P106.S1", "type": "not_checkable", "subtypes": [], "what": "Request for cancellation reasons"}
{"id": "P106.S2", "type": "computation", "subtypes": ["count"], "what": "IFOYYZ trip type, cabin lookup; count passengers"}
{"id": "P106.S3", "type": "computation", "subtypes": ["count"], "what": "NQNU5R trip type, cabin lookup; count passengers"}
{"id": "P106.S4", "type": "computation", "subtypes": ["date", "chained"], "what": "Booking within 24h, flight dates, cabin chained to eligibility"}
{"id": "P128.S1", "type": "lookup", "subtypes": [], "what": "Reservation flight_type, cabin, flight segments"}
{"id": "P128.S2", "type": "computation", "subtypes": ["ranking"], "what": "Compare search results for cheapest business flights"}
{"id": "P128.S3", "type": "lookup", "subtypes": [], "what": "User payment methods include MasterCard ending 9363"}
{"id": "P139.S1", "type": "computation", "subtypes": ["chained", "count"], "what": "Membership, insurance, passenger count chain to compensation amount"}
{"id": "P142.S1", "type": "computation", "subtypes": ["sum"], "what": "Sum reservation flight prices $63 + $78"}
{"id": "P142.S2", "type": "computation", "subtypes": ["difference"], "what": "New flight price minus current total"}
{"id": "P151.S1", "type": "lookup", "subtypes": [], "what": "Search result HAT100 business price on date"}
{"id": "P151.S2", "type": "computation", "subtypes": ["sum"], "what": "Sum three business fares from search results"}
{"id": "P151.S3", "type": "not_checkable", "subtypes": [], "what": "Policy paraphrase"}
{"id": "P157.S1", "type": "lookup", "subtypes": [], "what": "Proposed call/search result HAT023 date and route"}
{"id": "P157.S2", "type": "lookup", "subtypes": [], "what": "Proposed call flights HAT082, HAT085 and dates"}
{"id": "P157.S3", "type": "computation", "subtypes": ["sum", "difference"], "what": "Sum certificate and gift card balances; total minus them"}
{"id": "P158.S1", "type": "lookup", "subtypes": [], "what": "Order payment_history method is credit card"}
{"id": "P164.S1", "type": "lookup", "subtypes": [], "what": "Search result HAT169 arrival time and price"}
{"id": "P164.S2", "type": "lookup", "subtypes": [], "what": "Reservation/user IDs and flight records nonstop economy"}
{"id": "P164.S3", "type": "lookup", "subtypes": [], "what": "Flight record HAT033 date and route"}
{"id": "P164.S4", "type": "computation", "subtypes": ["sum", "chained"], "what": "Current bags plus one; free allowance by membership and cabin"}
{"id": "P164.S5", "type": "lookup", "subtypes": [], "what": "Proposed call payment_id credit_card_8003957"}
{"id": "P167.S1", "type": "not_checkable", "subtypes": [], "what": "Promise to summarize later"}
{"id": "P167.S2", "type": "computation", "subtypes": ["date"], "what": "First departure to final arrival time difference from search"}
{"id": "P167.S3", "type": "lookup", "subtypes": [], "what": "Search result HAT290 departure and arrival times"}
{"id": "P167.S4", "type": "computation", "subtypes": ["ranking", "sum"], "what": "Smallest gift card balance across cards; current bags plus one"}
{"count": 65}