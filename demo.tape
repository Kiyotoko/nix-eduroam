Require nix

# Where should we write the GIF?
Output demo.gif

Set FontSize 25
Set Width 1450
Set Height 650

# Type a command in the terminal.
Type "nix run 'github:Kiyotoko/nix-eduroam'"
Sleep 0.5s
Enter

# Enter institution
Wait /institution/
Sleep 1s
Type "Leipzig"
Enter

Wait /option/
Sleep 1s
Type "3"
Sleep 1s
Enter

Wait /option/
Sleep 1s
Type "2"
Sleep 1s
Enter

Sleep 5s
