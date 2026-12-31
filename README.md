# Totalis Docs

Documentation for the Totalis Parlay RFQ API, built with [Mintlify](https://mintlify.com).

## Development

Install the [Mintlify CLI](https://www.npmjs.com/package/mint) to preview your documentation changes locally. To install, use the following command:

```
npm i -g mint
```

Run the following command at the root of your documentation, where your `docs.json` is located:

```
mint dev
```

View your local preview at `http://localhost:3000`.

## Hyperliquid API reference

The Hyperliquid API reference is generated. Regenerate it from a hip4-backend checkout on current `main`:

```
python3 scripts/hyperliquid_openapi.py --backend ../hip4-backend
python3 scripts/hyperliquid_errors.py --registry ../hip4-backend/protocol/jsonschema/error.schema.json
```

`scripts/hyperliquid_openapi.py` writes `hyperliquid/openapi.json` and the Hyperliquid API reference tab in
`docs.json`. Its `PAGES` table groups operations by resource and titles each page verb + resource.
`LEADS` puts the hand-written
WebSocket channel pages ahead of Open stream. A route the spec has and `PAGES` does not place stops the
script. Edit the tables at the top of the script, not the generated files.

`--check` on either script fails when the committed files are stale. `scripts/hyperliquid_openapi.py` also stops
on a schema title used twice, since generated clients name models by title and drop the clash.

## CLI command reference

The pages under `hyperliquid/cli/reference/` are generated from the totalis CLI's command definitions in
hip4-backend (`clients/cli`, `npm run docs` there). Copy them in from a hip4-backend checkout on current `main`:

```
python3 scripts/hyperliquid_cli.py --backend ../hip4-backend
```

It writes the pages and the CLI group's "Command reference" in `docs.json`; `--check` fails when either is stale.
The hand-written CLI pages (`hyperliquid/cli/*.mdx`) are listed in its `HAND_WRITTEN` table. Edit those pages, not
the generated ones.

## Publishing changes

Install our GitHub app from your [dashboard](https://dashboard.mintlify.com/settings/organization/github-app) to propagate changes from your repo to your deployment. Changes are deployed to production automatically after pushing to the default branch.

## Need help?

### Troubleshooting

- If your dev environment isn't running: Run `mint update` to ensure you have the most recent version of the CLI.
- If a page loads as a 404: Make sure you are running in a folder with a valid `docs.json`.

### Resources
- [Mintlify documentation](https://mintlify.com/docs)
