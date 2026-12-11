/* Firebase web configuration identifies the project; never store passwords here. */
(() => {
  "use strict";
  const config = {
    apiKey: "AIzaSyBtf5y1OWjKUscKTHfTTXUYy4_f-4WQ65E",
    authDomain: "aero-sim-8ef01.firebaseapp.com",
    projectId: "aero-sim-8ef01",
    storageBucket: "aero-sim-8ef01.firebasestorage.app",
    messagingSenderId: "332299400470",
    appId: "1:332299400470:web:8bf294ddf21b5f0b4b0c37",
    measurementId: "G-2K40R20JGR"
  };
  try {
    if (!window.firebase) throw new Error("Firebase SDK unavailable");
    const app = window.firebase.apps.length ? window.firebase.app() : window.firebase.initializeApp(config);
    window.AeroFirebase = {auth: app.auth(), db: app.firestore()};
  } catch (error) {
    window.AeroFirebase = null;
    console.warn("Firebase unavailable; guest access only.", error.code || error.message);
  }
})();
