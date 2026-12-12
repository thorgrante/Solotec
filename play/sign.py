# Points the release build at the Play upload key. Run only by the "play" job, after `flutter create`.
# The key file and its password come from the job's environment; nothing secret is stored here.
import pathlib, sys
p = pathlib.Path("android/app/build.gradle.kts")
s = p.read_text()
block = '''    signingConfigs {
        create("upload") {
            storeFile = file(System.getenv("PLAY_STORE_FILE")!!)
            storePassword = System.getenv("PLAY_KEY")
            keyAlias = "upload"
            keyPassword = System.getenv("PLAY_KEY")
        }
    }

    buildTypes {'''
if s.count("    buildTypes {") != 1 or 'signingConfig = signingConfigs.getByName("debug")' not in s:
    sys.exit("build.gradle.kts did not look as expected:\n" + s)
s = s.replace("    buildTypes {", block, 1)
s = s.replace('signingConfig = signingConfigs.getByName("debug")', 'signingConfig = signingConfigs.getByName("upload")')
p.write_text(s)
print("release build now signed with the Play upload key")
