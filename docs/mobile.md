<img src="../brand/ccn-brand-stacked.png" alt="Computational Classnotes" width="180">

# Geometric Phase Lab · on every device

*Build 2026.11.30 · updated 30 November 2026*

## 1. The decision: one installable web app, no store builds

*It is the standing decision for every CCN app: GitHub ccn-hoshino-and-colleagues, `common/app-delivery.md`.*

1.1. The Lab is a progressive web app at **https://lossofgenerality.github.io/geometric-phase/lab/**. The same page installs on iPhones, iPads, Android phones and tablets, Windows, macOS, Linux and ChromeOS, with its own icon and its own window. Its demonstrations work offline.

1.2. No separate store builds are made: the Wolfram cells already run in the Wolfram Cloud, so a native build would only wrap the same page, and every store adds a review, signing keys and a release to keep in step. A store build is made only at the owner's word.

1.3. The home page (https://lossofgenerality.github.io/geometric-phase/) is installable too, as *Geometric phase*, with the Lab and the robots one tap away. *Geometric phases in motion* (`docs/`, the 3D animations of the robots) is a plain page and is not installed.

1.4. **Every page has an orange Update button**: the home page and the Lab beside **Install**, the animations page on its own. All three pages carry one build number, shown beside the button or at the foot of the page.

## 2. Installing

Press **Install** at the top of the Lab. Where the browser offers its own install prompt (Chrome and Edge on computers and Android), it opens; elsewhere the Lab shows the steps for the device:

| Device | How |
|---|---|
| iPhone, iPad (Safari) | Tap **Share**, then **Add to Home Screen**, then **Add**. |
| Android (Chrome) | **Install** at the top of the Lab, or **⋮ → Install app** (on some phones, *Add to Home screen*). |
| Android (Samsung Internet) | **≡ → Add page to → Home screen**. |
| Windows, macOS, Linux, ChromeOS (Chrome, Edge) | **Install** at the top of the Lab, or the install icon at the right of the address bar. |
| macOS (Safari 17 and later) | **File → Add to Dock**. |

Once installed, the button reads **Installed**.

## 3. Updating

3.1. **Update**, at the top of the Lab, is always there. It fetches the newest release and reinstalls the Lab inside itself, without uninstalling. Beside it the Lab shows its build and the time it was updated.

3.2. What it keeps: your **CCN Key** (if you ticked *remember on this device*) and anything else the Lab stores on the device. Only the Lab's own files are replaced; the installed icon stays.

3.3. Offline, it changes nothing and says *No connection: the Lab was not changed*. While a Wolfram cell is running, it asks you to let the cell finish first.

3.4. The Lab also looks for a new release by itself whenever it is opened or brought back to the screen, and every half hour. When one is found the button turns orange and reads **Update now**; the Lab never reloads by itself.

## 4. On a phone

![Choosing a gait on a phone](../lab/screenshots/narrow-gait.png)

4.1. The sections are a row at the top: swipe it sideways. Each section has its demonstration (drag the 3D ones to turn them, pinch to zoom), then its Wolfram cell, with a row of buttons that insert the paper's symbols.

4.2. **Run** sends the cell to the CCN Cloud: inside claude.ai through your own connector, here through the Lab's kernel once the CCN Key is entered under **Connect**. Without a key, the demonstrations work and **Copy** puts the cell on the clipboard for Mathematica.

| | |
|---|---|
| ![Turning without pushing, on a phone](../lab/screenshots/narrow-cat.png) | ![Foucault's pendulum on an iPad](../lab/screenshots/ipad-foucault.png) |

![Bundles and connections on a computer](../lab/screenshots/wide-bundle.png)

## 5. Tested

Online: a new release arrives through **Update**, the address bar is left clean, and the CCN Key is kept. Offline: the Lab opens from its own cache with its 3D demonstrations, and **Update** changes nothing.

---
© Computational Classnotes · CC BY-NC-SA 4.0
