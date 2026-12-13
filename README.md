# EliteNumStore Telegram Bot

Premium Black + Gold themed Telegram bot using Python, aiogram 3, MongoDB Atlas and Render Background Worker.

## Included
- User home menu, wallet, transaction history, orders and support
- Server 1 / Server 2 inventory browsing
- Admin inventory entry flow
- Manual UPI QR recharge request with UTR
- Admin approve/reject buttons; wallet credited only after approval
- Duplicate UTR protection and one-time payment state transition
- Basic referral link generation
- Admin dashboard and product creation

## Important safety and payment notes
- This is a starter implementation, not a production-audited payment system.
- Admin must independently verify the payment in the UPI/bank account before pressing Approve. A screenshot or UTR text alone is not proof of payment.
- Configure only lawful, consent-based digital products. Do not list SIM/eSIM or phone-number products unless you are authorized to distribute them and the applicable provider/regulatory rules permit it.
- The purchase flow is an inventory/order-record demo. It does not disclose private subscriber details or provide OTP interception, verification bypass, or unauthorized account access.
- Referral rewards are not automatically credited in this starter build.
- Broadcast and arbitrary wallet adjustment are intentionally not enabled by default.

## Local setup
1. Create a Telegram bot with BotFather and copy its token.
2. Create a MongoDB Atlas database and allow the Render service to connect. Prefer restricting network access to your deployment where practical.
3. Copy `.env.example` to `.env` and fill every value.
4. Install dependencies: `pip install -r requirements.txt`
5. Run: `python bot.py`

## Deploy on Render
1. Upload this folder to a private GitHub repository.
2. In Render, choose **New > Blueprint** and connect the repository containing `render.yaml`.
3. Set `BOT_TOKEN`, `MONGO_URI`, `ADMIN_IDS`, `UPI_ID`, and `SUPPORT_USERNAME` in the Render service Environment tab.
4. Deploy. Render runs it as a Background Worker; no web server or port is required.
5. Open the bot in Telegram and send `/start`. Admins can send `/admin`.

## Admin setup
`ADMIN_IDS` is a comma-separated list of numeric Telegram user IDs, e.g. `123456789,987654321`.

## MongoDB
The app creates collections and indexes automatically at startup. Never commit `.env`, bot tokens, database passwords, or QR/payment secrets to GitHub.


### Payment QR image
The uploaded static UPI QR is included at `assets/payment_qr.png`. Set `UPI_ID=adityamani355-1@oksbi` and `UPI_NAME=Aditya Mani` in Render Environment to keep the displayed payment details consistent with this QR. The QR itself does not pre-fill the requested amount, so users must pay the exact amount shown by the bot. Always verify the payment in your bank/UPI app before approving a wallet credit.
