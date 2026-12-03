// The support desktop app is the same app built with APP_NAME and START_PAGE set (see the workflow).
const appName = String.fromEnvironment('APP_NAME', defaultValue: 'SoloTik');
const startPage = String.fromEnvironment('START_PAGE', defaultValue: '/');
const appVersion = '1.0.5';
const defaultServer = 'https://unifiedtik.com';
