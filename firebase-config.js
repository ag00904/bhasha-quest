// Bhasha Quest — Firebase web config for optional "Sign in with Google".
// Paste the config object from Firebase console → Project settings → Your apps → Web app.
// These values are NOT secrets (Firebase web keys are public by design). User data is protected by
// firestore.rules (each user can only touch their own record), the Authorized domains list, and App Check.
// Leave as null to run the app with browser-only (localStorage) progress.
window.BQ_FIREBASE = null;
// Optional but recommended: reCAPTCHA v3 site key for Firebase App Check (blocks scripted abuse of your database).
window.BQ_APPCHECK_SITE_KEY = '';
