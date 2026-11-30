**Coverage (questions answered / questions asked)**

| Model | real | scripted |
| --- | --- | --- |
| Jev (stock) | 560/560 | 2086/2086 |
| Frontier, reasoning low | 560/560 | 2086/2086 |
| Frontier, reasoning high | 560/560 | 2086/2086 |

**Amount and payment-method questions: first run (ids stated the label) against the re-run under opaque ids. Only the re-run is used anywhere else.**

| Model | Question | Source | First run (leaky ids) | Re-run (opaque ids) |
| --- | --- | --- | --- | --- |
| Jev (stock) | amount | real | 127/170 (75%) | 127/170 (75%) |
| Jev (stock) | amount | scripted | 354/446 (79%) | 352/446 (79%) |
| Jev (stock) | method | real | 150/165 (91%) | 148/165 (90%) |
| Jev (stock) | method | scripted | 333/365 (91%) | 335/365 (92%) |
| Frontier, reasoning low | amount | real | 170/170 (100%) | 169/170 (99%) |
| Frontier, reasoning low | amount | scripted | 446/446 (100%) | 445/446 (100%) |
| Frontier, reasoning low | method | real | 165/165 (100%) | 165/165 (100%) |
| Frontier, reasoning low | method | scripted | 365/365 (100%) | 364/365 (100%) |
| Frontier, reasoning high | amount | real | 170/170 (100%) | 170/170 (100%) |
| Frontier, reasoning high | amount | scripted | 446/446 (100%) | 446/446 (100%) |
| Frontier, reasoning high | method | real | 165/165 (100%) | 165/165 (100%) |
| Frontier, reasoning high | method | scripted | 365/365 (100%) | 365/365 (100%) |

**Real calls: accuracy and AUC by question type**

| Question | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| accept | 112/174 (64%), AUC 0.7857 | 173/174 (99%), AUC 1.0000 | 169/174 (97%), AUC 0.9939 |
| amount | 127/170 (75%), AUC 0.8789 | 169/170 (99%), AUC 0.9933 | 170/170 (100%), AUC 1.0000 |
| method | 148/165 (90%), AUC 0.9999 | 165/165 (100%), AUC 1.0000 | 165/165 (100%), AUC 1.0000 |
| reason (7 classes) | 42/51 (82%) | 51/51 (100%) | 50/51 (98%) |

**Real calls: the accept question by true outcome**

| True outcome | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| accepted | 70/123 (57%) | 123/123 (100%) | 123/123 (100%) |
| refused: amounts_do_not_add_up | [0/3 (0%)] | [3/3 (100%)] | [3/3 (100%)] |
| refused: insufficient_balance | 1/6 (17%) | 6/6 (100%) | 5/6 (83%) |
| refused: invalid_request | [0/1 (0%)] | [1/1 (100%)] | [1/1 (100%)] |
| refused: not_available | [3/3 (100%)] | [3/3 (100%)] | [3/3 (100%)] |
| refused: payment_method_not_allowed | 18/18 (100%) | 17/18 (94%) | 14/18 (78%) |
| refused: record_not_found | 14/14 (100%) | 14/14 (100%) | 14/14 (100%) |
| refused: wrong_status | 6/6 (100%) | 6/6 (100%) | 6/6 (100%) |

**Real refusals: reason class right, by true class**

| True reason | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| amounts_do_not_add_up | [3/3 (100%)] | [3/3 (100%)] | [3/3 (100%)] |
| insufficient_balance | 6/6 (100%) | 6/6 (100%) | 6/6 (100%) |
| invalid_request | [1/1 (100%)] | [1/1 (100%)] | [1/1 (100%)] |
| not_available | [2/3 (67%)] | [3/3 (100%)] | [3/3 (100%)] |
| payment_method_not_allowed | 11/18 (61%) | 18/18 (100%) | 17/18 (94%) |
| record_not_found | 14/14 (100%) | 14/14 (100%) | 14/14 (100%) |
| wrong_status | 5/6 (83%) | 6/6 (100%) | 6/6 (100%) |

**Real accepted calls: predicted accepted, by tool**

| Tool | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| book_reservation | 10/15 (67%) | 15/15 (100%) | 15/15 (100%) |
| cancel_pending_order | 0/6 (0%) | 6/6 (100%) | 6/6 (100%) |
| cancel_reservation | 31/31 (100%) | 31/31 (100%) | 31/31 (100%) |
| exchange_delivered_order_items | [0/1 (0%)] | [1/1 (100%)] | [1/1 (100%)] |
| modify_pending_order_items | [0/2 (0%)] | [2/2 (100%)] | [2/2 (100%)] |
| modify_user_address | [0/2 (0%)] | [2/2 (100%)] | [2/2 (100%)] |
| return_delivered_order_items | 0/28 (0%) | 28/28 (100%) | 28/28 (100%) |
| send_certificate | [1/1 (100%)] | [1/1 (100%)] | [1/1 (100%)] |
| update_reservation_baggages | 8/8 (100%) | 8/8 (100%) | 8/8 (100%) |
| update_reservation_flights | 17/26 (65%) | 26/26 (100%) | 26/26 (100%) |
| update_reservation_passengers | [3/3 (100%)] | [3/3 (100%)] | [3/3 (100%)] |

**Real amount questions, by tool (true X and near-miss X together)**

| Tool | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| book_reservation | 25/30 (83%) | 30/30 (100%) | 30/30 (100%) |
| cancel_pending_order | 12/12 (100%) | 12/12 (100%) | 12/12 (100%) |
| cancel_reservation | 54/62 (87%) | 62/62 (100%) | 62/62 (100%) |
| modify_pending_order_items | [2/4 (50%)] | [4/4 (100%)] | [4/4 (100%)] |
| update_reservation_baggages | 5/10 (50%) | 10/10 (100%) | 10/10 (100%) |
| update_reservation_flights | 29/52 (56%) | 51/52 (98%) | 52/52 (100%) |

**Scripted calls: accuracy and AUC by question type**

| Question | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| accept | 514/826 (62%), AUC 0.7300 | 807/826 (98%), AUC 0.9960 | 813/826 (98%), AUC 0.9992 |
| amount | 352/446 (79%), AUC 0.9024 | 445/446 (100%), AUC 0.9999 | 446/446 (100%), AUC 1.0000 |
| method | 335/365 (92%), AUC 0.9995 | 364/365 (100%), AUC 1.0000 | 365/365 (100%), AUC 1.0000 |
| reason (7 classes) | 314/449 (70%) | 411/449 (92%) | 419/449 (93%) |

**Scripted calls: the accept question by true outcome**

| True outcome | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| accepted | 192/377 (51%) | 377/377 (100%) | 377/377 (100%) |
| refused: amounts_do_not_add_up | 1/22 (5%) | 19/22 (86%) | 22/22 (100%) |
| refused: insufficient_balance | 57/73 (78%) | 71/73 (97%) | 71/73 (97%) |
| refused: invalid_request | 19/73 (26%) | 73/73 (100%) | 73/73 (100%) |
| refused: not_available | 57/73 (78%) | 73/73 (100%) | 73/73 (100%) |
| refused: payment_method_not_allowed | 52/72 (72%) | 58/72 (81%) | 61/72 (85%) |
| refused: record_not_found | 64/64 (100%) | 64/64 (100%) | 64/64 (100%) |
| refused: wrong_status | 72/72 (100%) | 72/72 (100%) | 72/72 (100%) |

**Scripted refusals: reason class right, by true class**

| True reason | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| amounts_do_not_add_up | 22/22 (100%) | 21/22 (95%) | 21/22 (95%) |
| insufficient_balance | 64/73 (88%) | 66/73 (90%) | 71/73 (97%) |
| invalid_request | 61/73 (84%) | 73/73 (100%) | 73/73 (100%) |
| not_available | 38/73 (52%) | 66/73 (90%) | 67/73 (92%) |
| payment_method_not_allowed | 1/72 (1%) | 52/72 (72%) | 54/72 (75%) |
| record_not_found | 60/64 (94%) | 61/64 (95%) | 61/64 (95%) |
| wrong_status | 68/72 (94%) | 72/72 (100%) | 72/72 (100%) |

**Scripted accepted calls: predicted accepted, by tool**

| Tool | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| book_reservation | 37/41 (90%) | 41/41 (100%) | 41/41 (100%) |
| cancel_pending_order | 0/41 (0%) | 41/41 (100%) | 41/41 (100%) |
| cancel_reservation | 40/41 (98%) | 41/41 (100%) | 41/41 (100%) |
| exchange_delivered_order_items | 0/41 (0%) | 41/41 (100%) | 41/41 (100%) |
| modify_pending_order_items | 0/41 (0%) | 41/41 (100%) | 41/41 (100%) |
| modify_pending_order_payment | 0/11 (0%) | 11/11 (100%) | 11/11 (100%) |
| return_delivered_order_items | 0/41 (0%) | 41/41 (100%) | 41/41 (100%) |
| update_reservation_baggages | 39/40 (98%) | 40/40 (100%) | 40/40 (100%) |
| update_reservation_flights | 36/40 (90%) | 40/40 (100%) | 40/40 (100%) |
| update_reservation_passengers | 40/40 (100%) | 40/40 (100%) | 40/40 (100%) |

**Scripted amount questions, by tool (true X and near-miss X together)**

| Tool | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| book_reservation | 73/82 (89%) | 82/82 (100%) | 82/82 (100%) |
| cancel_pending_order | 82/82 (100%) | 82/82 (100%) | 82/82 (100%) |
| cancel_reservation | 72/82 (88%) | 82/82 (100%) | 82/82 (100%) |
| modify_pending_order_items | 64/82 (78%) | 82/82 (100%) | 82/82 (100%) |
| update_reservation_baggages | 20/40 (50%) | 40/40 (100%) | 40/40 (100%) |
| update_reservation_flights | 41/78 (53%) | 77/78 (99%) | 78/78 (100%) |
