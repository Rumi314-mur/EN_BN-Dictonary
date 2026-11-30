@echo off
setlocal
set APP_HOME=%~dp0
set WRAPPER_JAR=%APP_HOME%gradle\wrapper\gradle-wrapper.jar
if exist "%WRAPPER_JAR%" (
    java -classpath "%WRAPPER_JAR%" org.gradle.wrapper.GradleWrapperMain %*
) else (
    where gradle >nul 2>nul
    if %errorlevel%==0 (
        gradle %*
    ) else (
        echo ERROR: Neither gradle\wrapper\gradle-wrapper.jar nor 'gradle' was found on PATH.
        exit /b 1
    )
)
