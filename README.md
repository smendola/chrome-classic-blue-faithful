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

## Publish a new version

1. Update `theme/manifest.json` to a new version, retaining the add-on ID. Adjust `amo-metadata.json` if necessary.
2. Make the Mozilla Add-ons API issuer and secret available as `WEB_EXT_API_KEY` and `WEB_EXT_API_SECRET` in your environment. Keep credentials outside the repository.
3. Run `scripts/publish.sh`. This requires Node.js and `npx`. It validates the theme and submits **only `theme/`** to Mozilla’s listed channel. If approval takes longer than the CLI waits, check the version in the Mozilla Developer Hub before retrying.
4. After approval, run the packaging command above with the signed XPI.

## License

The author’s contributions are offered under [CC0 1.0](theme/LICENSE.txt). Mozilla’s theme listing uses CC BY 4.0 with CC0 offered separately. Third-party rights and trademarks are excluded; the tab texture embedded in the optional CSS comes from the Chrome Web Store’s *Classic blue theme* (`gapfoeoijjkibljnhednndeabimdilek`).
