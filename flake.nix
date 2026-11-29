{
  inputs = {
    nixpkgs.url = "github:nixos/nixpkgs/nixos-25.05";
    flake-utils.url = "github:numtide/flake-utils";
  };

  outputs = { nixpkgs, flake-utils, ... }:
    flake-utils.lib.eachDefaultSystem (system:
      let
        pkgs = import nixpkgs { inherit system; };
        lib = nixpkgs.lib;
        bi = [ pkgs.python313 ];
        devDependencies = [ pkgs.nixfmt-rfc-style pkgs.uv pkgs.ruff pkgs.black pkgs.vhs ];
      in {
        packages = rec {
          default = edu;

          edu = pkgs.python313.pkgs.buildPythonPackage {
            pname = "edu";
            version = "0.1.0";

            src = ./.;
            format = "pyproject";

            nativeBuildInputs = [ pkgs.python313Packages.uv-build ];

            buildInputs = bi;

            propagatedBuildInputs = [
              pkgs.python313Packages.requests
              pkgs.python313Packages.dbus-python
            ];

            meta = {
              homepage = "https://github.com/Kiyotoko/nix-eduroam";
              license = lib.licenses.eupl12;
              platforms = lib.platforms.all;
            };
          };
        };
        devShells.default = pkgs.mkShell {
          buildInputs = bi ++ devDependencies;

          env = {
            UV_NO_SYNC = "1";
            UV_PYTHON = "${pkgs.python313}/bin/python";
            UV_PYTHON_DOWNLOADS = "never";
          };

          shellHook = ''
            unset PYTHONPATH
          '';
        };
      });
}
