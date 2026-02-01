# core/engine.py
from colorama import init, Fore, Style  # type: ignore

from modules.windows.demo_module import DemoModule

init(autoreset=True)


def _banner() -> None:
    print(Fore.CYAN + Style.BRIGHT + "[Windows Security Hardener]")


def _get_modules():
    # later you’ll auto-discover modules; for now, just return a list
    return [DemoModule()]


def handle_scan(args) -> None:
    _banner()
    print(Fore.GREEN + "Running scan...")
    for module in _get_modules():
        result = module.discover_state()
        print(Fore.YELLOW + f"- {module.name}: {result.get('details')}")


def handle_enforce(args) -> None:
    _banner()
    level = args.level
    print(Fore.GREEN + f"Enforcing security baseline at level {level}...")
    for module in _get_modules():
        result = module.enforce(level)
        print(Fore.YELLOW + f"- {module.name}: {result.get('details')}")


def handle_rollback(args) -> None:
    _banner()
    print(Fore.RED + "Rolling back modules...")
    for module in _get_modules():
        result = module.rollback()
        print(Fore.YELLOW + f"- {module.name}: {result.get('details')}")
