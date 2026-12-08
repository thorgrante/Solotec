// The support desktop app is the same app built with APP_NAME and START_PAGE set (see the workflow).
const appName = String.fromEnvironment('APP_NAME', defaultValue: 'SoloTik');
const startPage = String.fromEnvironment('START_PAGE', defaultValue: '/');
const appVersion = '1.0.5';
const defaultServer = 'https://solotikapp.com';

// The site moved from unifiedtik.com to solotikapp.com (December 2026): anything saved with the old address uses the new one.
String movedServer(String s) => s.replaceFirst(RegExp(r'^https?://(www\.)?unifiedtik\.com', caseSensitive: false), defaultServer);
