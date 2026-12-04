{
    lib,
    pkgs,
}:

pkgs.rustPlatform.buildRustPackage rec {
    pname = "reth";
    version = "2.11.0";
    commitHash = "b9abbcc1b982755baa9021e6874e2e58936ca65f";
    cargoHash = "sha256-jLupFbptiNn9KpGj+fZSRBzwuUeVSMCxj0wpB5XyKng=";

    src = fetchGit {
        url = "https://github.com/paradigmxyz/reth";
        # url = /path/to/repo/reth;
        ref = "refs/tags/v${version}";
        shallow = true;
    };

    doCheck = false;
    doInstallCheck = false;

    nativeBuildInputs = [
        pkgs.perl
        pkgs.clang
        pkgs.libclang
        pkgs.rustc
        pkgs.cargo
        pkgs.pkg-config
        pkgs.m4
    ];

    buildInputs = [
        pkgs.aws-lc
        pkgs.zstd
    ];

    patchPhase = ''
        sed -e '/"jemalloc"/s/jemalloc/snmalloc/;/"jit"/d' -i bin/reth/Cargo.toml
    '';

    env.LIBCLANG_PATH = pkgs.libclang.lib  + "/lib/";
    env.RUST_BACKTRACE = 1;

    env.VERGEN_GIT_DESCRIBE = "v${version}-nix";
    env.VERGEN_GIT_SHA = commitHash;
    env.VERGEN_GIT_DIRTY = "false";

    meta = with lib; {
        description = "Rust Ethereum daemon";
        homepage = "https://github.com/paradigmxyz/reth";
        license = licenses.mit;
        mainProgram = "reth";
    };
}
