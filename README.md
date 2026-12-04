# Balance Hockey Club website

The landing page for balancehockeyclub.com. It is hosted on Cloudflare Pages, and signups are stored in Cloudflare D1.

- `public/` holds the static site (index.html and assets).
- `functions/api/signup.js` handles `POST /api/signup` and saves form submissions to D1.
- `schema.sql` is the database table.

## One-time Cloudflare setup

1. **Create the database.** In the Cloudflare dashboard, go to Storage & Databases → D1 → Create, and name it `balance-hockey-signups`. Open its Console, paste the contents of `schema.sql`, and run it.
2. **Create the site.** Go to Workers & Pages → Create → Pages → Connect to Git, and pick this repo. Set the framework preset to None, leave the build command empty, and set the output directory to `public`.
3. **Bind the database.** In the Pages project, go to Settings → Bindings → Add → D1 database. Set the variable name to `DB` and the database to `balance-hockey-signups`. Redeploy afterwards.
4. **Add the domain.** In the Pages project, go to Custom domains, add `balancehockeyclub.com` and `www.balancehockeyclub.com`, and follow the DNS steps.

## Viewing signups

In the dashboard, open D1 → `balance-hockey-signups` → Console and run:

```sql
SELECT * FROM signups ORDER BY created_at DESC;
```

You can also export the results as CSV from there.
