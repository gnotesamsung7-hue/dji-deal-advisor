# GabrielFPV DJI Deal Advisor – User Guide

Version 2.7.0 · Updated 2026-12-17

## What it is

The DJI Deal Advisor helps you judge DJI drone deals in Quezon City. It shows which listings are worth buying to fly, and which are worth taking apart for parts. It also tracks your money in a simple ledger.

It runs on your Android phone, in any web browser, and on your Windows PC. Cloud sync keeps them all the same.

## What you need

**On your phone**
- An Android phone (Android 8 or newer)
- Internet to download the app the first time

**On your PC** (needed for the Facebook Marketplace scan)
- A Windows 10 or 11 PC
- Microsoft Edge (every Windows PC has it)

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

It works like the phone app. To scan Facebook Marketplace, you still need the PC app.

## Getting started on your PC

1. On your PC, open this link:
   `github.com/gnotesamsung7-hue/dji-deal-advisor/releases/latest/download/DJI-Deal-Advisor-Setup.exe`
2. The file `DJI-Deal-Advisor-Setup.exe` downloads. It installs the app.
3. Double-click it.
4. If Windows says "Windows protected your PC", click **More info**, then **Run anyway**. This shows because the app has no paid publisher certificate.
5. Tick **Put a shortcut on the desktop** if you want one. Click **Next**, then **Install**.
6. The app opens on **1 Deal Queue**. Next time, open **GabrielFPV DJI Deal Advisor** from the Start menu.

The app installs for you only, so it needs no admin password.

To update, download and run the setup file again. Your deals, ledger and settings stay.

To remove it, open Windows **Settings**, then **Apps**. Find **GabrielFPV DJI Deal Advisor** and click **Uninstall**.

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

1. On your PC, click **Run marketplace scan**. An Edge window opens and searches Facebook Marketplace.
2. When it finishes, click **Load latest scan**.
3. To use the same deals on your phone, send `dji_marketplace_deals.json` to your phone. You find it in **Documents**, in the **GabrielFPV DJI Deal Advisor** folder.
4. On your phone, tap **Choose File** and pick that file.

No scan yet? Tap **Load QC sample deals** to try the app.

### Find a deal

1. Type in **Search title / model**, or pick a verdict from the list.
2. Tick **Salvage / parts only** to see parts-out targets.
3. Tap **Analyze Now →** next to a deal you like.

### Check a drone before you buy

1. Go to **2 Pre-Buy**.
2. Pick the **Model** and the **Kit** (what comes with the drone). See **Pick the right kit** below.
3. Type the **Asking price** and the **Repair / consumables** cost.
   Under **Batteries that come with it**, set the batteries and their cycle counts.
4. Pick the **DJI binding** and **Condition**.
5. Tap **Analyze**. A verdict appears.
6. Tap **Copy script** to get a message for the seller in Taglish.
7. Tap **Open FB** to go back to the listing.

If the verdict says **PASS - BOUND / LOCKED**, do not pay. Ask the seller to unbind the drone first.

If the verdict says **BUY - PARTS-OUT TARGET (bound: parts only)**, the drone is locked, but its parts are still worth more than the price. Buy it only to take apart. The core board is counted as worth nothing, because the lock lives on it.

If the verdict says **PASS - SCAM RISK**, walk away. See **Check the seller** below.

You can also pick DJI goggles in the **Model** list: Goggles 3, Goggles N3, Goggles Integra, Goggles 2 and FPV Goggles V2. Goggles are priced as sold, so there is no kit, battery or parts list for them.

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

### Add the batteries and hub

Picking a kit fills in its usual batteries and hub. Change them to match what the seller really has.

1. Under **Batteries that come with it**, pick how many: **No battery**, **1 battery**, up to **6 batteries**.
2. A box appears for each battery. Type its cycle count. You find it in DJI Fly, in the battery info.
3. Tick **Charging hub included** if a hub comes with it.

Batteries lose value as cycles go up. Up to 50 cycles counts as full value. Over 300 cycles counts as about one third.

### Check the seller (scam warning)

1. Open **Seller check (scam warning)** in **2 Pre-Buy**.
2. Tick every warning sign that fits. Examples: mailing only, deposit first, a brand new item priced below used ones.
3. The app ticks some signs by itself when the listing text gives them away.

Each sign adds points. At 4 points the verdict changes to **PASS - SCAM RISK**. At 2 or 3 points you see a warning line, and the seller script asks for a mall meetup with no deposit.

### Check the parts value (parts-out)

1. Scroll down to **Parts-out: what each part is worth**.
2. You see every part of that drone with its used price. This includes the controller, each battery and the hub.
3. Untick parts that are broken or missing.
4. The total shows what you can earn by selling every ticked part.

### See the DJI Neo in 3D and AR

1. Tap **DJI Neo 3D view**. You find it in **2 Pre-Buy** and in **6 Parts**.
2. A 3D scan of the DJI Neo appears. Drag to turn it. Pinch or scroll to zoom.
3. Under the buttons you see each Neo part and its used price.

To see the Neo in your room (AR, short for augmented reality):

1. On your Android phone, tap **AR**.
2. Google's 3D viewer opens. Point the camera at the floor or a table.
3. The Neo appears at its real size. Walk around it, or drag it to move it.

AR needs internet, and the Google app or Google Play Services for AR. On a PC, the **AR** button only shows a message.

**FPV portfolio** opens the GabrielFPV website. **FPV Sim** opens the download page of Gabriel FPV Sim.

### Keep track of harvested parts

1. In **2 Pre-Buy**, tick the parts you will sell.
2. Tap **Save teardown to Parts**. The parts go to **6 Parts**, and a PARTS-OUT entry goes to **4 Ledger**.
3. In **6 Parts**, change any asking price if you like.
4. When a part sells, tap **IN STOCK**. It changes to **SOLD**. Type the real price under **Sold for** if it was different.
5. When every part is sold, the ledger entry turns **SOLD** by itself. The dashboard then counts its profit.

### Save a unit record

1. In **4 Ledger**, tap **Record** on a drone.
2. Type the serial number, the seller and the meetup place.
3. Tick the box when you have checked in DJI Fly that it is unbound.
4. Tap **Save current checklist result** to keep your 15-point check score.
5. Add up to 4 photos with **Camera** or **Upload photo**. Good photos: the unit, the serial label and the receipt.
6. Tap **Save record**. A check mark appears on the **Record** button.

If you type a serial number that is already in your records, a red warning appears. The same unit coming back can mean it was stolen and sold again.

### Update your prices

1. Tap **Prices** at the top.
2. Change any benchmark, battery, controller, hub or part price.
3. **Market** shows the middle asking price of listings you scanned, pasted or photographed in the last 30 days.
4. When there are 3 or more listings, **Suggested** shows a new benchmark. Tap **Use** to copy it in.
5. Tap **Save prices**. Every verdict uses the new prices, on all your synced devices.

**Reset all to built-in** puts back the prices the app came with.

### Get STRONG BUY alerts on your phone

1. Turn on cloud sync on your PC and your phone.
2. In the PC app, go to **1 Deal Queue**. Tick **Auto-scan every hour**.
3. The PC app scans Facebook Marketplace every hour, without opening a window.
4. Each new STRONG BUY listing becomes an alert. Your phone shows it and gives a notification. Allow notifications when asked.
5. Tap **Alerts** to see them. Tap **Analyze Now →** to check one, or **Dismiss** to remove it. A dismissed listing will not alert again.

The PC app must stay open for the hourly scan.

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
3. On your PC, the file goes to **Documents**, in the **GabrielFPV DJI Deal Advisor** folder.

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
   If you set up sync before version 2.5.0, do this step again. The new rules let unit photos sync.
9. Click the gear icon, then **Project settings**. Copy the **Web API key**.
   If it is empty, add a web app first: click the **</>** icon, name it `deal-advisor`, and click **Register app**.
10. Save the Database URL, Web API key, email and password in `Documents\Secrets\dji-deal-advisor\secrets.txt`. Copy the folder to your USB backup.
11. Open the app and follow **Keep your phone and PC the same**.
12. After your account works, go back to **Authentication → Settings → User actions**. Turn off **Enable create (sign-up)**. Then nobody else can make an account in your project.

## Tips

- Back up after every busy day.
- Turn on cloud sync so your phone and PC keep the same ledger.
- The market prices behind the verdicts were checked in December 2026. Prices drop over time, so check them every month.
- Type real battery cycle counts. A battery over 200 cycles is worth about half.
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
- If the 3D view stays empty, your phone or browser may not support 3D graphics. Try Chrome.
- If **AR** does nothing or shows an error, install Google Play Services for AR from the Play Store. Check that you are online.
- If AR says the model can't load, the web version may not be set up yet. See **Open the web version**.
- If alerts don't reach your phone, check that sync is on in both apps and that the PC app is open.
- If you get no notification, allow notifications for DJI Deal Advisor in your phone settings.
- If unit photos don't show on your other device, paste the new rules from `firebase-rules.json` into Firebase again.
- If there is no sound, tap the screen once, then check **Sound** is on and the volume is up.
- If the PC scan finds no listings, Facebook may have changed its page. Load a saved file instead.
- If the scan window shows a Facebook login, log in there within 3 minutes. The scan then goes on. The app remembers the login for later scans, also the hourly ones.
- If Windows blocks the setup file, click **More info**, then **Run anyway**. On a work PC, your IT rules may block apps from outside. Use the web version there.
- If the PC app opens a blank window, install the Microsoft Edge WebView2 Runtime from Microsoft's website, then open the app again.

## Version

App version 2.7.0 · Released 2026-12-17
