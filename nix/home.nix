{ config, pkgs, lib, gpu, inputs, ... }:
let
  glhost = inputs.nix-gl-host.packages.${pkgs.system}.default;
  wrapNvidia = drv: pkgs.symlinkJoin {
    name = "${drv.name}-nixglhost"; paths = [ drv ]; nativeBuildInputs = [ pkgs.makeWrapper ];
    postBuild = ''for b in $out/bin/*; do t=$(readlink -f "$b"); rm "$b"; makeWrapper ${glhost}/bin/nixglhost "$b" --add-flags "$t"; done'';
  };
  # GPU-dependent GL wrapper (spec D2): nvidia → nix-gl-host, mesa → nixGL, nixos → none.
  gl = drv:
    if gpu == "nvidia" then wrapNvidia drv
    else if gpu == "mesa" then config.lib.nixGL.wrap drv
    else drv;
  # Compat names: nixpkgs renamed swww → awww (live scripts/hypr config still call swww*). Remove once the
  # configs migrate. Zen's own compat names live in zen.nix.
  compat = pkgs.runCommand "dots-compat-links" { } ''
    mkdir -p $out/bin
    ln -s ${pkgs.awww}/bin/awww $out/bin/swww
    ln -s ${pkgs.awww}/bin/awww-daemon $out/bin/swww-daemon
    ln -s ${pkgs.go-task}/bin/task $out/bin/go-task
  '';
  # Browser policies (spec D3, R11/R17): aw-watcher-web force-install for aether, plus the private-browsing
  # keys from /etc/firefox/policies/policies.json, which applies to stock Firefox only. Zen: zen.nix.
  awWatcher.ExtensionSettings."{ef87d84c-2127-493f-b952-5b4e744245bc}" = {
    installation_mode = "force_installed";
    install_url = "https://addons.mozilla.org/firefox/downloads/latest/aw-watcher-web/latest.xpi";
  };
  aether = gl (pkgs.aether.override {
    extraPolicies = awWatcher // { DisablePrivateBrowsing = true; PrivateBrowsingModeAvailability = 1; };
  });
  # brotab 1.5.0: the mediator routes /move_tabs/<query_info> to move_tabs(move_triplets), so every `bt move`
  # fails with a 500.
  brotab = pkgs.brotab.overridePythonAttrs (old: {
    postPatch = (old.postPatch or "") + ''
      substituteInPlace brotab/mediator/http_server.py \
        --replace-fail "'/move_tabs/<query_info>'" "'/move_tabs/<move_triplets>'"
    '';
  });
  # Personal machines only: everything here is left out on orgManaged machines (company IT owns them).
  # run_onchange_before_10-nix exports DOTS_ORG_MANAGED=1 there and evaluates with --impure; NixOS and plain
  # `nix eval` see no variable, so they get the personal set. This is the ONLY place that reads the variable.
  personalOnly = lib.optionals (builtins.getEnv "DOTS_ORG_MANAGED" != "1") (with pkgs; [
    # chat
    (gl legcord) (gl beeper) (gl telegram-desktop) zapzap nchat tg
    (weechat.override { configure = { availablePlugins, ... }: { scripts = [ weechatScripts.wee-slack ]; }; })
    # media
    (gl blender) (gl mpv) (gl obs-studio) (gl kdePackages.kdenlive) (gl krita) (gl gimp3) (gl inkscape) (gl handbrake) cava
    # secrets / remote access (+ triage add_dots_personal: autossh for reverse-tunnel.service, sshfs, qrencode)
    age cloudflared sshpass autossh sshfs qrencode
  ] ++ lib.optional (gpu == "nvidia") cudaPackages.cudatoolkit);
in {
  imports = [ ./zen.nix ./secrets.nix ];
  home.stateVersion = "25.11";
  programs.home-manager.enable = true;
  targets.genericLinux.enable = gpu != "nixos";
  targets.genericLinux.nixGL = lib.mkIf (gpu == "mesa") { packages = inputs.nixgl.packages; defaultWrapper = "mesa"; };
  fonts.fontconfig.enable = true;
  home.packages = with pkgs; [
    # --- desktop / session / scripts ---
    # NVIDIA (non-NixOS) runs the distro Hyprland: Nix's cannot load the host GBM backend (start-hyprland-dots)
  ] ++ lib.optional (gpu != "nvidia") (gl hyprland)
  # the tracking/data CLI (nix/pkgs/dots-overview); guarded so a tree without it still evaluates
  ++ lib.optional (pkgs ? dots-overview) pkgs.dots-overview ++ [
    hypridle hyprpolkitagent xdg-desktop-portal-hyprland hyprpicker
    waybar swaynotificationcenter swayosd awww (gl ghostty) chafa otter-launcher clipse yazi ffmpegthumbnailer unar file fd
    # Quickshell desktop (`dots-shell use quickshell`); (gl ...) because this machine is nvidia
    (gl quickshell) matugen gowall cliphist
    grim slurp wl-clipboard playerctl brightnessctl networkmanagerapplet bluetuith libnotify papirus-icon-theme phosphor-icon-theme dots-icon-font
    (lib.hiPrio taskwarrior3) timewarrior taskwarrior-tui aw-server-rust awatcher dotsAdhanPython timetrack model-bench
    zsh antidote starship zoxide fzf eza bat ripgrep jq gh neovim git chezmoi
    tmux dotsTmuxPluginFarm inputs.herdr.packages.${pkgs.system}.default
    kubectl k9s openssh bats yq-go
    nerd-fonts.jetbrains-mono jetbrains-mono bricolage-grotesque noto-fonts noto-fonts-color-emoji
    kdePackages.breeze kdePackages.breeze-icons

    # --- owner picks (addendum) ---
    # browsers / chat / mail
    aether compat (gl google-chrome) (gl brave) brotab (gl slack) teams-for-linux thunderbird
    # work mail in the terminal (dots-mail): encrypted store, OAuth2, sync, push, index, client.
    # isync needs the XOAUTH2 SASL plugin for Microsoft 365; it is off by default upstream.
    (isync.override { withCyrusSaslXoauth2 = true; }) pizauth goimapnotify gocryptfs libsecret notmuch afew aerc dots-inbox
    # calendar / tasks / sync
    gcalcli gnome-calendar khal tasksh python3Packages.bugwarrior taskchampion-sync-server
    kdePackages.kdeconnect-kde hypr-kdeconnect-fix hyprcapture argonaut
    # containers
    buildah skopeo dive
    # CLI utilities
    p7zip ast-grep buf doxygen ffmpeg glslang imagemagick ipmitool lm_sensors pandoc
    qalculate-gtk restic yt-dlp zip unzip glow kcat grass-sass
    wordnet   # launcher Dictionary mode (dots-launch-dict)
    python3Packages.trafilatura python3Packages.courlan python3Packages.htmldate
    # disks, filesystems, boot media, hardware (triage add_dots_all)
    exfatprogs hfsprogs mtools mtdutils lsscsi db cramfsswap ncompress arj syslinux iucode-tool rdma-core pahole
    libguestfs-with-appliance guestfs-tools hivex
    # desktop
    kdePackages.qtstyleplugin-kvantum pavucontrol kdePackages.qt6ct yad wlogout swappy nwg-displays rofi
    # editors
    drawio obsidian vscode
    # git
    delta lazygit lefthook
    # kubernetes / cloud / IaC
    # ansible comes from dotsAdhanPython (pkgs/overlay.nix), not from here -- see the note there
    actionlint ansible-lint awscli2 azure-cli cntb cilium-cli crane crossplane-cli dbmate devpod distrobox
    docker-client docker-compose kubernetes-helm kapp kbld kcl kind kubeconform kubectx kustomize
    lens minio-client molecule packer postgresql powershell qemu redis sqlite stern talhelper talosctl terraform
    duckdb   # observability: SQL in place over the JSONL/SQLite stores (research 28, phase 1)
    # languages & toolchains
    bun check-jsonschema clang cmake deno go golangci-lint gopls go-tools llvm
    lua luarocks (lib.lowPrio luajit) meson ninja nodejs_24 pipx pnpm ruff rustup shellcheck shfmt uv yamllint
    # media
    loupe font-manager
    # office
    hoppscotch libreoffice-fresh
    # secrets
    cosign gnupg vault kubeseal seahorse gnome-keyring sops step-cli
    # security
    binwalk conftest hadolint syft testdisk tflint trivy gitleaks scrub bpftrace bcc
    # ssh & network
    iperf3 mosh nmap nettools traceroute whois wireguard-tools wireshark
    # TUIs
    btop duf dust fastfetch lazydocker
    # AI
    claude-code codex
  ] ++ (if gpu == "nvidia" then [ pkgs.ollama-cuda ] else [ pkgs.ollama ])
    ++ personalOnly;
}
