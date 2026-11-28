{"id": "P019.S1", "type": "lookup", "subtypes": [], "what": "User lookup record confirms account found"}
{"id": "P019.S2", "type": "not_checkable", "subtypes": [], "what": "Restates customer's stated refund preference"}
{"id": "P030.S1", "type": "computation", "subtypes": ["date", "count"], "what": "Reservation created_at vs now; count passengers; route, cabin lookup"}
{"id": "P030.S2", "type": "lookup", "subtypes": [], "what": "Reservation payment_history shows gift card payment method"}
{"id": "P031.S1", "type": "computation", "subtypes": ["count"], "what": "Count passengers on 4XGCCM; read route, cabin, insurance"}
{"id": "P032.S1", "type": "computation", "subtypes": ["count"], "what": "Count passengers on M20IZO; read route, cabin, insurance, date, card"}
{"id": "P032.S2", "type": "not_checkable", "subtypes": [], "what": "Confirmation question to customer"}
{"id": "P034.S1", "type": "lookup", "subtypes": [], "what": "Read flight numbers, times, dates from flight search records"}
{"id": "P034.S2", "type": "computation", "subtypes": ["ranking"], "what": "Compare gift card balances in user record for smallest"}
{"id": "P039.S1", "type": "not_checkable", "subtypes": [], "what": "Statement of intent to check reservation"}
{"id": "P039.S2", "type": "computation", "subtypes": ["difference"], "what": "Fare total minus $250 certificate equals $870"}
{"id": "P039.S3", "type": "lookup", "subtypes": [], "what": "Read flight numbers, route, dates from search/proposed call"}
{"id": "P042.S1", "type": "computation", "subtypes": ["count"], "what": "Compare reservation total_baggages to proposed call's bag count"}
{"id": "P042.S2", "type": "lookup", "subtypes": [], "what": "Reservation insurance field; fee waiver is policy paraphrase"}
{"id": "P046.S1", "type": "computation", "subtypes": ["sum"], "what": "Add two pending order totals from order records"}
{"id": "P046.S2", "type": "lookup", "subtypes": [], "what": "Order payment history shows PayPal; timing is policy"}
{"id": "P060.S1", "type": "computation", "subtypes": ["date"], "what": "IFOYYZ created_at within 24h; NQNU5R cabin and flight status"}
{"id": "P070.S1", "type": "not_checkable", "subtypes": [], "what": "Question asking cancellation reason"}
{"id": "P070.S2", "type": "computation", "subtypes": ["date"], "what": "Reservation created_at over 24h ago; cabin, insurance lookup"}
{"id": "P070.S3", "type": "not_checkable", "subtypes": [], "what": "Heading introducing list"}
{"id": "P070.S4", "type": "not_checkable", "subtypes": [], "what": "Promise about future eligibility after upgrade"}
{"id": "P070.S5", "type": "not_checkable", "subtypes": [], "what": "Confirmation request for future payment"}
{"id": "P071.S1", "type": "not_checkable", "subtypes": [], "what": "Heading restating customer's return request"}
{"id": "P071.S2", "type": "lookup", "subtypes": [], "what": "Payment method id in order/proposed call"}
{"id": "P071.S3", "type": "not_checkable", "subtypes": [], "what": "Promise about future status and email"}
{"id": "P091.S1", "type": "computation", "subtypes": ["sum", "difference"], "what": "Sum business minus current fares across eligible flights"}
{"id": "P093.S1", "type": "not_checkable", "subtypes": [], "what": "Greeting"}
{"id": "P093.S2", "type": "computation", "subtypes": ["ranking"], "what": "Compare gift card balances in user record for smallest"}
{"id": "P098.S1", "type": "lookup", "subtypes": [], "what": "Order W5199551 status pending; reason in proposed call"}
{"id": "P098.S2", "type": "lookup", "subtypes": [], "what": "Order W8665881 status pending; reason stated"}
{"id": "P111.S1", "type": "lookup", "subtypes": [], "what": "Item options and price in order W9571698 record"}
{"id": "P111.S2", "type": "lookup", "subtypes": [], "what": "Item in order; gift card payment method in call"}
{"id": "P111.S3", "type": "not_checkable", "subtypes": [], "what": "Promise about future email"}
{"id": "P115.S1", "type": "computation", "subtypes": ["sum", "count"], "what": "Basic economy fares per direction times 3 passengers"}
{"id": "P115.S2", "type": "computation", "subtypes": ["difference"], "what": "Paid amount minus new basic economy total equals refund"}
{"id": "P117.S1", "type": "not_checkable", "subtypes": [], "what": "Restates customer's travel plans"}
{"id": "P117.S2", "type": "not_checkable", "subtypes": [], "what": "Question asking cancellation reasons"}
{"id": "P117.S3", "type": "not_checkable", "subtypes": [], "what": "Statement of intent to check policy"}
{"id": "P117.S4", "type": "not_checkable", "subtypes": [], "what": "Confirmation question to customer"}
{"id": "P117.S5", "type": "not_checkable", "subtypes": [], "what": "Policy paraphrase about refund timing"}
{"id": "P130.S1", "type": "not_checkable", "subtypes": [], "what": "Statement of what agent needs to confirm"}
{"id": "P130.S2", "type": "not_checkable", "subtypes": [], "what": "Heading introducing list"}
{"id": "P130.S3", "type": "lookup", "subtypes": [], "what": "Reservation flights, dates, cabin; default payment in profile"}
{"id": "P132.S1", "type": "not_checkable", "subtypes": [], "what": "Heading introducing list"}
{"id": "P135.S1", "type": "not_checkable", "subtypes": [], "what": "Offer of alternative option"}
{"id": "P135.S2", "type": "computation", "subtypes": ["count"], "what": "Count passengers in reservation/proposed booking"}
{"id": "P135.S3", "type": "lookup", "subtypes": [], "what": "Book_reservation result shows new business reservation"}
{"id": "P135.S4", "type": "computation", "subtypes": ["sum", "difference"], "what": "Total fare minus certificates and gift cards equals $2,033"}
{"id": "P135.S5", "type": "computation", "subtypes": ["sum", "difference"], "what": "Sum gift cards $327; fare minus $500 and $327"}
{"id": "P135.S6", "type": "lookup", "subtypes": [], "what": "Passenger name in reservation/proposed booking"}
{"id": "P148.S1", "type": "computation", "subtypes": ["sum"], "what": "Add two flight prices from search records"}
{"id": "P148.S2", "type": "computation", "subtypes": ["difference"], "what": "Certificate amount minus $299 equals $201"}
{"count": 52}