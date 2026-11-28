# Nix Eduroam

Install Eduroam on NixOS. This script will use the official Eduroam API to fetch your institutions and profiles, find the correct installer and run it with all required packages.

![Demo](./demo.gif)

## Quickstart

Execute the script from GitHub directly:

```sh
nix run 'github:Kiyotoko/nix-eduroam
```

This script will ask you some questions, like the name of your institution and the profile you want to use.

## Advanced Usage

Specify the institution:

```sh
nix run 'github:Kiyotoko/nix-eduroam' -- --institution "Uni Leipzig"
```

Specify the institution and profile:

```sh
nix run 'github:Kiyotoko/nix-eduroam' -- --institution "Uni Leipzig" --profile "intern"
```

Check the installer against a sha256 hash. This will cancel the installer if the actual hash differs from the expected one:

```sh
nix run 'github:Kiyotoko/nix-eduroam' -- --expected-hash 7a4640b41da888070a2d953cb7b15cba725574b80d13d6294992535c6091e616
```

Don't run the installer:

```sh
nix run 'github:Kiyotoko/nix-eduroam' -- --dry-run
```

Directly specify the profile id without searching for it:

```sh
nix run 'github:Kiyotoko/nix-eduroam' -- --profile-id 12345
```
