QT += core gui widgets network

CONFIG += c++17
CONFIG -= debug_and_release

TEMPLATE = app
TARGET = BalancAI

SOURCES += src/main.cpp \
           src/appdirs.cpp \
           src/http.cpp \
           src/provider.cpp \
           src/settings.cpp

RESOURCES += src/resources.qrc

HEADERS += src/appdirs.h \
           src/http.h \
           src/provider.h \
           src/settings.h

# Windows: WinHTTP (системный TLS). Linux и другие платформы: Qt Network.
win32 {
    DEFINES += DSBAL_HTTP_WINHTTP
    LIBS += -lwinhttp
    RC_FILE = src/app.rc
}

msvc: QMAKE_CXXFLAGS += /utf-8
