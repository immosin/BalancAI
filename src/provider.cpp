#include "provider.h"

#include "appdirs.h"
#include "http.h"

#include <QFile>
#include <QJsonArray>
#include <QJsonDocument>
#include <QJsonObject>
#include <QUrl>

namespace {

QString jsonAmount(const QJsonValue &value)
{
    if (value.isDouble())
        return QString::number(value.toDouble(), 'f', 2);
    return value.toString();
}

BalanceResult parseDeepSeek(const std::string &payload, int status)
{
    BalanceResult result;
    result.httpStatus = status;

    QJsonParseError error{};
    const QJsonDocument doc =
        QJsonDocument::fromJson(QByteArray::fromStdString(payload), &error);
    if (error.error != QJsonParseError::NoError || !doc.isObject()) {
        result.error = QStringLiteral("некорректный JSON: ") + error.errorString();
        return result;
    }

    const QJsonObject root = doc.object();
    result.available = root.value(QStringLiteral("is_available")).toBool(false);
    const QJsonArray infos = root.value(QStringLiteral("balance_infos")).toArray();
    for (const QJsonValue &value : infos) {
        const QJsonObject object = value.toObject();
        BalanceInfo info;
        info.currency = object.value(QStringLiteral("currency")).toString();
        info.total = object.value(QStringLiteral("total_balance")).toString();
        info.granted = object.value(QStringLiteral("granted_balance")).toString();
        info.toppedUp = object.value(QStringLiteral("topped_up_balance")).toString();
        result.infos.append(info);
    }
    result.ok = true;
    return result;
}

// Kimi / Moonshot: { code, status, data: { available_balance, voucher_balance, cash_balance } }.
// Валюта в ответе не приходит: api.moonshot.ai — доллары, api.moonshot.cn — юани.
QString moonshotCurrency(const QString &url)
{
    const QString host = QUrl(url).host().toLower();
    return host.endsWith(QLatin1String("moonshot.cn")) ? QStringLiteral("CNY") : QStringLiteral("USD");
}

BalanceResult parseMoonshot(const std::string &payload, int status, const QString &currency)
{
    BalanceResult result;
    result.httpStatus = status;

    QJsonParseError error{};
    const QJsonDocument doc =
        QJsonDocument::fromJson(QByteArray::fromStdString(payload), &error);
    if (error.error != QJsonParseError::NoError || !doc.isObject()) {
        result.error = QStringLiteral("некорректный JSON: ") + error.errorString();
        return result;
    }

    const QJsonObject root = doc.object();
    const QJsonObject data = root.value(QStringLiteral("data")).toObject();
    if (data.isEmpty()) {
        result.error = QStringLiteral("в ответе нет data");
        return result;
    }

    const double available = data.value(QStringLiteral("available_balance")).toDouble(0.0);
    BalanceInfo info;
    info.currency = currency;
    info.total = jsonAmount(data.value(QStringLiteral("available_balance")));
    info.granted = jsonAmount(data.value(QStringLiteral("voucher_balance")));
    info.toppedUp = jsonAmount(data.value(QStringLiteral("cash_balance")));
    result.infos.append(info);
    result.available = available > 0.0;
    result.ok = true;
    return result;
}

void saveCache(const QString &providerId, const std::string &payload)
{
    QFile file(cacheFilePath(providerId));
    if (file.open(QIODevice::WriteOnly | QIODevice::Truncate))
        file.write(payload.data(), static_cast<qint64>(payload.size()));
}

} // namespace

QString defaultProviderType()
{
    return QStringLiteral("deepseek");
}

QString defaultProviderTitle(const QString &type)
{
    if (type == QLatin1String("deepseek"))
        return QStringLiteral("DeepSeek");
    if (type == QLatin1String("moonshot") || type == QLatin1String("kimi"))
        return QStringLiteral("Kimi");
    return type;
}

QString defaultProviderUrl(const QString &type)
{
    if (type == QLatin1String("deepseek"))
        return QStringLiteral("https://api.deepseek.com/user/balance");
    if (type == QLatin1String("moonshot") || type == QLatin1String("kimi"))
        return QStringLiteral("https://api.moonshot.ai/v1/users/me/balance");
    return QString();
}

QString defaultProviderConsole(const QString &type)
{
    if (type == QLatin1String("deepseek"))
        return QStringLiteral("https://platform.deepseek.com/usage");
    if (type == QLatin1String("moonshot") || type == QLatin1String("kimi"))
        return QStringLiteral("https://platform.kimi.ai/console");
    return QString();
}

QString providerEnvVar(const QString &type)
{
    if (type == QLatin1String("deepseek"))
        return QStringLiteral("DEEPSEEK_API_KEY");
    if (type == QLatin1String("moonshot") || type == QLatin1String("kimi"))
        return QStringLiteral("MOONSHOT_API_KEY");
    return QString();
}

bool isKnownProviderType(const QString &type)
{
    return type == QLatin1String("deepseek") || type == QLatin1String("moonshot") ||
           type == QLatin1String("kimi");
}

BalanceResult fetchProvider(const ProviderSettings &provider)
{
    BalanceResult result;

    if (!isKnownProviderType(provider.type)) {
        result.error = QStringLiteral("провайдер типа \"%1\" пока не поддерживается")
                           .arg(provider.type);
        return result;
    }
    if (provider.key.trimmed().isEmpty()) {
        result.error = QStringLiteral("не задан ключ API для ") + provider.title;
        return result;
    }
    if (provider.url.trimmed().isEmpty()) {
        result.error = QStringLiteral("не задан адрес API для ") + provider.title;
        return result;
    }

    const HttpResult http = httpGet(provider.url.toStdString(), provider.key.toStdString());
    if (http.status == 0) {
        result.error = QString::fromStdString(http.error);
        return result;
    }
    if (http.status == 401) {
        result.httpStatus = 401;
        result.error = QStringLiteral("HTTP 401: ключ не принят");
        return result;
    }
    if (!http.ok) {
        result.httpStatus = http.status;
        result.error = QStringLiteral("HTTP %1: %2")
                           .arg(http.status)
                           .arg(QString::fromStdString(http.body).left(200));
        return result;
    }

    saveCache(provider.id, http.body);

    if (provider.type == QLatin1String("moonshot") || provider.type == QLatin1String("kimi"))
        return parseMoonshot(http.body, http.status, moonshotCurrency(provider.url));

    return parseDeepSeek(http.body, http.status);
}
