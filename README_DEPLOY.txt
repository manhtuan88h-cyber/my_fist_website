789CLUB BOT + MINI APP (SQLite)

1. Upload main.py, requirements.txt, Procfile and folder miniapp/ to the same Railway service/repository.
2. Set environment variables: BOT_TOKEN, ADMIN_ID, MINIAPP_URL. MINIAPP_URL must be the public HTTPS Railway URL of this same service (for example https://YOUR-SERVICE.up.railway.app).
3. Add a Railway persistent volume and mount it at /data. Set DATABASE_PATH=/data/789club.sqlite3. Do not omit the volume: without it SQLite may reset after redeploy.
4. Deploy the single service. Open the service URL once to check the Mini App.
5. In Telegram, send /start again. The new 🌐 MỞ MINI APP 789CLUB button will appear when MINIAPP_URL is set.

The bot user records now use SQLite. Existing JSON users are intentionally NOT imported; accounts start fresh. Other bot data files remain JSON.
Mini App authentication uses Telegram WebApp initData validation. Open it from Telegram; opening the URL directly in a normal browser will not authenticate.
Deposits create requests for Admin approval using the bot's existing deposit queue. Withdrawals use the bot's existing conditions and pending withdrawal queue. Payment transfer is not automatically verified by this integration; Admin must verify bank receipt before approving.
The game-round code, including the original 95% selection block in run_game_round(), is copied unchanged from main (17).
