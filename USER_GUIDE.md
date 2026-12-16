# GabrielFPV DJI Deal Advisor – User Guide

Version 2.4.0 · Updated 2026-12-16

## What it is

The DJI Deal Advisor helps you judge DJI drone deals in Quezon City. It shows which listings are worth buying to fly, and which are worth taking apart for parts. It also tracks your money in a simple ledger.

It runs on your Android phone, in any web browser, and on your Windows PC. Cloud sync keeps them all the same.

## What you need

**On your phone**
- An Android phone (Android 8 or newer)
- Internet to download the app the first time

**On your PC** (only for the Facebook Marketplace scan)
- A Windows 11 PC
- The files in the `desktop` folder, plus `www/index.html`

Screenshot reading (OCR) and cloud sync need internet.

## Getting started on your phone

1. Scan the QR code on the printed card with your phone camera.
   You can also open this link on your phone:
   `github.com/gnotesamsung7-hue/dji-deal-advisor/releases/latest/download/dji-deal-advisor.apk`
2. The file `dji-deal-advisor.apk` downloads. An APK is an Android app file.
3. Tap the downloaded file.
4. If your phone asks, allow installs from your browser. Then go back and tap **Install**.
5. If Play Protect warns you, tap **More details**, then **Install anyway**. This shows because the app is not from the Play Store.
6. Open **DJI Deal Advisor**. The boot screen runs. Tap to skip it.

## Open the web version

Open this link in any browser, on a PC or a phone:
`gnotesamsung7-hue.github.io/dji-deal-advisor`

It works like the phone app. To scan Facebook Marketplace, you still need the PC program.

## Getting started on your PC

1. Open the `desktop` folder.
2. Double-click **dji_advisor_desktop.py**.
3. The app opens on **1 Deal Queue**.

## How to use it

### Send a Facebook listing to the app (phone)

1. Open a DJI listing in Facebook Marketplace or Carousell.
2. Tap **Share**, then the share-to-other-apps option.
3. Tap **DJI Deal Advisor**.
4. The app opens. The listing appears in the **Quick-paste** table with its model.
5. Tap **Analyze Now →** to check it, or **+ Queue** to save it for later.

You can also copy a link and paste it into the **Quick-paste** box. Then tap **Extract items**.

### Read a listing with the camera

1. Go to **1 Deal Queue**.
2. Tap **Camera**. The first time, allow camera access.
3. Point the camera at the listing on another phone or a PC screen.
4. Fill the frame with the title and price. Hold still.
5. Tap **Snap & read**. Wait a few seconds.
6. A **Read from photo** box shows the model, price and warnings.
7. Tap **Analyze Now →** to check the deal in **2 Pre-Buy**. Or tap **+ Queue** to save it.

Check the price and model before you trust the verdict. The reader can make mistakes.

### Read a price from a screenshot

1. Take a screenshot of the listing.
2. Tap **Upload screenshot** and pick the screenshot.
3. Wait a few seconds. The price appears in the table.

On a PC, you can also press **Ctrl+V** after copying a screenshot.

If you are offline, the screenshot reader cannot load. Type the price by hand.

### Load deals from the PC scan

1. On your PC, click **Run marketplace scan**. A browser window opens.
2. When it finishes, click **Load latest from app folder**.
3. To use the same deals on your phone, send `dji_marketplace_deals.json` to your phone.
4. On your phone, tap **Choose File** and pick that file.

No scan yet? Tap **Load QC sample deals** to try the app.

### Find a deal

1. Type in **Search title / model**, or pick a verdict from the list.
2. Tick **Salvage / parts only** to see parts-out targets.
3. Tap **Analyze Now →** next to a deal you like.

### Check a drone before you buy

1. Go to **2 Pre-Buy**.
2. Pick the **Model** and the **Kit** (what comes with the drone). See **Pick the right kit** below.
3. Type the **Asking price**, the **Repair / consumables** cost, and the **Battery cycle count**.
4. Pick the **DJI binding** and **Condition**.
5. Tap **Analyze**. A verdict appears.
6. Tap **Copy script** to get a message for the seller in Taglish.
7. Tap **Open FB** to go back to the listing.

If the verdict says **PASS - BOUND / LOCKED**, do not pay. Ask the seller to unbind the drone first.

### Pick the right kit

Pick the kit that matches what the seller is giving you. The price check compares the asking price with that same kit.

- **Drone only**: no battery, no controller.
- **Drone + 1 battery**: no controller.
- **Drone + controller**: no battery.
- **Standard**: drone, its usual controller and 1 battery.
- **Drone + screen controller**: comes with a DJI RC or RC 2 (the controller with its own screen).
- **Fly More Combo**: controller, 3 batteries, charging hub and bag.
- **Fly More Combo with screen controller**: the same, with a DJI RC or RC 2.
- **FPV combo**: goggles and motion controller, 1 battery. For Neo, Neo 2 and Avata.
- **FPV Fly More**: goggles, motion controller, 3 batteries and hub.

Under the list you see how the kit value is made. Example: "Kit value PHP 21,500 = drone PHP 19,700 + controller PHP 0 + batteries PHP 1,800."

Kits that don't exist for a model are greyed out. For example, goggles kits are greyed out for the Mini 4 Pro.

When you share or photograph a listing, the app guesses the kit from words like "Fly More", "RC 2", "drone only" or "goggles". Check it before you trust the verdict.

### Prepare a sale

1. Go to **3 Pre-Sell**.
2. Pick **RTF unit** or **Harvested parts**.
3. Pick **Fast Cash Turn** to sell quickly, or **Max Margin** to earn more.
4. Type your cost and the market value.
5. Tap **Calculate**. You see a list price, a walk-away floor, and your profit.
6. Tap **Copy listing** and paste it into Facebook or Carousell.

### Track your money

1. Go to **4 Ledger**.
2. Tap **+ Add entry** to add a drone or parts you bought.
3. Tap the **ACTIVE** or **SOLD** button in a row to change it.
4. Tap **Export CSV** to save the ledger as a spreadsheet file.

The four boxes at the top show your money in stock, your profit so far, your average margin, and your stock value.

### See how your business is doing

1. Go to **5 Dashboard**.
2. The top boxes show your realized profit, units sold, average profit per unit and average days to sell.
3. **Realized profit by month** shows profit for each of the last 12 months. A red bar is a month with a loss.
4. **Profit by deal type** compares RTF FLIP with PARTS-OUT.
5. **Profit by model** shows which drones earn you the most.
6. **Unsold stock: days held** shows how long each unsold item has been waiting. Items past the 30-day line have a **!** in front. Think about lowering their price.
7. Use the two lists at the top to pick a period (for example **Last 90 days**) or one deal type.

A sale counts on the day you tap **ACTIVE** to change it to **SOLD** in **4 Ledger**. Sales marked before version 2.4.0 count on the day you added them.

### Check the meetup

1. Tap **15-Pt Checklist** before you meet the seller.
2. Tick each item as you check it. Your ticks are saved.
3. When all 15 are ticked, the drone is ready to pay for.

### Save a backup

1. Tap **Backup**.
2. On your phone, the file goes to **Downloads/GabrielFPV**.
3. On your PC, the file goes to the app folder.

### Keep your phone and PC the same (cloud sync)

First, set up Firebase once. See **Set up cloud sync** below.

1. Tap **Sync: Off**.
2. Paste your **Database URL** and **Web API key**.
3. Type your email and password.
4. On the first device, tap **Create account**. On every other device, tap **Sign in**.
5. The button changes to **Sync: On**.

After that, changes copy to your other devices by themselves. Deals, the ledger and the checklist all sync.

- **Sync: Offline** means you have no internet. Your changes upload when you are back online.
- **Sync: Error** means something is wrong. Tap it to read the message.
- To stop syncing on a device, tap **Sync: On**, then **Sign out**. Your data stays on that device.

### Share the app

1. Tap **Share app**. A QR code appears.
2. Let another phone scan it, or tap **Copy link** and send it.
3. The web version link is under the QR code.

To print a QR card, open `www/qr-card.html` on your PC and click **Print card**.

### Change how it looks and sounds

- Pick a theme from the **Theme** list: **OSD Dark**, **Daylight**, **Amber CRT**, **Phosphor Green** or **Midnight Purple**.
- Tap **Sound: On** to mute the beeps. Use the slider for volume.
- Pick **FX: Lite** or **FX: Off** for a plainer, faster screen.

## Set up cloud sync

Do this once. It takes about 10 minutes on your PC.

1. Open **console.firebase.google.com** and sign in with your Google account.
2. Click **Create a project**. Name it `gabrielfpv-deals`. Turn off Google Analytics. Click **Create project**.
3. In the left menu, open **Build → Authentication**. Click **Get started**.
4. Click **Email/Password**. Turn on the first switch. Click **Save**.
5. In the left menu, open **Build → Realtime Database**. Click **Create Database**.
6. Pick **Singapore (asia-southeast1)**. Choose **Start in locked mode**. Click **Enable**.
7. Copy the link at the top of the **Data** tab. This is your **Database URL**.
8. Open the **Rules** tab. Delete everything. Paste the text from `firebase-rules.json` in the repo. Click **Publish**.
9. Click the gear icon, then **Project settings**. Copy the **Web API key**.
   If it is empty, add a web app first: click the **</>** icon, name it `deal-advisor`, and click **Register app**.
10. Save the Database URL, Web API key, email and password in `Documents\Secrets\dji-deal-advisor\secrets.txt`. Copy the folder to your USB backup.
11. Open the app and follow **Keep your phone and PC the same**.
12. After your account works, go back to **Authentication → Settings → User actions**. Turn off **Enable create (sign-up)**. Then nobody else can make an account in your project.

## Tips

- Back up after every busy day.
- Turn on cloud sync so your phone and PC keep the same ledger.
- The market prices behind the verdicts were checked in December 2026. Prices drop over time, so check them every month.
- Over 150 battery cycles lowers the resale estimate.
- To update the app, scan the QR code again and install. Your data stays.

## If something goes wrong

- If the app will not install, allow installs from your browser in your phone settings, then try again.
- If your phone says the app "conflicts" with another, uninstall the old copy first. Back up before you uninstall, because uninstalling deletes the app's data.
- If **Choose File** shows nothing, pick **Files** or **Downloads** in the menu that opens.
- If the screenshot reader says OCR is unavailable, you are offline. Type the price by hand.
- If a backup does not appear, open your phone's **Files** app and look in **Downloads**, then **GabrielFPV**.
- If **Open FB** does nothing, install the Facebook app or a browser.
- If you see "Storage is full", tap **Backup** and then remove old ledger entries.
- If **Camera** says it is blocked, allow camera access for the app in your phone settings. In a browser, tap the lock icon next to the address.
- If the camera reads the wrong price, move closer, hold still, and try again. Or type the price in **2 Pre-Buy**.
- If sync says "Wrong email or password", check them in your Secrets file.
- If sync says "Firebase refused", paste the rules from `firebase-rules.json` again and click **Publish**.
- If sync says "The Web API key is wrong", copy it again from **Project settings**.
- If there is no sound, tap the screen once, then check **Sound** is on and the volume is up.
- If the PC scan finds no listings, Facebook may have changed its page. Load a saved file instead.

## Version

App version 2.4.0 · Released 2026-12-16
