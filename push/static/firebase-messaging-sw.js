// Import Firebase scripts
importScripts('https://www.gstatic.com/firebasejs/12.9.0/firebase-app-compat.js');
importScripts('https://www.gstatic.com/firebasejs/12.9.0/firebase-messaging-compat.js');

//Initialize
firebase.initializeApp({
  // Paste your web app credentials from firebase app setings >> 'general' tab.
     apiKey: "AIzaSyB8XgYq8hk5O0_jGp3nXJECLempYaIYWyw",
     authDomain: "fcm-arvin.firebaseapp.com",
     projectId: "fcm-arvin",
     storageBucket: "fcm-arvin.firebasestorage.app",
     messagingSenderId: "778435753106",
     appId: "1:778435753106:web:f4fe50ccb95f1fc316624b"
});

const messaging = firebase.messaging();

messaging.onBackgroundMessage((payload) => {
  console.log('[firebase-messaging-sw.js] Received background message ', payload);

  const title = payload.notification?.title || payload.data?.title || 'Notification';
  const body  = payload.notification?.body  || payload.data?.body  || '';
  print(payload);
  //const title = payload.notification.title;
  //const body  = payload.notification.body; 

  self.registration.showNotification(title, { body: body });

  fetch('http://127.0.0.1:8000/api/receive-notification/', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ title: title, body: body, token: '' })
  });
});

