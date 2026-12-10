const FIREBASE_CONFIG = {
  apiKey: "YOUR_API_KEY",
  authDomain: "YOUR_PROJECT_ID.firebaseapp.com",
  projectId: "YOUR_PROJECT_ID",
  storageBucket: "YOUR_PROJECT_ID.appspot.com",
  messagingSenderId: "YOUR_SENDER_ID",
  appId: "YOUR_APP_ID"
};

const LOCAL_DEV_ADMIN = {
  email: "admin@aerosim.id",
  password: "admin123"
};

const isFirebaseConfigured = FIREBASE_CONFIG.apiKey !== "YOUR_API_KEY";

if (isFirebaseConfigured && typeof firebase !== "undefined") {
  firebase.initializeApp(FIREBASE_CONFIG);
}
