{
    lib,
    buildPythonPackage,
    fetchFromGitHub,
    pycryptodomex,
    pysocks,
    pynacl,
    requests,
    six,
    varint,
    pytestCheckHook,
    pytest-cov-stub,
    responses,
}:

buildPythonPackage rec {
    pname = "monero";
    version = "1.1.1";
    format = "setuptools";

    src = fetchGit {
        url = "https://github.com/monero-ecosystem/monero-python";
        # url = /path/to/repo/monero-python;
        ref = "refs/tags/v${version}";
        shallow = true;
    };

    pythonRelaxDeps = [ "pynacl" ];
    pythonRemoveDeps = [ "ipaddress" ];

    pythonImportsCheck = [ "monero" ];

    propagatedBuildInputs = [
        pycryptodomex
        pynacl
        pysocks
        requests
        six
        varint
    ];

    nativeCheckInputs = [
        pytestCheckHook
        pytest-cov-stub
        responses
    ];

    meta = {
        description = "Comprehensive Python module for handling Monero";
        homepage = "https://github.com/monero-ecosystem/monero-python";
        license = lib.licenses.bsd3;
        maintainers = with lib.maintainers; [ prusnak ];
    };
}
