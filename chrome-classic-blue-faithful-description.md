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

4. Inside the profile folder, create a folder named `chrome` (lowercase), or open it if it already exists. Into this folder, save a copy of [`userChrome.css`](https://prod.outgoing.prod.webservices.mozgcp.net/v1/642987608dd8a39763ab6050525fd8b6a159ac2da9d007b4372dfc5379119a8c/https%3A//raw.githubusercontent.com/smendola/chrome-classic-blue-faithful/refs/heads/main/userChrome.css)
5. Fully quit Firefox, and reopen it with your preferred theme and **Horizontal tabs** selected.

