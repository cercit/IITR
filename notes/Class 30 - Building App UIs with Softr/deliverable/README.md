# Lunch together: a group-ordering app

The class asked for a group-ordering app. I had already built one: [Ownly Together](https://samsm.vercel.app/ownly-together/), a working prototype.

This is the same idea as a no-code version: five small tables with invented data, and a prompt for Softr.

## Prompt for Softr

Bring the five CSV files into a new Airtable base first, and link the ID columns as in Class 29. Connect it to Softr. Then paste:

> Build an app where friends order lunch together from one restaurant. Only invited emails can log in.
> **Home:** open group orders with the restaurant, closing time and number of people. Button: "Join".
> **Group page:** everyone's dishes, each person's total, and the group total, worked out from menu price × quantity. Don't let anyone type a total.
> **Add a dish:** choose from menu_items, choose a quantity. A user can change or delete only their own lines, and only while the status is Open.
> **The person who started it** can close the order and mark who has paid.
> **Delivery page:** the events with times.
> Design for a phone first.

**Check:** group G1 must show ₹590 in total: Asha ₹180, Ravi ₹260 (not paid), Meena ₹150. Group G2 must show ₹380.

*Made with Claude's help, December 2026.*
