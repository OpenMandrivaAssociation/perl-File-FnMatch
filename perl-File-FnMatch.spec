%define modname	File-FnMatch
Summary:	Simple filename and pathname matching
Name:		perl-%{modname}
Version:	0.02
Release:	26
License:	GPLv2+ or Artistic
Group:		Development/Perl
Url:		https://search.cpan.org/~mjp/%{modname}-%{version}/FnMatch.pm
Source0:	http://search.cpan.org//CPAN/authors/id/M/MJ/MJP/File-FnMatch-0.02.tar.gz
BuildRequires:	make
BuildRequires:	perl(Test)
BuildRequires:	perl-devel

%description
File::FnMatch::fnmatch() provides simple, shell-like pattern matching.

Though considerably less powerful than regular expressions, shell patterns
are nonetheless useful and familiar to a large audience of end-users.

%prep
%setup -qn %{modname}-%{version}

%build
%__perl Makefile.PL INSTALLDIRS=vendor <<EOF
EOF
%make

%check
%make test

%install
%makeinstall_std

%files
%doc Changes README
%{perl_vendorarch}/*
%{_mandir}/man3/*

