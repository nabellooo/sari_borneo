# SANTAPAN SARAWAK – Star Club Edition

## Run
Extract ZIP, install `pip install -r requirements.txt`, and run the START HERE cell in `mainfile.ipynb`. The notebook opens the local web application in Google Chrome when available. Default `http://127.0.0.1:8795/`. Keep the notebook kernel running.

## Guest and member checkout
Guests may order without a login, receive separate tickets for each stall, and download their PDF receipt using their private order-tracking token. Members sign up with a unique username and password under Rewards; log in to collect points and see PDF receipts in their account history. Passwords are salted and hashed. This is an educational prototype, not secure enough for production deployment.

## Points and vouchers
Every *complete* RM15 of paid transaction value awards 10 points (`floor(paid sen / 1500) * 10`), with rounding per purchase, not across several orders. Vouchers: 200 points -> RM10; 300 -> RM25; 500 -> RM50. Vouchers are single-use, member-owned, and expire **30 days after redemption** (configurable demonstration assumption). Voucher discounts are capped by the food subtotal remaining after stall discounts, so there is no negative checkout value. Points are earned after confirmed demo payment. Counter payment requires staff confirmation first. There is no real payment integration.

31 May each year is marked as Members' Day. Participating stall discount rates are controlled individually by staff/admin, and are not automatically activated on that date. This avoids promising unconfigured discounts.

## Finance, receipts, feedback
Staff desk -> select day -> Download daily finance PDF. Report lists historical line-level purchases and gross line sales **before discounts** with demo payment status. Staff accounts are restricted to their stall's lines; administrator sees all. PDF receipts show subtotal, discount, delivery fee and total. A member gets only their own account receipts. A guest gets a receipt through a private tracking token. Feedback page saves category, rating, and improvement suggestion to SQLite.

## Source files
`main.py` -> server/API/PDF generation; `models.py` -> R1-R10 domain classes, points logic; `storage.py` -> SQLite persistence, loyalty, voucher transactions, ordering, reports and access checks; `catalog.json` -> eight sample stalls and 48 items; `static/app.js` -> GUI buttons and responsive pages; `static/style.css` -> design system; `static/photos/` -> editable photo library; `tests/` -> automated tests.

## Photos and ethics
16 representative photo files are provided from the earlier user-supplied project. Exact dish matches and licences have not been verified; staff can upload their own appropriately licensed photographs. All stalls, prices, discounts, member activity and payments are demonstration data.

## Limitations
Not connected to real payment processors, merchants, or email services. Keep account passwords and private tracking links confidential. Local Wi-Fi mobile QR works only if the phone can reach the notebook computer's IP and firewall permits connections. UI needs testing in the user's local Chrome/iPad deployment.


## New homepage and simplified staff demo password
The first screen uses a stationery editorial food-photo collage instead of floating food emojis. Photos are **representative** sample assets; replace them in `static/photos` or through the staff upload controls with properly attributed genuine stall photos.

For the classroom demonstration, use the same staff password **1234** with `admin` or `stall1`–`stall8`. The previous `Demo1234!` remains accepted for backward compatibility. It also works for a database created with the previous demo version; newly created database staff password hashes use `1234`. **Registered customers retain their own passwords**; the universal demo code never authenticates member accounts. This weak shared password is for offline classroom use only, not deployment on any public network.


## Per-item picture matching and RM1 table delivery (updated)
- Every menu item has its own file slot `static/photos/menu_XX.jpg` or `.png`, and descriptive source/status in `PHOTO_MANIFEST.json`.
- Confirmed subject photographs for Watermelon Juice and Orange Juice load from distinct, credited Wikimedia Commons source pages when the browser has internet access. If offline, they fall back to labelled local placeholders. The other pictures are either representative samples or labelled PHOTO NEEDED, not falsely presented as the exact food.
- Upload a genuine, dish-matched JPG/PNG/WEBP through Staff Desk > Menu Manager > Upload Photo; the item-specific custom file replaces the initial asset.
- Table delivery is RM1.00 (100 sen), self-collection RM0.00. No other membership or voucher policy changed.
- Genuine vendor pictures for all 48 dishes have **not** been supplied. Fill PHOTO NEEDED slots before claiming the full catalogue is authentically photographed.


## Photo update note
All 48 menu slots now point to a real photo file in `static/photos/`. Some files are exact matches, while others are representative real food or drink photos from the supplied sample library so that no slot is empty. Students can replace any `menu_XX.jpg` file with their own clearer or more exact photograph.


## Student voucher (student ID card first)
Students must enter their **student ID card number first** before any student voucher is possible.
1. Sign-up form (Rewards) has an optional **Student ID card no.** field, or a logged-in member can save it from the **Student voucher** section of the Rewards dashboard. The ID is 5-15 letters/numbers, stored in upper case, and unique: one ID can belong to only one member.
2. Without a saved student ID, **Claim student voucher** is refused ("Enter your student ID card number first").
3. With a saved ID the member claims **one RM5 student voucher** (`STUD-XXXXXXXXXX`, single-use, expires 30 days after claiming). Only one student voucher can ever be claimed per student ID.
4. At checkout the student must type the same **Student ID card no.** again when using a `STUD-` voucher; a missing or different ID is rejected. The discount is still capped by the food subtotal after stall discounts.
Limitation: this prototype only checks the ID *format* and prevents reuse; it cannot verify the ID against a real university database. The RM5 value is `StudentVoucherPolicy.VALUE_SEN` in `models.py`.
Source: `models.py` (`StudentVoucherPolicy`), `storage.py` (`set_student_id`, `claim_student_voucher`, student check in `place_order`), `main.py` (`/api/member/student-id`, `/api/member/student-voucher`), `static/app.js`, `tests/test_student_voucher.py`.
Also fixed: member checkout now sends the member session (vouchers/points previously failed at checkout), and the table-delivery label now says RM 1.00 to match the actual fee.

## Blue & Gold edition — mobile tracking

- Original food photos, catalogue, eight stalls, 48 menu items, and OOP modules are retained.
- The tracking card no longer reloads every four seconds. Only changed status information is updated in place; the QR remains visible (or hidden if the user chooses). There is also an Update status button.
- To test, extract the ZIP, install dependencies if needed (`pip install -r requirements.txt`), and run `mainfile.ipynb`. Keep the Jupyter kernel running.
- Place a demo order, then open Track & queue. The QR uses a detected laptop LAN address instead of localhost. If multiple addresses are listed, choose the Wi-Fi IPv4 address. On Windows, `ipconfig` shows the wireless adapter's IPv4 address. Optional: set the `SANTAPAN_LAN_IP` environment variable before launching to prefer the correct adapter.
- Connect the phone and laptop to the same Wi-Fi. Scan the real QR with the phone camera and open the link in Safari or Chrome. No staff login is necessary to track the order or download its receipt.
- In Staff desk, use the appropriate stall account (or admin) to advance the ticket. The customer page checks for changes every 10 seconds without a page reload, or immediately when Update status is pressed.
- If the phone cannot connect, allow Python through the operating-system firewall on private networks, check that the router allows devices to communicate, and avoid guest Wi-Fi or VPN isolation. The website is a local classroom simulation, not a public website.
