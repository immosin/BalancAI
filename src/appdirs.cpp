#include "appdirs.h"

#include <QDateTime>
#include <QDir>
#include <QFile>
#include <QFileInfo>
#include <QStandardPaths>

namespace {
void migrateLegacyData(const QString &newDir);
}

QString appDataDir()
{
    const QByteArray override = qgetenv("DSBAL_DATA_DIR");
    if (!override.trimmed().isEmpty()) {
        const QString dir = QString::fromUtf8(override).trimmed();
        QDir().mkpath(dir);
        migrateLegacyData(dir);
        return dir;
    }

#if defined(Q_OS_WIN)
    QString dir = QStandardPaths::writableLocation(QStandardPaths::AppDataLocation);
#else
    // XDG: $XDG_CONFIG_HOME/balancai или ~/.config/balancai
    const QByteArray xdg = qgetenv("XDG_CONFIG_HOME");
    QString base = xdg.trimmed().isEmpty() ? QDir::homePath() + QStringLiteral("/.config")
                                           : QString::fromUtf8(xdg).trimmed();
    QString dir = base + QStringLiteral("/balancai");
#endif

    QDir().mkpath(dir);
    migrateLegacyData(dir);
    return dir;
}

namespace {

// Переносим настройки из каталога старого имени, если новый ещё пуст.
void migrateLegacyData(const QString &newDir)
{
    if (QFile::exists(newDir + QStringLiteral("/config.ini")))
        return;

#if defined(Q_OS_WIN)
    const QString legacyName = QStringLiteral("DeepSeekTray");
#else
    const QString legacyName = QStringLiteral("deepseek-tray");
#endif

    const QString legacyDir = QFileInfo(newDir).dir().absoluteFilePath(legacyName);
    if (legacyDir == newDir || !QDir(legacyDir).exists())
        return;

    for (const QString &name : {QStringLiteral("config.ini"), QStringLiteral("ui.ini")}) {
        const QString from = legacyDir + QLatin1Char('/') + name;
        if (QFile::exists(from))
            QFile::copy(from, newDir + QLatin1Char('/') + name);
    }
}

} // namespace

QString configFilePath()
{
    return appDataDir() + QStringLiteral("/config.ini");
}

QString uiStateFilePath()
{
    return appDataDir() + QStringLiteral("/ui.ini");
}

QString logPath()
{
    return appDataDir() + QStringLiteral("/tray.log");
}

QString cacheFilePath(const QString &providerId)
{
    return appDataDir() + QStringLiteral("/last-balance-") + providerId + QStringLiteral(".json");
}

void logLine(const QString &text)
{
    const QString path = logPath();
    const QFileInfo info(path);
    if (info.exists() && info.size() > 512 * 1024)
        QFile::remove(path);

    QFile file(path);
    if (!file.open(QIODevice::Append | QIODevice::Text))
        return;
    file.write(QDateTime::currentDateTime().toString(QStringLiteral("yyyy-MM-dd HH:mm:ss ")).toUtf8());
    file.write(text.toUtf8());
    file.write("\n");
}
