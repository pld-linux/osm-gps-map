#
# Conditional build:
%bcond_without	apidocs		# API documentation
%bcond_without	glade		# Glade catalog file
%bcond_without	static_libs	# static libraries
#
Summary:	Moving map widget using openstreet map data
Summary(pl.UTF-8):	Widżet przesuwnej mapy wykorzystującej dane openstreet map
Name:		osm-gps-map
Version:	1.2.2
Release:	1
License:	GPL v2+
Group:		Libraries
#Source0Download: https://github.com/nzjrs/osm-gps-map/releases
Source0:	https://github.com/nzjrs/osm-gps-map/releases/download/%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	bc3b68acd7572284c1b67f7eb3cf1bcd
URL:		https://github.com/nzjrs/osm-gps-map
BuildRequires:	glib2-devel >= 1:2.16
BuildRequires:	gobject-introspection-devel >= 0.10.0
BuildRequires:	gtk-doc >= 1.12
BuildRequires:	gtk+3-devel >= 3.0
BuildRequires:	libsoup3-devel >= 3.0
BuildRequires:	pkgconfig
BuildRequires:	rpm-build >= 4.6
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
osm-gps-map is a Gtk mapping widget (and Python bindings) that when
given GPS co-ordinates, draws a GPS track, and points of interest on a
moving map display.

osm-gps-map downloads map data from a number of websites, including
openstreetmap.org, openaerialmap.org and others and can be used to
build desktop mapping or geolocation applications.

%description -l pl.UTF-8
osm-gps-map to widżet Gtk z mapą (oraz wiązanie Pythona do niego),
który po podaniu współrzędnych GPS rysuje ścieżkę GPS i wskazuje dane
punkty na przesuwającym się widoku mapy.

osm-gps-map pobiera dane mapy z wielu stron internetowych, w tym
openstreetmap.org, openaerialmap.org i może posłużyć do zbudowania
mapy komputerowej albu aplikacji do geolokalizacji.

%package devel
Summary:	Header files for osm-gps-map library
Summary(pl.UTF-8):	Pliki nagłówkowe biblioteki osm-gps-map
Group:		Development/Libraries
Requires:	%{name}%{?_isa} = %{version}-%{release}
Requires:	gtk+3-devel%{?_isa} >= 3.0
Requires:	libsoup3-devel%{?_isa} >= 3.0

%description devel
Header files for osm-gps-map library.

%description devel -l pl.UTF-8
Pliki nagłówkowe biblioteki osm-gps-map.

%package static
Summary:	Static osm-gps-map library
Summary(pl.UTF-8):	Statyczna biblioteka osm-gps-map
Group:		Development/Libraries
Requires:	%{name}-devel%{?_isa} = %{version}-%{release}

%description static
Static osm-gps-map library.

%description static -l pl.UTF-8
Statyczna biblioteka osm-gps-map.

%package apidocs
Summary:	API documentation for osm-gps-map library
Summary(pl.UTF-8):	Dokumentacja API biblioteki osm-gps-map
Group:		Documentation
BuildArch:	noarch

%description apidocs
API documentation for osm-gps-map library.

%description apidocs -l pl.UTF-8
Dokumentacja API biblioteki osm-gps-map.

%package -n glade-osm-gps-map
Summary:	osm-gps-map support for Glade
Summary(pl.UTF-8):	Obsługa osm-gps-map w Glade
Group:		Development/Building
Requires:	%{name} = %{version}-%{release}
Requires:	glade-libs >= 3.5.0
BuildArch:	noarch

%description -n glade-osm-gps-map
osm-gps-map support for Glade.

%description -n glade-osm-gps-map -l pl.UTF-8
Obsługa osm-gps-map w Glade.

%prep
%setup -q

%build
%configure \
	%{!?with_apidocs:--disable-gtk-doc} \
	--disable-silent-rules \
	%{!?with_static_libs:--disable-static} \
	%{?with_glade:--enable-glade-catalog} \
	--with-html-dir=%{_gtkdocdir}

%{__make}

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT

# obsoleted by pkg-config
%{__rm} $RPM_BUILD_ROOT%{_libdir}/libosmgpsmap-1.0.la
# packaged as %doc
%{__rm} -r $RPM_BUILD_ROOT%{_docdir}/osm-gps-map

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc AUTHORS ChangeLog NEWS README
%{_libdir}/libosmgpsmap-1.0.so.*.*.*
%ghost %{_libdir}/libosmgpsmap-1.0.so.1
%{_libdir}/girepository-1.0/OsmGpsMap-1.0.typelib

%files devel
%defattr(644,root,root,755)
%{_libdir}/libosmgpsmap-1.0.so
%{_includedir}/osmgpsmap-1.0
%{_datadir}/gir-1.0/OsmGpsMap-1.0.gir
%{_pkgconfigdir}/osmgpsmap-1.0.pc

%if %{with static_libs}
%files static
%defattr(644,root,root,755)
%{_libdir}/libosmgpsmap-1.0.a
%endif

%if %{with apidocs}
%files apidocs
%defattr(644,root,root,755)
%{_gtkdocdir}/libosmgpsmap
%endif

%if %{with glade}
%files -n glade-osm-gps-map
%defattr(644,root,root,755)
%{_datadir}/glade/catalogs/osmgpsmap.xml
%endif
