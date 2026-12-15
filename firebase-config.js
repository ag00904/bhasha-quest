// Bhasha Quest — Firebase web config for optional "Sign in with Google".
// Paste the config object from Firebase console → Project settings → Your apps → Web app.
// These values are NOT secrets (Firebase web keys are public by design). User data is protected by
// firestore.rules (each user can only touch their own record), the Authorized domains list, and App Check.
// Leave as null to run the app with browser-only (localStorage) progress.
window.BQ_FIREBASE = {
  apiKey: "AIzaSyB-7fbxGepK_bfZGkkhr7CssPPDWPLggUs",
  authDomain: "bhasha-quest-b0de6.firebaseapp.com",
  projectId: "bhasha-quest-b0de6",
  storageBucket: "bhasha-quest-b0de6.firebasestorage.app",
  messagingSenderId: "500411154126",
  appId: "1:500411154126:web:f4be0c6261f8d11a865a9f"
};
// Optional but recommended: reCAPTCHA Enterprise (Fraud Defense) site key for Firebase App Check.
// It's a public key. Enterprise keys have no secret in the app or the Firebase console.
window.BQ_APPCHECK_SITE_KEY = '6LeQVEguAAAAACkVWKqVlmSDsTGvWznRqBiAtCBA';
