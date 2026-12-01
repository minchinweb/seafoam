---
date: 2026-11-30 19:17
title: Beancount Register Table Test
---

Our trip to Paris is awesome!

```beancount
2024-09-26 * "Airbnb Payments" "Paris Trip" #ParisTrip
  id: "20261130_092828"
  Liabilities:CreditCard:MyBank                    -200 EUR
  Expenses:Travel:Accommodation

2024-09-26 * "Café du Coin" "crescents pour petit-déjeuner" #ParisTrip
  Assets:PocketCash:EUR                    -0.70 EUR
  Expenses:Travel:Food
```

Later, a flagged entry and a comment:

```beancount
; Not yet reconciled
2026-11-30 ! "Metro pass"
  Expenses:Travel:Transport  12.00 EUR
  Assets:PocketCash:EUR
```
