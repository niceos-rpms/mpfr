Name:           mpfr
Version:        4.2.2
Release:        1%{?dist}

Summary:        The MPFR Library for arbitrary precision arithmetic
Summary(ru):    Библиотека MPFR для арифметики произвольной точности

License:        LGPL-3.0-or-later
URL:            https://www.mpfr.org/
Source0:        https://ftp.gnu.org/gnu/mpfr/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Requires:       gmp

%description
MPFR is a library for multiple-precision floating-point computations with
correct rounding. It provides well-defined semantics for arithmetic operations
and a wide range of mathematical functions, making it suitable for scientific
and engineering applications that require high numerical reliability.

%description -l ru
MPFR — библиотека для вычислений с вещественными числами произвольной точности с
гарантированно корректным округлением. Она предоставляет определённую семантику
арифметических операций и набор математических функций и подходит для научных и
инженерных задач, где требуется высокая надёжность вычислений.

%package devel
Summary:        Development files for the MPFR library
Summary(ru):    Файлы для разработки с библиотекой MPFR
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
This package contains header files, pkg-config metadata, and development
symlinks needed to build software using MPFR.

%description -l ru -n %{name}-devel
Пакет содержит заголовочные файлы, данные pkg-config и ссылки для разработки,
необходимые для сборки программ, использующих MPFR.

%prep
%autosetup -p1

%build
%configure \
    --enable-thread-safe \
    --docdir=%{_docdir}/%{name}-%{version} \
    --disable-silent-rules \
    --disable-static
%make_build

%install
%make_install %{?_smp_mflags}
make install-html
rm -rf %{buildroot}%{_infodir}

%check
%make_build check

%post   -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%{_libdir}/libmpfr.so.*

%files devel
%{_includedir}/*
%{_libdir}/libmpfr.so
%{_libdir}/pkgconfig/*
%{_docdir}/%{name}-%{version}/*

%changelog
* Tue Jan 07 2025 NiceOS Team <niceos@ncsgp.ru> - 4.2.2-1
- Initial build for NICE OS
  Первая сборка для НАЙС.ОС
