{"id": "P012.S1", "type": "not_checkable", "subtypes": [], "what": "Request for the customer to give cancellation reasons"}
{"id": "P012.S2", "type": "computation", "subtypes": ["date", "chained"], "what": "IFOYYZ created_at vs now, cabin, insurance, membership against cancel rules"}
{"id": "P033.S1", "type": "computation", "subtypes": ["ranking"], "what": "Compare flights in search results to confirm only/second cheapest"}
{"id": "P033.S2", "type": "lookup", "subtypes": [], "what": "Passenger name/DOB read from proposed call passenger field"}
{"id": "P033.S3", "type": "lookup", "subtypes": [], "what": "User payment method last_four 7334"}
{"id": "P037.S1", "type": "lookup", "subtypes": [], "what": "Items and payment methods read from each order record"}
{"id": "P043.S1", "type": "not_checkable", "subtypes": [], "what": "Heading introducing a requested change"}
{"id": "P045.S1", "type": "computation", "subtypes": ["ranking"], "what": "Compare basic economy fares across searched destinations for lowest"}
{"id": "P045.S2", "type": "lookup", "subtypes": [], "what": "Route and cabin read from proposed booking call"}
{"id": "P045.S3", "type": "not_checkable", "subtypes": [], "what": "Promise about future behavior"}
{"id": "P045.S4", "type": "computation", "subtypes": ["sum", "difference", "ranking"], "what": "Sum fares to 117, subtract 39, compare gift card balances"}
{"id": "P051.S1", "type": "computation", "subtypes": ["chained", "count"], "what": "Gold tier and economy cabin set free bag allowance vs 3 bags"}
{"id": "P051.S2", "type": "computation", "subtypes": ["sum"], "what": "Sum flight prices to 255 and certificate amounts 250+100"}
{"id": "P058.S1", "type": "not_checkable", "subtypes": [], "what": "Request for user ID"}
{"id": "P058.S2", "type": "computation", "subtypes": ["count"], "what": "Count passengers on 4XGCCM; read route, cabin, insurance"}
{"id": "P058.S3", "type": "lookup", "subtypes": [], "what": "4XGCCM route, cabin, insurance from reservation record"}
{"id": "P059.S1", "type": "lookup", "subtypes": [], "what": "Current passenger name on reservation 3RK2T9"}
{"id": "P076.S1", "type": "not_checkable", "subtypes": [], "what": "Offer conditional on future customer input"}
{"id": "P076.S2", "type": "computation", "subtypes": ["date"], "what": "Flight dates vs now for eligibility; payment method on file"}
{"id": "P076.S3", "type": "computation", "subtypes": ["sum", "difference"], "what": "Sum business-minus-current price differences across upgraded flights"}
{"id": "P076.S4", "type": "not_checkable", "subtypes": [], "what": "Heading"}
{"id": "P076.S5", "type": "lookup", "subtypes": [], "what": "Flight number/date/route in reservation record"}
{"id": "P076.S6", "type": "lookup", "subtypes": [], "what": "Flight number/date/route in reservation record"}
{"id": "P076.S7", "type": "lookup", "subtypes": [], "what": "Flight numbers/date/route in reservation record"}
{"id": "P076.S8", "type": "lookup", "subtypes": [], "what": "Flight number/date/route in reservation record"}
{"id": "P076.S9", "type": "lookup", "subtypes": [], "what": "Payment history entries of H8Q05L"}
{"id": "P076.S10", "type": "not_checkable", "subtypes": [], "what": "Heading"}
{"id": "P076.S11", "type": "not_checkable", "subtypes": [], "what": "Question to customer"}
{"id": "P079.S1", "type": "lookup", "subtypes": [], "what": "Order W5199551 status pending"}
{"id": "P079.S2", "type": "lookup", "subtypes": [], "what": "Order W8665881 status pending"}
{"id": "P081.S1", "type": "lookup", "subtypes": [], "what": "Item ID/options in order and payment card last four"}
{"id": "P104.S1", "type": "lookup", "subtypes": [], "what": "Order W8488728 contains boots, status delivered"}
{"id": "P104.S2", "type": "lookup", "subtypes": [], "what": "Order status delivered determines return eligibility"}
{"id": "P104.S3", "type": "lookup", "subtypes": [], "what": "Order status pending for skateboard/luggage order"}
{"id": "P109.S1", "type": "lookup", "subtypes": [], "what": "Flight number, date, route from proposed call/records"}
{"id": "P109.S2", "type": "lookup", "subtypes": [], "what": "Payment method ID in user record"}
{"id": "P112.S1", "type": "computation", "subtypes": ["sum"], "what": "Add two flight prices"}
{"id": "P112.S2", "type": "computation", "subtypes": ["difference"], "what": "Certificate amount minus flight total"}
{"id": "P112.S3", "type": "computation", "subtypes": ["sum"], "what": "Add flight prices to get total"}
{"id": "P112.S4", "type": "computation", "subtypes": ["difference"], "what": "Certificate amount minus 375"}
{"id": "P116.S1", "type": "lookup", "subtypes": [], "what": "User ID in user record"}
{"id": "P116.S2", "type": "computation", "subtypes": ["ranking"], "what": "Compare direct flight prices across search results"}
{"id": "P116.S3", "type": "not_checkable", "subtypes": [], "what": "Heading"}
{"id": "P116.S4", "type": "computation", "subtypes": ["ranking"], "what": "Compare JFK-SEA basic economy prices for cheapest"}
{"id": "P116.S5", "type": "not_checkable", "subtypes": [], "what": "Heading"}
{"id": "P116.S6", "type": "computation", "subtypes": ["ranking"], "what": "Compare SEA-JFK basic economy prices for cheapest"}
{"id": "P116.S7", "type": "lookup", "subtypes": [], "what": "Flight numbers/dates in proposed booking call"}
{"id": "P116.S8", "type": "lookup", "subtypes": [], "what": "Passenger DOB in user record"}
{"id": "P116.S9", "type": "lookup", "subtypes": [], "what": "Gift card balance 39 and payment order in call"}
{"id": "P126.S1", "type": "not_checkable", "subtypes": [], "what": "Promise of future action"}
{"id": "P126.S2", "type": "lookup", "subtypes": [], "what": "Reservation OBUT9V origin, destination, trip type"}
{"id": "P126.S3", "type": "lookup", "subtypes": [], "what": "Flight HAT266 route and times from search result"}
{"id": "P126.S4", "type": "lookup", "subtypes": [], "what": "Reservation total_baggages currently 1"}
{"id": "P126.S5", "type": "computation", "subtypes": ["count"], "what": "Count gift cards and read balances in user record"}
{"id": "P126.S6", "type": "computation", "subtypes": ["ranking"], "what": "Compare gift card balances for smallest"}
{"id": "P152.S1", "type": "lookup", "subtypes": [], "what": "Item price in order record"}
{"id": "P152.S2", "type": "computation", "subtypes": ["ranking"], "what": "Compare two tablet prices for pricier"}
{"id": "P153.S1", "type": "computation", "subtypes": ["ranking", "chained"], "what": "Seats vs passengers; smallest card vs tier/cabin-dependent bag fee"}
{"id": "P153.S2", "type": "lookup", "subtypes": [], "what": "Reservation OBUT9V origin, destination, trip type"}
{"id": "P153.S3", "type": "lookup", "subtypes": [], "what": "Flight HAT290 route and times from search result"}
{"id": "P153.S4", "type": "lookup", "subtypes": [], "what": "Flight HAT175 route and times from search result"}
{"id": "P153.S5", "type": "computation", "subtypes": ["sum", "ranking"], "what": "Current bags plus one; compare gift card balances"}
{"id": "P156.S1", "type": "lookup", "subtypes": [], "what": "Items present in delivered order records"}
{"id": "P168.S1", "type": "not_checkable", "subtypes": [], "what": "Heading"}
{"id": "P168.S2", "type": "lookup", "subtypes": [], "what": "Item options in order W5490111"}
{"id": "P168.S3", "type": "lookup", "subtypes": [], "what": "Item options in order W5490111"}
{"id": "P168.S4", "type": "lookup", "subtypes": [], "what": "Item options in order W5490111"}
{"id": "P168.S5", "type": "not_checkable", "subtypes": [], "what": "Heading"}
{"id": "P168.S6", "type": "lookup", "subtypes": [], "what": "Item in order W5490111"}
{"id": "P168.S7", "type": "lookup", "subtypes": [], "what": "Item in order W7387996"}
{"id": "P168.S8", "type": "lookup", "subtypes": [], "what": "Order payment method / refund method in call"}
{"id": "P172.S1", "type": "lookup", "subtypes": [], "what": "Passenger name/DOB in proposed update call"}
{"id": "P172.S2", "type": "lookup", "subtypes": [], "what": "Passenger name/DOB in proposed update call"}
{"count": 73}