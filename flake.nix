{
  description = "Python dev env for animal image search";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
  };

  outputs = { self, nixpkgs }:
  let
    system = "x86_64-linux";
    pkgs = import nixpkgs { inherit system; };
    pythonEnv = pkgs.python312.withPackages (ps:
      with ps; [
        pip
        numpy
        psycopg2
        scikit-image
        opencv4
        pyqt6
        tqdm
        pgvector
        rembg
        pillow
        onnxruntime
        scikit-learn
        joblib
      ]
    );
  in
  {
    devShells.${system}.default = pkgs.mkShell {
      packages = [
        pythonEnv
        pkgs.libGL
        pkgs.glib
      ];

      shellHook = ''
        echo "Python environment ready: $(python --version)"
      '';
    };
  };
}