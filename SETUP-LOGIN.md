# Turning on "Sign in with Google" (about 10 minutes)

Without this setup, the app works as before and progress is saved in each browser (localStorage).
After setup, users can sign in with Google and their progress syncs across devices.
Signing in is always optional.

## 1. Create the Firebase project
1. Go to https://console.firebase.google.com and click **Create a project**. Name it something like `bhasha-quest`. Google Analytics can be off.
2. Stay on the free **Spark** plan. It has no billing account, so you can't get a surprise bill.
3. In **Project overview**, click the **</>** (Web) icon to add a web app. Name it `bhasha-quest-web`. Leave Hosting **unticked**.
4. Firebase shows a `firebaseConfig = { apiKey: ..., authDomain: ..., projectId: ..., ... }` block. Copy it.

## 2. Turn on Google sign-in
1. Go to **Build → Authentication → Get started → Sign-in method → Google → Enable**, choose a support email, and save.
2. Go to **Authentication → Settings → Authorized domains** and click **Add domain**: `ag00904.github.io`.
   Remove any domain you don't use. `localhost` can be removed once you're done testing.

## 3. Create the database with locked-down rules
1. Go to **Build → Firestore Database → Create database**, choose **Production mode**, and pick location **asia-south1 (Mumbai)**.
2. Open the **Rules** tab, replace everything with the contents of [`firestore.rules`](firestore.rules), and click **Publish**.

## 4. Paste the config into the app
Edit [`firebase-config.js`](firebase-config.js) on GitHub and replace `null` with the copied config:
```js
window.BQ_FIREBASE = { apiKey: "…", authDomain: "…firebaseapp.com", projectId: "…", storageBucket: "…", messagingSenderId: "…", appId: "…" };
```
Commit the change. GitHub Pages updates in about a minute, and **Profile → Account and sync** shows "Sign in with Google".
(You can also paste the config to Claude and it will commit it for you. These values are not secret.)

## 5. Recommended hardening (do these too)
- **App Check** (blocks scripts and bots from using your database). Classic reCAPTCHA v3 is deprecated for App Check, so use **reCAPTCHA Enterprise (Fraud Defense)**. It's free up to 10,000 checks a month.
  1. Go to Google Cloud console → **Security → reCAPTCHA** (project `bhasha-quest-b0de6`) → **Create key**. Choose a Website / score-based key for domain `ag00904.github.io`, with no checkbox challenge.
  2. Go to Firebase → **Security → App Check → Apps → web app → reCAPTCHA Enterprise / Fraud Defense**, paste the **site key**, and save.
  3. Put the same site key in `firebase-config.js` as `window.BQ_APPCHECK_SITE_KEY = "…"`.
  4. Check that sign-in and sync still work, watch **App Check → APIs** show verified requests, then click **Enforce** for Cloud Firestore and Authentication.
- **Restrict the API key**: go to Google Cloud console → **APIs & Services → Credentials** → the "Browser key". Under **Website restrictions**, add `https://ag00904.github.io/*`.
- **Check the rules** with **Firestore → Rules → Rules Playground**:
  - `get /users/ABC` while signed in as uid `ABC` → **allowed**
  - `get /users/ABC` while signed in as uid `XYZ` → **denied**
  - `get /users/ABC` while not signed in → **denied**
  - `create /users/ABC` as `ABC` with an extra field such as `{v:1, progress:"{}", updatedAt: request.time, admin:true}` → **denied**

---

# Security model

| Risk | How it's handled |
|---|---|
| Someone reads or changes another user's progress | Firestore rules allow `users/{uid}` only when `request.auth.uid == uid`. Listing or querying users is denied, and every other path is denied. |
| Junk or oversized data written to the database | The rules accept only `{v:1, progress:string ≤200 KB, updatedAt: server time}`, with no extra fields. |
| Bad data from the cloud breaking or attacking the app | Cloud data is parsed and **validated field by field** (known items only, numbers clamped, dates pattern-checked) before use. All text shown in the page is HTML-escaped. |
| Personal data exposure | The database stores **only learning progress**. Name and email stay inside Google/Firebase Auth and are never written to Firestore. |
| Exposed API key | Firebase web keys are public by design. Access is controlled by the rules, the Authorized domains list, App Check and the API-key website restriction. |
| Injected scripts | The page sends a Content-Security-Policy that allows scripts only from this site and Google's Firebase and sign-in hosts. It blocks plugins, `<base>` changes and form posts. |
| Users wanting their data gone | **Profile → Delete my cloud data and account** deletes the database record and the sign-in account. |
| Lost progress when offline or signed out | Progress is always saved locally first. Sync merges device and cloud data, keeping the newer record for each item, so nothing is overwritten by an older copy. |

**Limits:** progress lives in the browser, so a signed-in user could edit their *own* XP or scores with developer tools. That's harmless here because there's no leaderboard. If a public leaderboard is added later, scores would need to be checked on a server (Cloud Functions).
No setup can honestly promise "100% secure". This follows Google's recommended pattern: owner-only rules, schema validation, App Check, a restricted key and minimal data.
