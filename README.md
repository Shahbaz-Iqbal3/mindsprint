# MindSprint — Capacitor app

A single-page bilingual (English/Urdu) verbal fluency and cognitive practice app.

## Included
- Category and letter word fluency
- Sentence completion
- Timed speaking prompts
- Timed writing
- Rapid-thinking questions
- Bilingual English/Urdu vocabulary
- Randomized prompts and word sets
- Optional Datamuse live English word discovery, with an offline word-bank fallback
- Local progress and bookmarks using browser/app storage

## Build an Android APK with GitHub Actions (no Android Studio on your PC)

You do **not** need Android Studio, the Android SDK, or Gradle installed on your computer. GitHub Actions builds the APK on a GitHub-hosted virtual machine.

1. Create a GitHub repository for MindSprint.
2. Upload/push the contents of this project folder to the repository. Keep `index.html`, `www/index.html`, `package.json`, `capacitor.config.json`, and `.github/workflows/build-android-apk.yml` in their expected locations.
3. Open the repository's **Actions** tab on GitHub.
4. Select **Build MindSprint Android APK**.
5. After pushing to `main` or `master`, the workflow starts automatically. Alternatively, click **Run workflow** to start it manually.
6. Wait for the workflow to finish successfully.
7. Open the completed workflow run and scroll to **Artifacts**.
8. Download **MindSprint-debug-apk**. Extract the downloaded ZIP; it contains `app-debug.apk`.
9. Transfer `app-debug.apk` to your Android phone and install it. You may need to allow installation from that file source in Android settings.

The workflow creates the Android project on the GitHub runner, syncs the `www` app, builds the APK, and uploads it as an artifact. The generated `android/` folder is not required in your Git repository.

### APK type

The workflow produces a **debug APK** for testing and direct installation. It is not a Play Store release build and is not signed with a production release key. A production release requires a signing key and securely configured GitHub repository secrets; do not publish the debug APK as a store release.

### If the build fails

Open the failed workflow run in GitHub Actions and inspect the first failed step's log. Common causes include incorrectly placed project files or a dependency/build configuration error.

## Local browser preview

Open `index.html` in a modern browser. Capacitor packages the web app from `www/index.html`; keep the root `index.html` and `www/index.html` in sync when editing the app.

## Dynamic content notes

- The built-in bilingual vocabulary works offline.
- Datamuse can add related English words when a network connection is available. It is a word-finding API, not a generative AI service.
- If live lookup is unavailable, MindSprint falls back to its built-in word bank.

## Important

MindSprint is a self-training tool, not a clinical cognitive test. Practice scores are rough activity indicators and should not be interpreted as a diagnosis or IQ measurement.


## Android launcher icon

The project includes a custom MindSprint launcher icon source at `resources/icon-source.png`. GitHub Actions installs Pillow and runs `python scripts/generate-android-icons.py` after generating the Capacitor Android project. This creates legacy density-specific launcher icons, adaptive launcher icons for Android 8+, and a monochrome themed icon for Android 13+. No Android Studio installation is required on your computer.
