# Google Play build

The `play` job in `.github/workflows/build.yml` builds `SoloTik-Play.aab` for the Play Console and adds it to the release.

* `upload.jks.enc` is the Play **upload key**, encrypted. It can only be opened with the repository secret `PLAY_KEY`.
  Without that secret the job still checks that the build works (with a throw-away key) but publishes nothing.
* `sign.py` makes the release build use that key.
* The version code is the GitHub run number, so every new build can be uploaded to Play.

The APK and Windows builds are not changed by any of this.
