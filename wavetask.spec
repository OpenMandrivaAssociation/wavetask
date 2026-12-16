Name:		wavetask
Version:	1.4.5.20261208
Release:	1
Summary:	Icons-only task manager with macOS-style zoom
Group:		Graphical desktop/KDE
License:	GPLv2+ and LGPLv2+
URL:		https://github.com/vickoc911/org.vicko.wavetask
# Snapshot 9e65abe (2026-12-08). Release 1.4.5 is the Plasma 6.7 tree.
# This snapshot is the Plasma 6.8 port from the default branch, which
# cooker can load. There is no newer upstream tag.
Source0:	%{name}-%{version}.tar.gz

BuildRequires:	cmake
BuildRequires:	ninja
BuildRequires:	cmake(ECM)
BuildRequires:	cmake(Qt6Core)
BuildRequires:	cmake(Qt6DBus)
BuildRequires:	cmake(Qt6Qml)
BuildRequires:	cmake(Qt6Quick)
BuildRequires:	cmake(Qt6Widgets)
BuildRequires:	cmake(KF6CoreAddons)
BuildRequires:	cmake(KF6I18n)
BuildRequires:	cmake(KF6Service)
BuildRequires:	cmake(KF6WindowSystem)
BuildRequires:	cmake(KF6Config)
BuildRequires:	cmake(KF6ConfigWidgets)
BuildRequires:	cmake(KF6Notifications)
BuildRequires:	cmake(KF6KIO)
BuildRequires:	cmake(KF6Bookmarks)
BuildRequires:	cmake(KF6GlobalAccel)
BuildRequires:	cmake(KF6XmlGui)
# KF5 KDELibs4Support provides an unversioned cmake(Plasma), and an
# unversioned provide satisfies a versioned require. That package has
# no PlasmaConfig.cmake. PlasmaQuick >= 6.8 is only lib64Plasma-devel.
BuildRequires:	cmake(PlasmaQuick) >= 6.8
BuildRequires:	cmake(PlasmaActivities)
BuildRequires:	cmake(PlasmaActivitiesStats)
BuildRequires:	cmake(LibTaskManager)
BuildRequires:	cmake(LibNotificationManager)
BuildRequires:	cmake(KSysGuard)
BuildRequires:	cmake(KWin)
# KWinConfig requires Wayland Server, epoxy, libdrm and Vulkan.
# cmake(Wayland), cmake(epoxy) and cmake(Vulkan) are provided by
# extra-cmake-modules and cmake, which do not ship the libraries.
BuildRequires:	pkgconfig(wayland-server)
BuildRequires:	pkgconfig(epoxy)
BuildRequires:	pkgconfig(libdrm)
BuildRequires:	pkgconfig(vulkan)
Requires:	plasma-desktop
Requires:	plasma-workspace
BuildSystem:	cmake
BuildOption:	-DBUILD_TESTING=OFF

%description
WaveTask is an icons-only Plasma task manager with macOS-style
zoom, reflections and bounce. It is a panel applet, not a separate
shell. This build is the Plasma 6.8 port.

%files
%{_libdir}/qt6/qml/org/vicko
%{_datadir}/plasma/plasmoids/org.vicko.wavetask
%{_datadir}/plasma/layout-templates/org.vicko.wavetask.panel
