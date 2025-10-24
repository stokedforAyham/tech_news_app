// src/firebase.ts
import { initializeApp } from "firebase/app";
import { getFirestore } from "firebase/firestore";
import { firebaseConfig } from "./firebaseConfig";
import { getAnalytics } from "firebase/analytics";

const app = initializeApp(firebaseConfig);
export const db = getFirestore(app);
getAnalytics(app);
