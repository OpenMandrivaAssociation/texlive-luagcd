%global tl_name luagcd
%global tl_revision 76790

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.1
Release:	%{tl_revision}.1
Summary:	Computation of gcd of integers inside LaTeX using Lua
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/luatex/latex/luagcd
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/luagcd.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/luagcd.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
Using Lua, the luagcd package is developed to find the greatest common
divisor (gcd) of integers in LaTeX. The package provides commands to
obtain step-by-step computation of gcd of two integers by using the
Euclidean algorithm. In addition, the package has the command to express
gcd of two integers as a linear combination. The Bezout's Identity can
be verified for any two integers using commands in the package. No
particular environment is required for the use of commands in the
package. It is written in Lua, and the TeX file has to be compiled with
the LuaLaTeX engine.

