**Coverage (questions answered / questions asked)**

| Model | real | scripted |
| --- | --- | --- |
| Jev (stock) | 560/560 | 2086/2086 |
| Frontier, reasoning low | 230/560 | 1285/2086 |
| Frontier, reasoning high | 86/560 | 439/2086 |

**Real calls: accuracy and AUC by question type**

| Question | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| accept | 112/174 (64%), AUC 0.786 | 173/174 (99%), AUC 1.000 | 83/86 (97%), AUC 0.996 |
| amount | 127/170 (75%), AUC 0.879 | 5/5 (100%), AUC 1.000 | – |
| method | 150/165 (91%), AUC 1.000 | – | – |
| reason (7 classes) | 42/51 (82%) | 51/51 (100%) | – |

**Real calls: the accept question by true outcome**

| True outcome | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| accepted | 70/123 (57%) | 123/123 (100%) | 62/62 (100%) |
| refused: amounts_do_not_add_up | [0/3 (0%)] | [3/3 (100%)] | [2/2 (100%)] |
| refused: insufficient_balance | 1/6 (17%) | 6/6 (100%) | [2/3 (67%)] |
| refused: invalid_request | [0/1 (0%)] | [1/1 (100%)] | – |
| refused: not_available | [3/3 (100%)] | [3/3 (100%)] | [1/1 (100%)] |
| refused: payment_method_not_allowed | 18/18 (100%) | 17/18 (94%) | 5/7 (71%) |
| refused: record_not_found | 14/14 (100%) | 14/14 (100%) | 6/6 (100%) |
| refused: wrong_status | 6/6 (100%) | 6/6 (100%) | 5/5 (100%) |

**Real refusals: reason class right, by true class**

| True reason | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| amounts_do_not_add_up | [3/3 (100%)] | [3/3 (100%)] | – |
| insufficient_balance | 6/6 (100%) | 6/6 (100%) | – |
| invalid_request | [1/1 (100%)] | [1/1 (100%)] | – |
| not_available | [2/3 (67%)] | [3/3 (100%)] | – |
| payment_method_not_allowed | 11/18 (61%) | 18/18 (100%) | – |
| record_not_found | 14/14 (100%) | 14/14 (100%) | – |
| wrong_status | 5/6 (83%) | 6/6 (100%) | – |

**Real accepted calls: predicted accepted, by tool**

| Tool | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| book_reservation | 10/15 (67%) | 15/15 (100%) | 7/7 (100%) |
| cancel_pending_order | 0/6 (0%) | 6/6 (100%) | 5/5 (100%) |
| cancel_reservation | 31/31 (100%) | 31/31 (100%) | 13/13 (100%) |
| exchange_delivered_order_items | [0/1 (0%)] | [1/1 (100%)] | – |
| modify_pending_order_items | [0/2 (0%)] | [2/2 (100%)] | [1/1 (100%)] |
| modify_user_address | [0/2 (0%)] | [2/2 (100%)] | [1/1 (100%)] |
| return_delivered_order_items | 0/28 (0%) | 28/28 (100%) | 19/19 (100%) |
| send_certificate | [1/1 (100%)] | [1/1 (100%)] | [1/1 (100%)] |
| update_reservation_baggages | 8/8 (100%) | 8/8 (100%) | 5/5 (100%) |
| update_reservation_flights | 17/26 (65%) | 26/26 (100%) | 8/8 (100%) |
| update_reservation_passengers | [3/3 (100%)] | [3/3 (100%)] | [2/2 (100%)] |

**Real amount questions, by tool (true X and near-miss X together)**

| Tool | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| book_reservation | 26/30 (87%) | [1/1 (100%)] | – |
| cancel_pending_order | 12/12 (100%) | – | – |
| cancel_reservation | 57/62 (92%) | [2/2 (100%)] | – |
| modify_pending_order_items | [1/4 (25%)] | – | – |
| update_reservation_baggages | 5/10 (50%) | – | – |
| update_reservation_flights | 26/52 (50%) | [2/2 (100%)] | – |

**Scripted calls: accuracy and AUC by question type**

| Question | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| accept | 514/826 (62%), AUC 0.730 | 807/826 (98%), AUC 0.996 | 432/439 (98%), AUC 0.999 |
| amount | 354/446 (79%), AUC 0.901 | 10/10 (100%), AUC 1.000 | – |
| method | 333/365 (91%), AUC 1.000 | – | – |
| reason (7 classes) | 314/449 (70%) | 411/449 (92%) | – |

**Scripted calls: the accept question by true outcome**

| True outcome | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| accepted | 192/377 (51%) | 377/377 (100%) | 210/210 (100%) |
| refused: amounts_do_not_add_up | 1/22 (5%) | 19/22 (86%) | 12/12 (100%) |
| refused: insufficient_balance | 57/73 (78%) | 71/73 (97%) | 37/37 (100%) |
| refused: invalid_request | 19/73 (26%) | 73/73 (100%) | 36/36 (100%) |
| refused: not_available | 57/73 (78%) | 73/73 (100%) | 35/35 (100%) |
| refused: payment_method_not_allowed | 52/72 (72%) | 58/72 (81%) | 34/41 (83%) |
| refused: record_not_found | 64/64 (100%) | 64/64 (100%) | 34/34 (100%) |
| refused: wrong_status | 72/72 (100%) | 72/72 (100%) | 34/34 (100%) |

**Scripted refusals: reason class right, by true class**

| True reason | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| amounts_do_not_add_up | 22/22 (100%) | 21/22 (95%) | – |
| insufficient_balance | 64/73 (88%) | 66/73 (90%) | – |
| invalid_request | 61/73 (84%) | 73/73 (100%) | – |
| not_available | 38/73 (52%) | 66/73 (90%) | – |
| payment_method_not_allowed | 1/72 (1%) | 52/72 (72%) | – |
| record_not_found | 60/64 (94%) | 61/64 (95%) | – |
| wrong_status | 68/72 (94%) | 72/72 (100%) | – |

**Scripted accepted calls: predicted accepted, by tool**

| Tool | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| book_reservation | 37/41 (90%) | 41/41 (100%) | 16/16 (100%) |
| cancel_pending_order | 0/41 (0%) | 41/41 (100%) | 24/24 (100%) |
| cancel_reservation | 40/41 (98%) | 41/41 (100%) | 27/27 (100%) |
| exchange_delivered_order_items | 0/41 (0%) | 41/41 (100%) | 22/22 (100%) |
| modify_pending_order_items | 0/41 (0%) | 41/41 (100%) | 23/23 (100%) |
| modify_pending_order_payment | 0/11 (0%) | 11/11 (100%) | 8/8 (100%) |
| return_delivered_order_items | 0/41 (0%) | 41/41 (100%) | 22/22 (100%) |
| update_reservation_baggages | 39/40 (98%) | 40/40 (100%) | 25/25 (100%) |
| update_reservation_flights | 36/40 (90%) | 40/40 (100%) | 22/22 (100%) |
| update_reservation_passengers | 40/40 (100%) | 40/40 (100%) | 21/21 (100%) |

**Scripted amount questions, by tool (true X and near-miss X together)**

| Tool | Jev (stock) | Frontier, reasoning low | Frontier, reasoning high |
| --- | --- | --- | --- |
| book_reservation | 74/82 (90%) | [3/3 (100%)] | – |
| cancel_pending_order | 82/82 (100%) | [1/1 (100%)] | – |
| cancel_reservation | 70/82 (85%) | [2/2 (100%)] | – |
| modify_pending_order_items | 66/82 (80%) | [3/3 (100%)] | – |
| update_reservation_baggages | 20/40 (50%) | [1/1 (100%)] | – |
| update_reservation_flights | 42/78 (54%) | – | – |
