#!/usr/bin/env sh
# Gradle wrapper launcher. If gradle-wrapper.jar is absent (offline generation),
# falls back to a system-installed `gradle` binary (or GitHub Actions setup-gradle).
set -e
APP_HOME=$(cd "$(dirname "$0")" && pwd)
WRAPPER_JAR="$APP_HOME/gradle/wrapper/gradle-wrapper.jar"
if [ -f "$WRAPPER_JAR" ]; then
    exec java -classpath "$WRAPPER_JAR" org.gradle.wrapper.GradleWrapperMain "$@"
elif command -v gradle >/dev/null 2>&1; then
    exec gradle "$@"
else
    echo "ERROR: Neither gradle/wrapper/gradle-wrapper.jar nor a system 'gradle' binary was found." >&2
    echo "Run 'gradle wrapper --gradle-version 8.9' once on a networked machine, or use GitHub Actions." >&2
    exit 1
fi
