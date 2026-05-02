%global debug_package %{nil}

# RU: Директория для плагинов Docker CLI.
# EN: Directory for Docker CLI plugins.
%global plugins_dir %{_libexecdir}/docker/cli-plugins

Name:           docker-compose
Version:        2.39.4
Release:        1%{?dist}
Summary:        Multi-container application orchestration for Docker (Compose V2)
Summary(ru):    Оркестрация многоконтейнерных приложений для Docker (Compose V2)
License:        Apache-2.0
URL:            https://github.com/docker/compose
Source0:        https://github.com/docker/compose/archive/refs/tags/v%{version}.tar.gz#%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  ca-certificates
BuildRequires:  go

%description
Docker Compose (v2) is a Docker CLI plugin that adds the "docker compose" subcommand.

With Docker Compose you can:
- define multi-container applications in a Compose YAML file;
- start and stop the whole application with a single command;
- reuse the same setup for development, testing, and production.

It can also run in compatibility mode as the "docker-compose" command.

%description -l ru
Docker Compose (версия 2) — это плагин для Docker CLI, который добавляет подкоманду "docker compose".

С помощью Docker Compose можно:
- описывать многоконтейнерные приложения в YAML-файле Compose;
- управлять запуском и остановкой приложения одной командой;
- переносить окружение разработки, тестирования и продакшена.

Также доступен режим совместимости с отдельной командой "docker-compose".

%prep
%autosetup -p1 -n compose-%{version}

%build
export CGO_ENABLED=0
export GO111MODULE=on
export GOPROXY=https://proxy.golang.org,direct
%make_build VERSION=%{version} build

%install
install -D -p -m 0755 ./bin/build/%{name} %{buildroot}%{_bindir}/%{name}

mkdir -p %{buildroot}%{plugins_dir}
ln -srv %{buildroot}%{_bindir}/%{name} %{buildroot}%{plugins_dir}/

# RU: Документация и файлы лицензирования устанавливаются как %doc/%license.
# EN: Documentation and licensing files are installed for %doc/%license.
for f in LICENSE NOTICE README.md; do
    install -D -p -m 0644 "$f" "%{name}-docs/$f"
done

%check
ver="$(
    %{buildroot}%{_bindir}/%{name} docker-cli-plugin-metadata \
        | awk '{ gsub(/[",:]/,"")}; $1 == "Version" { print $2 }'
)"; \
test "$ver" = %{version} \
    && echo "PASS: %{name} version OK" \
    || (echo "FAIL: %{name} version ($ver) не совпала с %{version}" && exit 1)

%files
%license %{name}-docs/LICENSE
%doc %{name}-docs/NOTICE
%doc %{name}-docs/README.md
%{_bindir}/%{name}
%{plugins_dir}/%{name}

%changelog
* Sat May 02 2026 NiceOS Team <support@niceos.ru> - 2.39.4-1
- EN: * Update docker-compose to 2.39.4.
- Refresh upstream source archive and package metadata.
- Include upstream fixes for `volume ls`, TLS `build with bake`, and piped-stdin `run` TTY handling.
- RU: * Обновлён docker-compose до 2.39.4.
- Обновлены upstream-исходники и метаданные пакета.
- Включены исправления upstream для `volume ls`, `build with bake` через TLS и поведения `run` при piped stdin.


* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 2.39.2-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
