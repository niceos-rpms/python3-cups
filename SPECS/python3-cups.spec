%{?filter_setup:
%filter_provides_in %{python3_sitearch}/.*\.so$
%filter_setup
}

Name:               python3-cups
Version:            2.0.4
Release:            1%{?dist}
Summary:            Python bindings for CUPS
Summary(ru):        Python-привязки к API CUPS

License:            GPL-2.0-or-later
URL:                https://github.com/OpenPrinting/pycups/
Source0:            https://github.com/OpenPrinting/pycups/releases/download/v%{version}/pycups-%{version}.tar.gz

Packager:           NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:             NiceSOFT
Distribution:       NiceOS.Core
BugURL:             https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:       cups-devel
BuildRequires:       gcc
BuildRequires:       git
BuildRequires:       make
BuildRequires:       python3-devel
BuildRequires:       python3-setuptools

%description
This package provides Python bindings for the CUPS API, known as pycups. It was
originally written for use with system-config-printer, but can be used by other
applications that need access to CUPS functionality.

%description -l ru
Пакет предоставляет Python-привязки к API CUPS (pycups). Изначально он был
написан для system-config-printer, но также может использоваться и другими
программами, которым нужен доступ к возможностям CUPS.

%package doc
Summary:            Documentation for python-cups
Summary(ru):        Документация для python-cups

%description doc
Documentation for python-cups.

%description -l ru doc
Документация для python-cups.

%prep
%autosetup -S git -n pycups-%{version}

%build
%py3_build

%install
make install-rpmhook DESTDIR="%{buildroot}"
%py3_install

export PYTHONPATH=%{buildroot}%{python3_sitearch}
%{__python3} -m pydoc -w cups
%{_bindir}/mkdir html
%{_bindir}/mv cups.html html

%files
%license COPYING
%doc README NEWS TODO
%{python3_sitearch}/cups.cpython-3*.so
%{python3_sitearch}/pycups*.egg-info
%{_rpmconfigdir}/fileattrs/psdriver.attr
%{_rpmconfigdir}/postscriptdriver.prov

%files doc
%doc examples html

%changelog
* Wed Jan 21 2026 NiceOS Team <niceos@ncsgp.ru> - 2.0.4-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
