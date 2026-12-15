# Subscription Analyst (Work in Progress)
An object-oriented Python tool designed to analyze subscribed emails in an inbox and evaluate whether a user should cancel, maintain, or safely add more subscriptions while still reading all their messages.

## Features
* **Subscription Class**: Tracks `Subscriptions` based on their company/newsletter name, paid or free status, and price per month.
* **Email status & cancellation**: Tracks `Email` objects based on whether they are part of a subscription, read, and/or important or a combination of all three attributes, as well as updating their subscription status when a subscription is cancelled.
* **Inbox Sorting**: Sorts emails in an `Inbox` into read or unread, and important or not important categories, as well as calculating the percentage of Emails in the Inbox that were read.

## How to Run
1. Make sure you have **Python 3.10+** installed on your computer (no external libraries required).
2. Download or clone this repository to your machine.
3. Open your terminal in the project folder and run:
   ```bash
   python subscription_analyst.py
   ```

## Future Plans
### Short-Term Improvements
- [ ] Make sure that subscription prices are non-negative values that can include floats or integers
- [x] Add duplicate-entry protection for `Inbox.add_email()` so the same `Email` object cannot be added twice
- [x] Build the subscription evaluation method to recommend cancelling or maintaining a subscription based on current read rates
- [x] Filter and return list of emails by subscription name

### Future Features
- [ ] Factor in daily reading capacity and inbox fullness capacity into subscription management
- [ ] Add a cost-per-read rating for subscriptions
- [ ] Change `Inbox.__repr__()` to create a more efficient way of representing an inbox for debugging
