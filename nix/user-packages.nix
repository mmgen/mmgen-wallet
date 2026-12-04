# Nix environment user configuration for the MMGen Project
#
# In addition to setting new attributes, this file may be used to override the defaults
# in nix/packages.nix of the mmgen-wallet repository

{ pkgs, old_pkgs, python, bdir }:

rec {
    ### Set nixpkgs globally for the MMGen environment.
    ### If you set it, make sure to uncomment the python variable assignment below.
    # pkgs = import (bdir + /nixpkgs-26.11.nix) {};

    ### Set python version globally for the MMGen environment.
    ### Must be set if pkgs is set.
    # python = pkgs.python314;

    system-packages = with pkgs; {
        # monero-cli   = callPackage (bdir + /monero.nix) {};             # Monero daemon
        # go-ethereum  = go-ethereum;                                     # Geth
        # reth         = callPackage (bdir + /reth.nix) {};               # Rust Ethereum daemon
        # solc         = callPackage (bdir + /solc.nix) { old_pkgs=old_pkgs; }; # Solidity compiler
        # litecoin     = callPackage (bdir + /litecoin.nix) {};           # Litecoin daemon
        # bitcoin-cash = callPackage (bdir + /bitcoin-cash-node.nix) {};  # Bitcoin Cash Node daemon
        # vanitygen    = callPackage (bdir + /vanitygen-plusplus.nix) {}; # test suite
        # zcash-mini   = callPackage (bdir + /zcash-mini.nix) {};         # ZEC (test suite)

        ### For development with --pure (add/remove packages for your setup):
        # neovim       = old_pkgs.neovim;
        # neovim-qt    = old_pkgs.neovim-qt;
        # rxvt-unicode = rxvt-unicode;
        # which        = which;
        # ctags        = universal-ctags;
        # xclip        = xclip;
        # ruff         = ruff;
        ## ruff         = callPackage (bdir + /ruff.nix) {};
        # perl         = perl;
        # netcat       = netcat-openbsd;
        # jq           = jq;
        # ed           = ed;
        # rsync        = rsync;
        # pandoc       = pandoc;
        # gnupg        = gnupg;
        # iproute2     = iproute2;
        # tinyxxd      = tinyxxd;
        # ranger       = ranger;
        # hostname     = hostname;

        ### For test suite with --pure:
        # openssh      = openssh;
    };

    python-packages = with python.pkgs; {
        # monero        = callPackage (bdir + /monero-python.nix) {}; # test suite
        # pysocks       = pysocks;       # XMR
        # eth-keys      = eth-keys;      # ETH, ETC (test suite)
        # pydantic      = pydantic;      # eth-keys
        # pure-protobuf = pure-protobuf; # THORChain
        ## bip-utils    = bip-utils;     # scripts/create-bip-hd-chain-params.py
        # pyaes         = pyaes;         # developer testing
    };
}
