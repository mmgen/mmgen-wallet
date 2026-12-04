import (
    fetchGit {
        url = "https://github.com/NixOS/nixpkgs.git";
        # url = /path/to/repo/nixpkgs-26.11.git;
        ref = "release-26.11";
        rev = "f1fdab2afde4f1368f1d5bc8b716023c5756816e";
        shallow = true;
    }
)
