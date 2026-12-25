# Problem statement: support for two small online stores

*Both stores, their customers and all the numbers are made up.*

## The problem

Small online stores get the same questions every day: "Where is my order?", "Can I return this?", "When will I get my refund?" A person has to find the order, check the store's rules and write a reply. Customers wait for hours, answers aren't always consistent, and a wrong refund costs real money.

## The two stores

| | Quokka Gadgets | Banksia Threads |
|---|---|---|
| Sells | Phone chargers, headphones, smart lights | Clothes and shoes |
| Support team | 2 people | 3 people, and 1 manager |
| Tickets | About 40 a day | About 70 a day, and double during sales |
| Most common question | "It stopped working. What now?" | "It doesn't fit. Can I swap it?" |
| Return rule | 14 days, unopened. Faulty items: 12 months | 30 days, unworn, with tags. Sale items: exchange only |
| Order file | One row per order, dates like `22/12/2026` | One row per item, dates like `2026-12-22` |

## What goes wrong today

1. **Slow replies.** At Quokka Gadgets, a question sent on Friday night waits until Monday.
2. **Lost and repeated tickets.** Messages get buried in Discord, or two people answer the same one.
3. **Different answers to the same question.** One Banksia Threads employee refunded a sale item, and another refused.
4. **Risky refunds.** Nobody can show who approved a refund, or why.
5. **Messy order files.** Missing dates and repeated rows make orders hard to find.

## What Solvefox will do

- Save every ticket once, and confirm it within 3 seconds.
- Look up the order and the store's own policy, then draft a reply that names its source.
- Say "I don't know" and pass the ticket to a person when no policy fits.
- Wait for a manager's approval before every refund, and record who decided and when.
- Keep each store's data completely separate.

## How we'll know it works

| Goal | Target |
|---|---|
| Tickets lost or saved twice | 0 |
| Refunds without a manager's approval | 0 |
| Times one store sees another store's data | 0 |
| Policy answers that name their source | 100% |

## What it won't do

- Approve refunds by itself
- Use real customers, real orders or real payments
- Replace the support team. People handle anything unusual
