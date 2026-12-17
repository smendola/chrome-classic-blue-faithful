# Chrome Classic Blue Faithful

A Firefox desktop theme inspired by classic Chrome. The add-on sets the color palette. The optional `userChrome.css` adds curved horizontal tabs, tighter spacing, and a circular new-tab button.

**[Install the tab styles: instructions and copy-ready CSS](chrome-classic-blue-faithful-description.md)**

### Focused window
![Focused Firefox window showing the classic blue tab strip](screenshots/focused.png)

### Unfocused window
![Unfocused Firefox window showing the lighter tab strip](screenshots/unfocused.png)

The screenshots show the author’s customized Firefox profile, including the companion tab styles. Installing the XPI alone changes colors, not tab shapes.

## Package

Run `python3 scripts/package.py`. In `dist/` it writes an unsigned theme XPI and a distribution ZIP containing the XPI, a ready-to-use `chrome/userChrome.css`, and the installation guide. The stylesheet is extracted from the guide so the two copies agree.

To bundle a **signed** XPI instead, run `python3 scripts/package.py --signed-xpi /path/to/signed.xpi`. Use the Mozilla-signed version for permanent installation in standard Firefox.

## Update the store description

Edit `chrome-classic-blue-faithful-description.md`. Run `python3 scripts/listing.py` to preview `dist/amo-metadata.json`. The listing includes the guide and CSS, converts screenshots to links, and appends the license notice from `amo-metadata.json`.

With the [Mozilla API credentials](https://addons.mozilla.org/en-US/developers/addon/api/key/) below exported or in the ignored `.env` file, run `./scripts/publish.sh --description-only`. This updates the English description without uploading a new version. Full releases use the same generated metadata.

## Publish a new version

1. Update `theme/manifest.json` to a new version, retaining the add-on ID. Adjust `amo-metadata.json` if necessary.
2. Make the Mozilla Add-ons API issuer and secret available as `WEB_EXT_API_KEY` and `WEB_EXT_API_SECRET` in your environment. Keep credentials outside the repository.
3. Run `./scripts/publish.sh`. It loads `.env`, validates the theme, submits **only `theme/`** to Mozilla’s listed channel, then updates the store description from the Markdown guide after signing succeeds. This requires Python 3, Node.js and `npx`. If signing times out, check the version in the Mozilla Developer Hub before retrying. If only the description update fails, retry with `./scripts/publish.sh --description-only`.
4. After approval, run the packaging command above with the signed XPI.

## License

The author’s contributions are offered under [CC0 1.0](theme/LICENSE.txt). Mozilla’s theme listing uses CC BY 4.0 with CC0 offered separately. Third-party rights and trademarks are excluded.
