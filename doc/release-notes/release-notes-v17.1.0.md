### MMGen Wallet Version 17.1.0 Release Notes

This security upgrade release closes two medium-severity vulnerabilities in
addition to those fixed by the previous point release.

The vulnerabilities could allow an attacker with access to the online machine
to craft a malicious transaction with an increased fee, thereby causing loss
of funds.  More detailed information can be found in the commit messages of the
fixes.

All users are strongly advised to upgrade and read the updated NETWORK SECURITY
section of the ‘mmgen-autosign’ help screen.

Credit goes to @MrHodlX [Github] and his LLM agents for discovering these bugs,
as well as the ones fixed in the previous release.

#### Important security fixes:

 - 9c793a0a check input amounts before signing
 - deefebf7 check transaction fee before signing

#### Other features and improvements:

 - 91d94a38 1384980e 1a0f273d XMR compat: optimize tracking wallet refresh

Python requirement: >= 3.11 (tested on 3.11, 3.12, 3.13, 3.14 and 3.15)

This release has been tested on the following platforms:

    NixOS 26.11 / x86_64 + `nix-shell --pure nix`
    Debian 13 (Trixie) / x86_64 + `nix-shell --pure nix`
    Arch Linux 2026-12-02 [Python 3.14.10] / x86_64
    Debian 14 (Forky) [Python 3.14.6] / x86_64
    Debian 13 (Trixie) [Python 3.13.3] / x86_64 (+)
    Debian 12 (Bookworm) [Python 3.11.2] / x86_64
    Debian 13 (Trixie) [Python 3.15.2 free-threaded] / x86_64 (++)
    Ubuntu 26.04 (Resolute) [Python 3.14.4] / x86_64
    Ubuntu 24.04 (Noble) [Python 3.12.3] / x86_64
    Radxa Debian 12 (Bookworm) [Python 3.11.2] / Radxa Rock 5B [arm64] (*, **)
    Armbian Debian 13 (Trixie) / Nano Pi M6 [arm64] (**, +)
    Armbian Debian 13 (Trixie) / Banana Pi F3 [riscv64] (***, +, +++)
    Windows 11 Enterprise / MSYS2 2026-06-11 (Python 3.14.7) / x86_64 [qemu] (no Reth)
    macOS 13.7.6 (Ventura) / Homebrew 7.0.12 (Python 3.15.2, Bash 5.3.9) / x86_64 [qemu]

    Notes:

    *, **, ***, +, ++, +++ (see notes to release 16.2.0)

and with the following coin daemon versions:

    Bitcoin Core 31.3
    Bitcoin Cash Node 29.2
    Litecoin Core 0.21.5.8
    Monero CLI 0.18.5.4
    Go Ethereum (Geth) 1.17.10
    Rust Ethereum (Reth) 2.11.0 (2.2.0 on macOS)
    Parity Ethereum 2.7.2

Solc 0.8.26 or newer is required for ERC20 token contract creation

Coin address generation has been additionally tested using the following
reference tools:

    * (see reference tools list to release 16.2.0)
