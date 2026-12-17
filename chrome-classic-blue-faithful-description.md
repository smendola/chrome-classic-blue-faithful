Chrome Classic Blue Faithful brings the light-blue look of classic Google Chrome to Firefox. 

With the theme alone, resting unselected tabs blend into the frame. The optional stylesheet below gives horizontal tabs a classic Chrome curve and tighter spacing. Resting unselected tabs and the circle behind `+` share a 50/50 mix of the selected and native unselected tab backgrounds. Where unselected tabs are transparent, the strip or theme image shows through the mix. Classic Blue uses its focused frame color for the unselected half, even when the window loses focus. When the window loses focus, the strip changes to the theme’s unfocused frame color, but the tabs stay at full opacity. The selected tab has a gradient from the address field color to the selected tab color. On hover, the circle matches the selected tab.

The stylesheet also hides the address field and moves the Extensions button to the right in Firefox Taskbar Tabs app windows.

**Focused window** — with the optional tab styles applied:

![Curved tabs against the stronger blue frame of a focused Firefox window](https://raw.githubusercontent.com/smendola/chrome-classic-blue-faithful/main/screenshots/focused.png)

**Unfocused window** — the same tab strip with a lighter frame:

![Curved tabs against the pale blue frame of an unfocused Firefox window](https://raw.githubusercontent.com/smendola/chrome-classic-blue-faithful/main/screenshots/unfocused.png)

**Enable custom stylesheets**

1. Type `about:config` in the Firefox **address bar** and press **`Enter`**. If prompted, click **Accept the Risk and Continue**.
2. Search for `toolkit.legacyUserProfileCustomizations.stylesheets` and set it to `true`. If it already says `true`, leave it as is.

**Open your Firefox profile**

3. In the Firefox window where you use this theme, open `about:support`. Under **Application Basics**, find **Profile Folder** (or **Profile Directory**). Click **Open Folder** on Windows, **Show in Finder** on macOS, or **Open Directory** on Linux.

**Create the stylesheet**

4. Inside the profile folder, create a folder named `chrome` (lowercase), or open it if it already exists. Inside `chrome`, create a plain-text file named `userChrome.css` (capital `C`). The final path is `chrome/userChrome.css`, not `chrome/userChrome.css.txt`.
5. Paste the CSS below into that file. If you previously installed this guide’s CSS, replace that block so its old color overrides no longer apply. Keep any unrelated rules.
6. Save the file, fully quit Firefox, and reopen it with your preferred theme and **Horizontal tabs** selected.

**The CSS**

Copy and paste this into `userChrome.css`


```css
/* --- Taskbar Tab app windows --- */

/* Hide the address field in app windows. */
:root[taskbartab] #urlbar-container {
  display: none !important;
}

/* Remove flexible spacers so they don't compete with the Extensions button's auto margin. */
:root[taskbartab] #nav-bar-customization-target toolbarspring {
  display: none !important;
}

/* Push the Extensions button to the end of the toolbar. */
:root[taskbartab] #unified-extensions-button {
  margin-inline-start: auto !important;
}

/* --- Horizontal tab spacing --- */

/* Set the minimum tab height and vertical margins where Firefox calculates the strip height. */
:root:not([taskbartab], [sidebar-vertical-tabs]) {
  --tab-min-height: 26px !important;
  --tab-margin-block: 6px !important;
}

/* Leave a 2px gap between the window edge and the first tab. */
:root:not([sidebar-vertical-tabs], [taskbartab]) #TabsToolbar
  > .titlebar-spacer[type="pre-tabs"] {
  width: 2px !important;
}

/* Halve the horizontal padding on each side of a tab. */
#tabbrowser-tabs[orient="horizontal"] .tabbrowser-tab {
  padding-inline: calc(var(--tab-margin-overflow-clip) / 2) !important;
}

/* Overlap neighboring tabs so their curved edges nest together. */
#tabbrowser-tabs[orient="horizontal"] .tabbrowser-tab + .tabbrowser-tab {
  margin-inline-start: -8px !important;
}

/* --- Tab shape and content --- */

/* Shape each tab background so its sloped sides flare out at the toolbar. */
#tabbrowser-tabs[orient="horizontal"] .tab-background {
  margin-block-end: 0 !important;
  border-radius: 0 !important;

  /* Fall back to straight slopes if shape() is unavailable. */
  clip-path: polygon(0 100%, 10px 0, calc(100% - 10px) 0, 100% 100%);

  /* Mirrored curves use control points anchored to the tab's origin. */
  clip-path: shape(
    from 0 100%,
    curve to 6px calc(100% - 6px) with 5px 100% from origin,
    line to 8px 7px,
    curve to 16px 0 with 9px 0 from origin,
    hline to calc(100% - 16px),
    curve to calc(100% - 8px) 7px with calc(100% - 9px) 0 from origin,
    line to calc(100% - 6px) calc(100% - 6px),
    curve to 100% 100% with calc(100% - 5px) 100% from origin,
    close
  );
}

/* Lower unpinned tab content and keep the favicon and close button clear of the slopes. */
#tabbrowser-tabs[orient="horizontal"] .tabbrowser-tab:not([pinned]) .tab-content {
  margin-top: 5px;
  padding-inline: calc(var(--tab-padding-inline, 6px) + 10px) !important;
}

/* Remove the selected tab's native border, outline, and shadow for a clean silhouette. */
#tabbrowser-tabs[orient="horizontal"] .tab-background[selected] {
  border: 0 !important;
  outline: 0 !important;
  box-shadow: none !important;
}

/* --- Tab colors and selection states --- */

/* Store the blue texture for unselected tabs on the horizontal strip. */
#tabbrowser-tabs[orient="horizontal"] {
  --inactive-tab-image: url("data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAEAAAACACAIAAAA04/g9AAADpElEQVR4nOycW3YjIQxEYQ77X8tsZXYzX8M4iR/dx46tW01hteP6SPvEgCSQ0APa7fefv2UoapmKVkajl6lofTLB0fhVdo7mXQB59LAlZVWhMFfNzr95hg4rMJrA3CVtysadSeta/7fvfbTt3A3s35FpK2AVmtnkQQDOjZd/NnpYhbYwjeYUEmrxDroIXz2BGP3S6xEm7kIeSiQf6Dc+3Wt1hjPHMYQS13BSuOxCD6dpwYY1beyIwCUWck2T2dE0REFRt1rhen02B/lAr7cGGAd3PnAt7HCCVgnGl1W2YpMnnlyUugnIwzqYe1ZovYFum8p0hf8PoG0N0dxdHqFZR5+AGeG0dWuYEU5DEjAjY+1rOj0DOXEvihpp+gOCue4w3lGuJSC9J5QYYrY9JP1cR2bASoXCE3ev4ZAJIRlZWF+DDUepTxDABjKEqteYUpVwwu6J3etGPXGhwBOEM7IwT9paYZErc/maDdA6rRGaJ45zJZtAlIS7KmHf4l7hjIxI4LUXhZA/mDOPr6iQ2zchjhQjTmU1GU/q0Qq3ZBP6AbsKKQgyxc2rCWS6YMVDkr0VE8fnBEfGCERbnwQ92UBA8H5+9Ptjxr/4tvVjMc4rcPwUEBywUW8Ti2FxzBopqygKTeAuRrZqlqCbJVgEc0+sOmw6YhoxyhNxEkDY63LUiU4qFLrqcW4UvQ1QF51N1YNwKBHbna9ZcXrtD9gTmpxViRhfkpFQgVUBbBZMB/5hb3AkrLAzFZrj62hKaYUiciciZMyJEUv7P6Us1WiZdYoKsbGdzU+oIARpJWF5mhzRgBWYdMREo9Fsxek6wQ/kqk7HuelXH4KgArtWIGEgVF4gGn0L8GzsP6Ep2QAjAxJKVDlLhxsvodNI61lRE6FzcGR4Xpkc5uHZVYO6+BvvZFQgugKSDtnPB8Lg5lhXD9APXbvEKuQHODUC0ejM328AApivzNnHlsJpWI5EzXl12qzX7gVu1lNQZWz6Jh/q0FePEDRHjF5BwXhfORuJjMVdaMSktaJvZvfnr8zxWBTWhZxLoJh79BbAEd6ceHU/IYZjymG5elzVHdR5O7uhdCbfjgVV6Eva99XjezCG0wL8JiNlZHECQlFrSSgCcu2yS2WVVG9waKe+CNgGhOnc7S5Utcqc2ZGBtoIjEyVGNsCRqhb5AhkZWd/4rfglrOV46cqZNYuD7UldaFZttDJPHG/bi/SLaxi2WKjgqpMIdEa2+3DaXVZx4z8AAAD//+/nVxYAAAAGSURBVAMA5KokBboScJ4AAAAASUVORK5CYII=");
}

/* Replace the texture with a subtle gradient when the window loses focus. */
:root:-moz-window-inactive #tabbrowser-tabs[orient="horizontal"] {
  --inactive-tab-image: linear-gradient(#a4c9f5, #99bfe8);
}

/* Tile the texture or gradient across unselected tabs when a theme is active. */
:root[lwtheme] #tabbrowser-tabs[orient="horizontal"]
  .tabbrowser-tab:not([selected])
  .tab-background {
  background: #a4c9f5 var(--inactive-tab-image) repeat-x top !important;
}

/* Use a lighter, solid blue to highlight an unselected tab on hover. */
:root[lwtheme] #tabbrowser-tabs[orient="horizontal"]
  .tabbrowser-tab:not([selected]):hover
  .tab-background {
  background-color: #b6d3f5 !important;
  background-image: none !important;
}

/* Distinguish other tabs in a multi-selection from the active tab. */
:root[lwtheme] #tabbrowser-tabs[orient="horizontal"]
  .tabbrowser-tab[multiselected]:not([selected])
  .tab-background {
  background: #c6dbf6 !important;
}

/* Fade the selected tab into the toolbar color at its lower edge. */
:root[lwtheme] #tabbrowser-tabs[orient="horizontal"] .tab-background[selected] {
  background: linear-gradient(#fcfeff, var(--toolbar-background-color)) !important;
}

/* --- New tab button --- */

/* Draw a blue circle around the native plus without resizing the button's click target. */
:root[lwtheme]:not([sidebar-vertical-tabs])
  #TabsToolbar
  :is(#tabs-newtab-button, #new-tab-button)
  > .toolbarbutton-icon {
  box-sizing: border-box !important;
  width: 26px !important;
  height: 26px !important;
  translate: 0 2px;
  padding: 6.5px !important;
  border-radius: 50% !important;
  background-color: #a4c9f5 !important;
  fill: #799ab9 !important;
}

/* Lighten the circle and darken the plus on hover. */
:root[lwtheme]:not([sidebar-vertical-tabs])
  #TabsToolbar
  :is(#tabs-newtab-button, #new-tab-button):hover
  > .toolbarbutton-icon {
  background-color: #b6d3f5 !important;
  fill: #526f8e !important;
}

/* Darken the circle while the button is pressed. */
:root[lwtheme]:not([sidebar-vertical-tabs])
  #TabsToolbar
  :is(#tabs-newtab-button, #new-tab-button):active
  > .toolbarbutton-icon {
  background-color: #94bae6 !important;
}

/* --- Navigation toolbar --- */

/* Remove the hairline between the horizontal tab strip and the navigation toolbar. */
:root:not([sidebar-vertical-tabs], [taskbartab]) #nav-bar {
  border-top-style: none !important;
}
```
