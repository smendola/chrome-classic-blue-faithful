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
/* Agent sessions:
   OC:x13-cachy:sal:ses_e05098352ffeP8cB22o6fyysHb Created
*/
/* Hide the address field in Firefox Taskbar Tabs app windows only. */
:root[taskbartab] #urlbar-container {
  display: none !important;
}

/* Place Extensions at the right end of the app window toolbar. */
:root[taskbartab] #nav-bar-customization-target toolbarspring {
  display: none !important;
}

:root[taskbartab] #unified-extensions-button {
  margin-inline-start: auto !important;
}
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

/* Keep the selected tab's frame from showing through the curved clip. */
#tabbrowser-tabs[orient="horizontal"] .tab-background[selected] {
border: 0 !important;
outline: 0 !important;
box-shadow: none !important;
}

/* Keep the favicon and close button clear of the 10px sloped edges. */
#tabbrowser-tabs[orient="horizontal"] .tabbrowser-tab:not([pinned]) .tab-content {
margin-top: 5px;
padding-inline: calc(var(--tab-padding-inline, 6px) + 10px) !important;
}

/* A transparent native tab lets the actual strip show through the mix. */
:root:not([sidebar-vertical-tabs]) #TabsToolbar {
  --resting-tab-base: var(--tab-background-color, transparent);
  --resting-tab-fill: color-mix(in srgb, var(--tab-background-color-selected) 50%, var(--resting-tab-base));
}

/* Classic Blue keeps its stronger tab color when the frame loses focus. */
@media -moz-pref("extensions.activeThemeID", "{753f4f67-24a4-4e3e-95f9-650d44645f55}") {
  :root:not([sidebar-vertical-tabs]) #TabsToolbar {
    --resting-tab-base: var(--toolbox-background-color, transparent);
  }
}

#tabbrowser-tabs[orient="horizontal"] .tabbrowser-tab:not(:hover, [selected], [multiselected]) .tab-background {
  background-color: var(--resting-tab-fill) !important;
}

:root:not([sidebar-vertical-tabs]):-moz-window-inactive #TabsToolbar {
  --inactive-titlebar-opacity: 1;
}

/* Highlight the selected tab against the unfocused frame, down to the toolbar. */
@media not (forced-colors: active) {
  :root:-moz-window-inactive #tabbrowser-tabs[orient="horizontal"] .tab-background[selected],
  :root:not([sidebar-vertical-tabs]):-moz-window-inactive #TabsToolbar :is(#tabs-newtab-button, #new-tab-button):hover:not(:active) > .toolbarbutton-icon {
    background-image: linear-gradient(var(--toolbar-field-background-color), var(--tab-background-color-selected)) !important;
  }
}

/* Keep the native plus and click target; round the icon background. */
:root:not([sidebar-vertical-tabs]) #TabsToolbar :is(#tabs-newtab-button, #new-tab-button) > .toolbarbutton-icon {
box-sizing: border-box !important;
width: 26px !important;
height: 26px !important;
translate: 0 2px;
padding: 6.5px !important;
border-radius: 50% !important;
}

/* Use the midpoint at rest and the selected tab color on hover. */
:root:not([sidebar-vertical-tabs]) #TabsToolbar :is(#tabs-newtab-button, #new-tab-button):not(:hover, :active) > .toolbarbutton-icon {
  background-color: var(--resting-tab-fill) !important;
}

:root:not([sidebar-vertical-tabs]) #TabsToolbar :is(#tabs-newtab-button, #new-tab-button):hover:not(:active) > .toolbarbutton-icon {
  background-color: var(--tab-background-color-selected) !important;
}

/* Remove the navigation toolbar's hairline where it meets the horizontal tabs. */
:root:not([sidebar-vertical-tabs], [taskbartab]) #nav-bar {
  border-top-style: none !important;
}
```
