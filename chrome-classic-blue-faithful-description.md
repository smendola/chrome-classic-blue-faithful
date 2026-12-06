Chrome Classic Blue Faithful brings the light-blue look of classic Google Chrome to Firefox. 

The theme has the colors and gradients of Chrome Classic Blue, but you can take it further. You can reshape the tabs to look more like Chrome, as well, with the procedure and custom CSS below.  Firefox themes do not allow this level of control, unfortunately; extra fiddling is required, as follows.

In fact, you might like to do this *independently* of the theme; whichever theme you settle on, can have "normal" looking tabs instead of the Firefox oval buttons.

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
5. Paste the CSS below into that file. If you already have a `userChrome.css`, append this CSS to it rather than replacing your existing rules. The tab textures are embedded; no separate image files are needed.
6. Save the file, fully quit Firefox, and reopen it with **Chrome Classic Blue Faithful** enabled and **Horizontal tabs** selected.

**The CSS**

Copy and paste this into `userChrome.css`


```css
/* Firefox calculates the horizontal strip's minimum height on the root. */
:root:not([taskbartab], [sidebar-vertical-tabs]) {
  --tab-min-height: 26px !important;
  --tab-margin-block: 6px !important;
}

/* Leave a narrow gutter between the window edge and the first tab. */
:root:not([sidebar-vertical-tabs], [taskbartab]) #TabsToolbar > .titlebar-spacer[type="pre-tabs"] {
  width: 2px !important;
}

/* Halve the gutter between adjacent horizontal tab backgrounds. */
#tabbrowser-tabs[orient="horizontal"] .tabbrowser-tab {
  padding-inline: calc(var(--tab-margin-overflow-clip) / 2) !important;
}

/* Nest adjacent shoulders without narrowing their curves. */
#tabbrowser-tabs[orient="horizontal"] .tabbrowser-tab + .tabbrowser-tab {
  margin-inline-start: -8px !important;
}

/* Shape the horizontal tabs without repainting the themed toolbars. */
#tabbrowser-tabs[orient="horizontal"] .tab-background {
  margin-block-end: 0 !important;
  border-radius: 0 !important;
  clip-path: polygon(0 100%, 10px 0, calc(100% - 10px) 0, 100% 100%);
  /* Mirrored curves use control points anchored to the tab's origin. */
  clip-path: shape(from 0 100%,
    curve to 6px calc(100% - 6px) with 5px 100% from origin,
    line to 8px 7px,
    curve to 16px 0 with 9px 0 from origin,
    hline to calc(100% - 16px),
    curve to calc(100% - 8px) 7px with calc(100% - 9px) 0 from origin,
    line to calc(100% - 6px) calc(100% - 6px),
    curve to 100% 100% with calc(100% - 5px) 100% from origin,
    close);
}

/* Keep the favicon and close button clear of the 10px sloped edges. */
#tabbrowser-tabs[orient="horizontal"] .tabbrowser-tab:not([pinned]) .tab-content {
  margin-top: 8px;
  padding-inline: calc(var(--tab-padding-inline, 6px) + 10px) !important;
}

#tabbrowser-tabs[orient="horizontal"] .tab-background[selected] {
  border: 0 !important;
  outline: 0 !important;
  box-shadow: none !important;
}

/* Apply the inactive texture to tabs only; the theme owns the window frame. */
#tabbrowser-tabs[orient="horizontal"] {
  --inactive-tab-image: url("data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAEAAAACACAIAAAA04/g9AAADpElEQVR4nOycW3YjIQxEYQ77X8tsZXYzX8M4iR/dx46tW01hteP6SPvEgCSQ0APa7fefv2UoapmKVkajl6lofTLB0fhVdo7mXQB59LAlZVWhMFfNzr95hg4rMJrA3CVtysadSeta/7fvfbTt3A3s35FpK2AVmtnkQQDOjZd/NnpYhbYwjeYUEmrxDroIXz2BGP3S6xEm7kIeSiQf6Dc+3Wt1hjPHMYQS13BSuOxCD6dpwYY1beyIwCUWck2T2dE0REFRt1rhen02B/lAr7cGGAd3PnAt7HCCVgnGl1W2YpMnnlyUugnIwzqYe1ZovYFum8p0hf8PoG0N0dxdHqFZR5+AGeG0dWuYEU5DEjAjY+1rOj0DOXEvihpp+gOCue4w3lGuJSC9J5QYYrY9JP1cR2bASoXCE3ev4ZAJIRlZWF+DDUepTxDABjKEqteYUpVwwu6J3etGPXGhwBOEM7IwT9paYZErc/maDdA6rRGaJ45zJZtAlIS7KmHf4l7hjIxI4LUXhZA/mDOPr6iQ2zchjhQjTmU1GU/q0Qq3ZBP6AbsKKQgyxc2rCWS6YMVDkr0VE8fnBEfGCERbnwQ92UBA8H5+9Ptjxr/4tvVjMc4rcPwUEBywUW8Ti2FxzBopqygKTeAuRrZqlqCbJVgEc0+sOmw6YhoxyhNxEkDY63LUiU4qFLrqcW4UvQ1QF51N1YNwKBHbna9ZcXrtD9gTmpxViRhfkpFQgVUBbBZMB/5hb3AkrLAzFZrj62hKaYUiciciZMyJEUv7P6Us1WiZdYoKsbGdzU+oIARpJWF5mhzRgBWYdMREo9Fsxek6wQ/kqk7HuelXH4KgArtWIGEgVF4gGn0L8GzsP6Ep2QAjAxJKVDlLhxsvodNI61lRE6FzcGR4Xpkc5uHZVYO6+BvvZFQgugKSDtnPB8Lg5lhXD9APXbvEKuQHODUC0ejM328AApivzNnHlsJpWI5EzXl12qzX7gVu1lNQZWz6Jh/q0FePEDRHjF5BwXhfORuJjMVdaMSktaJvZvfnr8zxWBTWhZxLoJh79BbAEd6ceHU/IYZjymG5elzVHdR5O7uhdCbfjgVV6Eva99XjezCG0wL8JiNlZHECQlFrSSgCcu2yS2WVVG9waKe+CNgGhOnc7S5Utcqc2ZGBtoIjEyVGNsCRqhb5AhkZWd/4rfglrOV46cqZNYuD7UldaFZttDJPHG/bi/SLaxi2WKjgqpMIdEa2+3DaXVZx4z8AAAD//+/nVxYAAAAGSURBVAMA5KokBboScJ4AAAAASUVORK5CYII=");
}

:root:-moz-window-inactive #tabbrowser-tabs[orient="horizontal"] {
  --inactive-tab-image: linear-gradient(#a4c9f5, #99bfe8);
}

:root[lwtheme] #tabbrowser-tabs[orient="horizontal"] .tabbrowser-tab:not([selected]) .tab-background {
  background: #a4c9f5 var(--inactive-tab-image) repeat-x top !important;
}

:root[lwtheme] #tabbrowser-tabs[orient="horizontal"] .tabbrowser-tab:not([selected]):hover .tab-background {
  background-color: #b6d3f5 !important;
  background-image: none !important;
}

:root[lwtheme] #tabbrowser-tabs[orient="horizontal"] .tabbrowser-tab[multiselected]:not([selected]) .tab-background {
  background: #c6dbf6 !important;
}

/* Remove the navigation toolbar's hairline where it meets the horizontal tabs. */
:root:not([sidebar-vertical-tabs], [taskbartab]) #nav-bar {
  border-top-style: none !important;
}

/* Meet the native toolbar color at the lower edge of the selected tab. */
:root[lwtheme] #tabbrowser-tabs[orient="horizontal"] .tab-background[selected] {
  background: linear-gradient(#fcfeff, var(--toolbar-background-color)) !important;
}

/* Keep the native plus and click target; paint the circle on the icon. */
:root[lwtheme]:not([sidebar-vertical-tabs]) #TabsToolbar :is(#tabs-newtab-button, #new-tab-button) > .toolbarbutton-icon {
  box-sizing: border-box !important;
  width: 26px !important;
  height: 26px !important;
  translate: 0 2px;
  padding: 6.5px !important;
  border-radius: 50% !important;
  background-color: #a4c9f5 !important;
  fill: #799ab9 !important;
}

:root[lwtheme]:not([sidebar-vertical-tabs]) #TabsToolbar :is(#tabs-newtab-button, #new-tab-button):hover > .toolbarbutton-icon {
  background-color: #b6d3f5 !important;
  fill: #526f8e !important;
}

:root[lwtheme]:not([sidebar-vertical-tabs]) #TabsToolbar :is(#tabs-newtab-button, #new-tab-button):active > .toolbarbutton-icon {
  background-color: #94bae6 !important;
}
```
