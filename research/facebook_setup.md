# Facebook Page: what only the owner can do (about 20 minutes, once)

The robot is ready (`ytauto/facebook.py`). It posts nothing until the two keys are saved.

**1. The Page** (facebook.com > Pages > Create new Page; your personal profile is needed, but visitors do not see it)
- Name: `TeluguHiddenKnowledge`   Category: `Video creator`
- Bio: `గుడులు, మహాభారతం, చరిత్ర, అంతరిక్షం... దాగిన నిజాలు తెలుగులో.`
- Website: `https://telugu-hidden-knowledge.vercel.app`   E-mail: `telugufiles07@gmail.com`
- Picture: `motion/public/brand/emblem.jpg`
- Leave phone, address and city EMPTY. Do not invite friends. Do not share its posts from your profile.
- Settings: never add yourself under "Featured" or "Page owner"; that shows your name.
- Page transparency can show the COUNTRY of the managers (India). It does not show names.

**2. The app** (developers.facebook.com > My Apps > Create app)
- Name: `THK Poster`, contact e-mail as you like (it is not shown on the Page). Use case: manage everything on your Page.
- Privacy policy link: `https://telugu-hidden-knowledge.vercel.app/privacy`
- Switch the app to **Live**. While it is in Development mode, only you can see its posts.

**3. The key**
- Tools > Graph API Explorer: choose the app, "Get User Access Token", tick `pages_show_list`, `pages_read_engagement`,
  `pages_manage_posts`, choose ONLY this Page.
- In the project folder run `.venv\Scripts\python.exe -m ytauto.facebook setup` and paste the App ID, app secret and token
  there. They go straight to GitHub's secret store. Never paste them into a chat.

**4. The test:** after the first Reel, open the Page in a private window (logged out). If the Reel is not there, the app is
still in Development mode, or Meta wants an App Review; Meta's pages do not say this clearly.
