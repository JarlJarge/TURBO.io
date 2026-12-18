![Jarl Jarge's TurboLinux for All: An Essential No Nonsense Guide to Linux, Privacy, Security, and a single dash of AI](assets/banner.svg)

# Jarl Jarge's TurboLinux for All: An Essential No Nonsense Guide to Linux, Privacy, Security, and a single dash of AI

**Read it as a web page:** https://jarljarge.github.io/TURBO.io/

This is for anyone tired of nonsense costing you money, time, and grief. There is a better way. It's my way. I pity no fool who don't use the best tool! Now listen up.

Maybe you're tired of Windows spying on you, failing on you, or running like molasses down a frozen mountainside. Maybe you've got a beautiful MacBook Pro with plenty of RAM, a great processor and a gorgeous screen that Apple has stopped sending security updates to.

This is all you need to get started, whether you're a home user, a power user, a small business, or one of those cats or dogs that has evolved to hear memory module frequency fluctuations and knows your system is suboptimal.

I wrote the Linux guide I wish someone had handed me when I started wondering if DOS was the end all be all in my early youth. You copy a command, paste it and watch it work, and then I tell you why it worked.

It covers a daily desktop, a small server, and running a small business on free software. I've spent a career in DevOps, technology and operations change management, so I know where to go and what you can skip.

You don't have to read it in order and you don't need to know how to code. Jump to whatever solves today's problem. Back up first and there's nothing in here you can't undo.

### Why should I listen to this Bozo, you may ask yourself?

Because I care about four things, and every section in here serves at least one of them.

- **Personal liberty.** Your computer should do what you tell it and nothing else. No account you're forced to make, no data sent home, no updates that install when someone else decides, and code you're allowed to read. The privacy, permissions, Pi-hole and remote access sections are all about that.
- **Maximum utility.** Get everything out of what you already have. Nearly everything a small business pays for per seat has a free open-source version, and once you add AI one person can set up what used to take a department.
- **Ending toxic throwaway culture.** Most computers get thrown out because the software stopped being supported and not because the hardware stopped working. Linux will keep a ten year old laptop patched and useful, a used ThinkPad beats most new machines for the money, and a multimeter fixes more than a credit card does.
- **"Misc."** The stuff that's just fun. Omarchy, mesh radios, a pocket computer you program yourself. You don't need a reason.

When I say AI I mean coding assistants plus both kinds of model. Free local ones that run on the machine you already own, and a frontier one (I use Claude) as air support for the hard jobs. Section 7 covers all of it.

How this guide works:

- Copy and paste beats clicking around. Every step goes straight into a terminal.
- Use what Linux already comes with before installing more.
- Keep every setup small enough that you can read it and know what it does.
- After every change, run a command that proves it worked.

If you've never used a terminal, it's a text box that does what you type. You open it, paste the command and press Enter. When a command starts with `sudo` it's asking to run as the administrator so it will ask for your password.

Written for Fedora (desktop) and Ubuntu 24.04 LTS (server). Anywhere you see `example.com`, `USER` or `SERVER_IP`, swap in your own.

## Contents

1. [Windows, macOS and Linux compared](#1-windows-macos-and-linux-compared)
2. [From bare metal to you: the kernel, root, user space and permissions](#2-from-bare-metal-to-you-the-kernel-root-user-space-and-permissions)
3. [Read what you paste: how commands are written](#3-read-what-you-paste-how-commands-are-written)
4. [Desktop setup (Fedora)](#4-desktop-setup-fedora)
5. [Omarchy, become hackerman just like on TV!](#5-omarchy-become-hackerman-just-like-on-tv)
6. [Privacy](#6-privacy)
7. [AI on Linux: local models, frontier models and coding assistants](#7-ai-on-linux-local-models-frontier-models-and-coding-assistants)
8. [Network-wide DNS filtering with Pi-hole](#8-network-wide-dns-filtering-with-pi-hole)
9. [Server setup (Ubuntu)](#9-server-setup-ubuntu)
10. [Remote access with Tailscale and RustDesk](#10-remote-access-with-tailscale-and-rustdesk)
11. [Git, Docker and Kubernetes in plain words](#11-git-docker-and-kubernetes-in-plain-words)
12. [Programming languages in plain words: C, Rust, Python, Node.js](#12-programming-languages-in-plain-words-c-rust-python-nodejs)
13. [Hands-on hardware to learn with](#13-hands-on-hardware-to-learn-with)
14. [Small business use cases with Claude and FOSS](#14-small-business-use-cases-with-claude-and-foss)
15. [Troubleshooting](#15-troubleshooting)
16. [Checklists](#16-checklists)
17. [Further reading](#17-further-reading)

---

## 1. Windows, macOS and Linux compared

One chart, five columns. Linux comes in flavours called distributions ("distros"). These three suit different people.

| | Windows 11 | macOS | Arch Linux | Debian | Fedora |
| --- | --- | --- | --- | --- | --- |
| **Cost of the system** | Paid license, usually hidden in the PC price | Free, but only with Apple hardware | Free | Free | Free |
| **Runs on hardware you already own** | Only if it meets the TPM and CPU requirements, so many working PCs are excluded | Apple computers only | Almost any PC | Almost any PC, including very old ones | Almost any PC from the last 10+ years |
| **When the vendor stops supporting your machine** | You're told to buy a new one | You're told to buy a new one | Nothing happens and it keeps updating | Nothing happens and it keeps updating | Nothing happens and it keeps updating |
| **Can you read the source code** | No | Small parts only | Yes | Yes | Yes |
| **Data sent to the vendor by default** | Yes, and it can't be fully turned off on Home editions | Some, mostly optional | None | None | None |
| **Ads and upsells in the system** | Yes | Prompts for Apple's paid services | None | None | None |
| **Account required to use it** | Microsoft account pushed hard at setup | Apple account needed for most features | No | No | No |
| **Who decides when updates install** | Microsoft, with limited delay options | You, mostly | You | You | You |
| **Installing software** | Download installers from websites, or a store | App Store or downloads | One command (`pacman`), plus a huge community collection | One command (`apt`), very large tested collection | One command (`dnf`), large and current collection |
| **How new the software is** | Vendor's schedule | Vendor's schedule | Newest, continuously (rolling) | Older but very well tested | Recent, new release about every six months |
| **Stability** | Good | Very good | Good if you read before updating | Excellent, the default for servers | Very good |
| **Effort to set up** | Low | Lowest | High, you build it piece by piece | Low | Low |
| **Server use** | Paid server editions and per-user licenses | Not a server system | Possible, uncommon | The standard choice | Good, its relatives run much of enterprise Linux |
| **Virtual machines built in** | Hyper-V on Pro editions only | Basic framework, third-party apps for the rest | KVM, free | KVM, free | KVM, free |
| **Best for** | Windows-only business apps and games with anti-cheat | Creative suites and people already on Apple devices | Learners who want to understand every part | Servers, old hardware, set-and-forget machines | Daily desktop and development work |

### Where Windows and macOS are still the better tool

Linux isn't the answer to everything and I'm not going to pretend it is. These are the real gaps.

- Some commercial software has no Linux version: Adobe's suite, desktop Microsoft Office with every feature, some accounting and industry packages.
- Some games with kernel-level anti-cheat refuse to run on Linux.
- A new laptop's fingerprint reader, webcam or sleep behaviour sometimes needs fixing on Linux and just works on the system it shipped with.
- Macs are well built, and their hardware and software are tuned for each other.

The usual fix is one KVM virtual machine running Windows for the single app that needs it (see further reading), with everything else on Linux.

### Why Linux and FOSS are the better value

- The machine lasts as long as the hardware does. Support doesn't end because a vendor wants a sale. A PC that can't run Windows 11 runs Debian or Fedora for years more. That's money kept and e-waste avoided.
- No per-seat cost, at any size. The tenth computer and the hundredth cost the same as the first: nothing. The same holds for the server software, the database, the firewall, the remote desktop and the virtual machines in this guide.
- You can check what it does. The code is public. There's no hidden data collection or ads, and no feature gets removed by a remote update.
- Skills carry over. The commands in this guide work on a laptop, a Raspberry Pi, a cloud server and most of the internet's infrastructure. Time spent learning isn't lost when a vendor redesigns a menu.
- Nobody can take it away. There's no license key to expire, no account to get locked out of and no subscription that stops the software working.

### Picking a distribution

- New to Linux, want it to work today, use **Fedora**
- A server, an old machine, or something that must run untouched for years, use **Debian**
- Want to learn how the whole system fits together, use **Arch**, on a spare machine first

Ubuntu, used for the server sections of this guide, is built on Debian and uses the same commands.

---

## 2. From bare metal to you: the kernel, root, user space and permissions

A computer is a stack of layers and each one only talks to the layer next to it. Once you can picture the stack most of Linux stops being mysterious, because every error message is one layer telling you no.

![The layers of a computer from hardware up to you, with the kernel between user space and the hardware](assets/stack.svg)

### What happens when you press the power button

1. The hardware is the physical machine, which people call bare metal. On its own it does nothing.
2. Firmware is a small program stored on a chip on the motherboard. It's called UEFI on anything recent and BIOS on older machines. It checks that the memory and disks are there and then looks for something to boot.
3. The bootloader is what it finds. On most Linux systems that's GRUB, the menu you see for a couple of seconds at startup. Its whole job is to load the kernel into memory and hand over control.
4. The kernel takes over the machine. It finds every piece of hardware, loads drivers for them and mounts your disk.
5. The kernel starts exactly one program, which is systemd, and systemd starts everything else like networking, sound, the login screen and any servers you've installed.
6. You log in and get a desktop or a terminal, and now you're running programs as yourself.

You can look at each layer from the terminal.

```bash
uname -r                  # which kernel you're running
ps -p 1 -o comm=          # process number 1, should say systemd
systemd-analyze           # how long firmware, bootloader, kernel and services each took
systemctl --failed        # any service that didn't start
lsblk                     # the disks the kernel found
sudo dmesg | tail -20     # the kernel's own log
```

### The kernel

The kernel is the core of the operating system. When people say Linux, strictly speaking they mean the kernel, and everything else on top is other free software packaged with it.

It's the only program allowed to touch hardware. It does four jobs. It shares the CPU between every running program so they all get a turn, it hands out memory and keeps programs out of each other's memory, it reads and writes the disks, and it talks to every device through drivers.

No normal program can read the disk or send a network packet on its own. It has to ask the kernel, and that request is called a system call. The kernel checks whether the program is allowed and then either does it or refuses. That check is where permissions are enforced, which is why they can't be skipped.

### Kernel space and user space

These are the two sides of the line in the diagram.

Kernel space is where the kernel and its drivers run with full control of the machine. A bug here can crash the whole computer.

User space is where everything else runs, including your browser, your terminal, the desktop and system services. A program in user space is boxed in. It can only see its own memory and has to ask the kernel for anything outside it. When a program crashes in user space it dies alone and the rest of the system carries on, and that separation is a big part of why Linux servers stay up for years.

User space doesn't mean things owned by your user. Programs run by root are in user space too. The line is about what the processor allows the code to do, and who's logged in is a separate question.

### Root

Root is the administrator account. It exists on every Linux system, its user number is 0, and the kernel skips most permission checks for it. Root can read any file, stop any program, install anything and erase the disk.

Root is still in user space. It can't touch hardware directly any more than you can, but when root asks the kernel for something the kernel almost always says yes.

That's why you don't log in as root for daily work. Every program you start gets the powers of whoever started it, so a mistake or a bad download as root can damage the whole system, and the same mistake as a normal user can only damage that user's files.

### sudo

`sudo` runs one command as root and then drops back to being you. It asks for your own password, checks that you're on the list of people allowed to use it, and writes what you ran to the log.

```bash
whoami                    # your username
sudo whoami               # prints root, for this one command only
sudo -l                   # what you're allowed to run with sudo
```

On Fedora the people allowed to use sudo are in a group called `wheel`, and on Ubuntu and Debian the group is called `sudo`.

Type `sudo` in front of a command when it changes the system, like installing software or editing files under `/etc`. Leave it off for anything in your own home folder. If you find yourself putting `sudo` in front of a command to make an error go away, stop and read the error first, because it's usually telling you something true.

### Users and groups

Every person and every service gets its own user. Your web server runs as its own user and so does your database, so if one of them gets broken into the attacker gets that one user's access and not the whole machine.

A group is a list of users. Groups are how you give several people the same access without making them share an account.

```bash
id                        # your user, your number and your groups
groups                    # just the groups
getent passwd | wc -l     # how many users exist, most of them are services
```

### File permissions

![How to read a permission string: type, owner, group and everyone else, and the numbers they add up to](assets/permissions.svg)

Every file and folder has an owner, a group, and three sets of permissions. One set is for the owner, one is for the group, and one is for everybody else.

Each set is made of three switches.

| Letter | On a file | On a folder |
| --- | --- | --- |
| `r` read | Look at the contents | List what's inside |
| `w` write | Change the contents | Add, rename and delete things inside |
| `x` execute | Run it as a program | Go into it |

Run `ls -l` and you'll see them.

```
-rw-r--r--  1 jarl    staff  1200 Dec 17 10:00 notes.txt
drwxr-x---  2 jarl    staff  4096 Dec 17 10:00 private
```

Read the first column in pieces. The first character is `-` for a file or `d` for a folder. The next three are the owner's permissions, the three after that are the group's, and the last three are for everyone else.

So `notes.txt` is `rw-` for jarl who can read and change it, `r--` for the staff group who can only read it, and `r--` for everyone else who can also only read it. The `private` folder is `rwx` for jarl, `r-x` for staff who can look inside but can't change anything, and `---` for everyone else who are shut out.

### The numbers

People also write permissions as three digits. Read is worth 4, write is 2 and execute is 1, and you add them up for each set.

| Number | Means | Use it for |
| --- | --- | --- |
| `644` | Owner reads and writes, everyone else reads | Normal files |
| `600` | Owner reads and writes, nobody else gets anything | Private files like SSH keys |
| `755` | Owner does everything, everyone else can read and run | Programs, scripts and normal folders |
| `700` | Owner does everything, nobody else gets anything | Private folders |

If a guide tells you to use `777`, that gives everyone on the machine full control of the file. It makes the error go away and it's nearly always the wrong fix.

### Changing them

```bash
chmod 600 secrets.txt          # only I can read or change this
chmod +x backup.sh             # make a script runnable
chmod -R go-w shared/          # take write access away from group and others, whole folder
sudo chown jarl:staff file   # change the owner and the group
```

A script you just wrote won't run until you give it `x`. That's deliberate. Linux doesn't run a file just because of its name, so a download can't execute itself.

### Where things live

Permissions make more sense once you know who owns what.

| Path | What's there | Who can change it |
| --- | --- | --- |
| `/home/you` | Your files and your settings | You |
| `/etc` | System settings | Root |
| `/usr` and `/bin` | Installed programs | Root |
| `/var` | Logs, databases and website files | Root and the services that own them |
| `/tmp` | Scratch space, wiped on reboot | Anyone |
| `/root` | Root's own home folder | Root |
| `/boot` | The kernel and the bootloader | Root |
| `/dev` | Hardware, shown as files | Root, and groups for specific devices |

That last row explains a step from section 13. The serial port for a Meshtastic board shows up as a file in `/dev` owned by the `dialout` group, so adding yourself to that group is what lets you talk to the board without sudo.

### Reading "Permission denied"

When you see it, work through it in this order.

```bash
ls -l thefile             # who owns it and what are the permissions
id                        # who am I and what groups am I in
ls -ld thefolder          # do I have x on the folder it's in
```

Nearly every time the answer is one of four things. You aren't the owner, you aren't in the group, the folder above it is closed to you, or it's a system file and the command needs sudo.

On Fedora there's one more layer called SELinux, and on Ubuntu a similar one called AppArmor. They add rules on top of normal permissions, so a web server can be stopped from reading your home folder even when the file permissions would allow it. If the permissions look right and it's still denied, that's where to look next.

### The short version

- Hardware does the work, and the kernel is the only software that touches it.
- Everything else runs in user space and has to ask the kernel.
- The kernel says yes or no based on which user is asking and what the file's permissions are.
- Root gets a yes to almost everything, which is why you borrow it with sudo one command at a time.
- Every file has an owner, a group and read, write and execute switches for owner, group and everyone else.

---

## 3. Read what you paste: how commands are written

Copy and paste gets you started, but I don't want you pasting things you can't read. Every command in this guide follows the same few rules, and once you know them you can look at a line and tell what it's about to do before you press Enter. That's when you start to understand the power you wield through your keyboard.

![The parts of a command: sudo, the program, what to do, an option and the target, and two commands joined by a pipe](assets/command.svg)

### The shape of a command

Nearly every command is the same three things in the same order. First the program, then options that change how it behaves, then the thing you want it to work on.

```bash
ls -l /etc
```

`ls` is the program and it lists files. `-l` is an option that asks for the long, detailed version. `/etc` is the folder to list. Spaces separate the pieces, which is why a file name with a space in it needs quotes around it.

### Options

Options start with a dash and come in two styles that mean the same thing.

| Style | Example | Notes |
| --- | --- | --- |
| Short | `-y` | One dash and one letter |
| Long | `--refresh` | Two dashes and a whole word, easier to read |
| Combined | `-tlnp` | Several short ones squeezed together, the same as `-t -l -n -p` |
| With a value | `-p 8080:80` or `--name web` | The option is followed by what to set it to |

So `sudo dnf upgrade --refresh -y` reads as run the package manager as administrator, upgrade everything, refresh the list of what's available first, and answer yes when it asks.

### Paths

A path is the address of a file or folder.

| You see | It means |
| --- | --- |
| `/` | The very top of the system |
| `/etc/ssh/sshd_config` | A full address, starting from the top |
| `~` | Your home folder |
| `.` | The folder you're in right now |
| `..` | The folder one level up |
| `notes/todo.txt` | No slash at the front, so it starts from where you are |

Three commands cover getting around.

```bash
pwd              # where am I
ls               # what's here
cd Documents     # go into Documents, and plain cd takes you home
```

### The symbols

These are the characters that trip people up, and they're where most of the power is.

| Symbol | What it does | Example |
| --- | --- | --- |
| `\|` | Pipe. Sends the output of the left command into the right one | `ss -tlnp \| grep 443` |
| `>` | Writes output to a file and **replaces** what was there | `ls > files.txt` |
| `>>` | Adds output to the end of a file | `echo "done" >> log.txt` |
| `&&` | Runs the next command only if the first one worked | `sshd -t && systemctl reload ssh` |
| `;` | Runs the next command no matter what | `cd /tmp ; ls` |
| `*` | Wildcard, matches anything | `ls *.pdf` |
| `$NAME` | A variable, replaced with its value | `echo $HOME` |
| `$( )` | Runs the command inside and drops its output in place | `echo "Today is $(date)"` |
| `#` | Comment. Everything after it is a note for you and gets ignored | `ls -l   # long list` |
| `\` at the end of a line | The command continues on the next line | Used to keep long commands readable |
| `&` at the end | Runs it in the background and gives you the prompt back | `long-job &` |

The `&&` is why you see it all over this guide. `sshd -t && systemctl reload ssh` means test the SSH config, and reload SSH only if the test passed, so a typo can't take the server down.

### Quotes

- Double quotes keep spaces together and still fill in variables, so `echo "Home is $HOME"` prints your real home folder.
- Single quotes keep everything exactly as typed, so `echo 'Home is $HOME'` prints the dollar sign and the word.
- No quotes means the shell splits on every space, which is how `rm my file.txt` ends up trying to delete two files called `my` and `file.txt`.

### The block that writes a file

You'll see this pattern in the server and AI sections and it looks strange the first time.

```bash
sudo tee /etc/example.conf > /dev/null <<'EOF'
Setting one
Setting two
EOF
```

Everything between the two `EOF` markers gets written into the file named on the first line. `tee` is the program doing the writing, `sudo` is there because the file belongs to the system, and `> /dev/null` throws away the copy `tee` would otherwise print on screen. `/dev/null` is the system's bin, and anything sent there disappears.

The closing `EOF` has to sit on a line by itself. If the text you're writing happens to contain a line that says `EOF`, the block ends early and the shell tries to run the rest of your text as commands. It's an easy mistake to make, so pick a different marker word when it could clash.

### Asking a command what it does

You never have to guess. Every program explains itself.

```bash
ls --help           # short summary of the options
man ls              # the full manual, press q to leave
type ls             # what will actually run when I type this
which python        # where the program lives
```

When a guide hands you a command with options you don't recognise, look the options up before you run it. It takes thirty seconds and it's how you learn the system by using it.

### Keys worth knowing

| Key | What it does |
| --- | --- |
| `Tab` | Finishes the file or command name for you. Press it twice to see the choices |
| Up arrow | Brings back the last command |
| `Ctrl + R` | Search your command history by typing part of it |
| `Ctrl + C` | Stop whatever is running |
| `Ctrl + L` | Clear the screen |
| `Ctrl + D` | Log out or close the terminal |
| `Ctrl + Shift + V` | Paste into the terminal. Plain `Ctrl + V` doesn't work there |

Use Tab constantly. It saves typing, and if Tab won't complete a name the name is wrong, so you find the typo before you press Enter.

### Lines to slow down for

Read these twice when you see them, in this guide or anywhere else.

| You see | Why to slow down |
| --- | --- |
| `rm -rf` | Deletes a folder and everything in it with no bin and no undo. Check the path |
| `sudo` in front of anything | It now has the power to change the whole system |
| `>` pointing at a file you care about | It empties the file first |
| `curl ... \| sh` or `\| bash` | Downloads a script and runs it unseen. Download it and read it first, like this guide does |
| `dd` | Writes straight to a disk. The wrong disk name erases it |
| `chmod 777` | Gives everyone full control. It's almost never the right fix |
| A command you can't read at all | Look up each part with `--help`, or ask an AI model to explain it piece by piece, before you run it |

### Try reading one

Here's a line from the server section.

```bash
sudo sshd -T | grep -Ei '^(passwordauth|kbdinter|permitroot)'
```

Left of the pipe, run `sshd` as administrator with `-T`, which prints every setting it's using. Right of the pipe, `grep` keeps only the lines that match the pattern in quotes, `-E` lets the pattern use the `|` inside the quotes to mean "or", and `-i` ignores capital letters. So the whole line asks the SSH server for its settings and shows only the three about passwords and root. You just read it.

---

## 4. Desktop setup (Fedora)

### No spare machine, so buy a used ThinkPad

If you need a computer for this, don't buy new. Companies lease business laptops by the thousand and dump them after three or four years, so there's a steady supply of well built machines selling for a fraction of what they cost. The Lenovo ThinkPad T series is the one I'd point anyone to.

They're built for offices that drop them, so the cases and hinges hold up, and the keyboards are some of the best ever put on a laptop. Lenovo publishes the repair manual for every model, the bottom comes off with a screwdriver, and batteries, keyboards, screens and fans are cheap and easy to find. Lenovo certifies a lot of them for Linux and sends firmware updates through Linux's own update tool, so everything tends to work the first time you boot.

The **T480s** is where I'd start. It has an 8th generation Intel processor, which was the first of these thin laptops with four cores and is still plenty for everyday work, coding, a couple of virtual machines and a small local AI model. It's light at around 1.3 kg, charges over USB-C, has Thunderbolt and takes a fast NVMe drive. The battery is inside but you can replace it once the back cover is off.

Here's how the family lines up.

| Model | Year | Why you'd pick it | Watch for |
| --- | --- | --- | --- |
| T480s | 2018 | Thin, light, cheap, and enough power for most people | Part of the memory is soldered, with one open slot |
| T480 | 2018 | Two memory slots and a battery you can swap without opening it | Thicker and heavier |
| T490 and T490s | 2019 | A little newer and slimmer, better screens | Less upgradeable, and the T490s has no memory slot at all |
| T14 and T14s Gen 1 and 2 | 2020 to 2021 | AMD Ryzen versions are much faster and run cooler | Costs more, and memory is partly or fully soldered |

Because some of the memory is soldered on the thin models, buy the amount you need up front. On a T480s that means asking the seller how the RAM is split between the soldered part and the slot.

What to look for in a listing:

- 16 GB of RAM. 8 GB works but you'll feel it.
- A 1920x1080 IPS screen. Skip anything listed as 1366x768.
- An SSD of any size, since swapping in a bigger one is a ten minute job.
- No BIOS or supervisor password. Ex-corporate laptops sometimes come locked and that lock is very hard to remove, so ask before you pay.
- A return window, because condition varies a lot.

When it arrives, boot the Linux USB stick from the next step and check it over before the return window closes.

```bash
upower -i $(upower -e | grep BAT) | grep -E 'capacity|energy-full'   # battery health, under 70% means plan on a new one
sudo dnf install -y smartmontools && sudo smartctl -a /dev/nvme0n1 | grep -E 'Percentage Used|Data Units Written'   # SSD wear
sudo fwupdmgr refresh && sudo fwupdmgr get-updates                   # firmware updates from Lenovo
```

Prices move around, but a good T480s is one of the cheapest ways into a capable Linux machine and a newer T14 costs a bit more for a lot more speed. If you want to go cheaper still, the older T470 and T460 can't officially run Windows 11, which is why they sell for almost nothing, and Linux runs on them fine.

### Getting Linux onto the machine

You can try Linux without changing anything on the computer you have now, so there's nothing to be nervous about.

1. Copy anything you care about to an external drive first.
2. On your current Windows or Mac machine, download Fedora Media Writer from [fedoraproject.org](https://fedoraproject.org/workstation/download), plug in a USB stick of 8 GB or more and let it write Fedora Workstation to the stick. This erases the stick.
3. Restart with the stick plugged in and open the boot menu. That's usually F12, F9 or Esc on a PC, and holding Option on an Intel Mac.
4. Choose the option to start Fedora. It runs from the stick and your disk isn't touched. Check that Wi-Fi, sound, the trackpad and screen brightness all work.
5. When you're happy, click the installer and tick the box to encrypt the disk. Installing over the whole disk erases Windows or macOS, which is why step 1 comes first.

If you're not ready to wipe your main computer, start with the old one in the closet. That's the machine Linux is best at rescuing anyway.

Intel MacBooks run Linux well. Macs with Apple's own chips (M1 and later) need a separate project called Asahi Linux, and not everything works on them yet, so check their site before you try.

### Update first

```bash
sudo dnf upgrade --refresh -y
```

If it updated the kernel, reboot when you get a minute.

### Check the basics

```bash
lsblk -f                       # look for crypto_LUKS = disk is encrypted
sudo firewall-cmd --state      # should print "running"
sudo firewall-cmd --list-all   # what is allowed in
```

If it isn't encrypted the clean fix is a reinstall with the encryption box ticked. Back up first.

### SSH key

An SSH key is how you log in to servers without a password. Make one per machine and put a passphrase on it.

```bash
ssh-keygen -t ed25519 -C "USER-laptop"
cat ~/.ssh/id_ed25519.pub      # the public half, safe to share
```

The file without `.pub` is the private half. That one never leaves this machine.

### Editor: VS Code from Microsoft's repo

```bash
sudo rpm --import https://packages.microsoft.com/keys/microsoft.asc

echo -e "[code]\nname=Visual Studio Code\nbaseurl=https://packages.microsoft.com/yumrepos/vscode\nenabled=1\nautorefresh=1\ntype=rpm-md\ngpgcheck=1\ngpgkey=https://packages.microsoft.com/keys/microsoft.asc" | sudo tee /etc/yum.repos.d/vscode.repo > /dev/null

sudo dnf install -y code
code --version
```

Extensions install from the terminal too:

```bash
code --install-extension PUBLISHER.EXTENSION
```

### Python work: always a virtual environment

Don't `pip install` straight into the system. Give each project its own sandbox instead.

```bash
mkdir -p ~/projects/myproject && cd ~/projects/myproject
python -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
```

`deactivate` leaves it. Deleting the `.venv` folder removes everything it installed.

### Backups

Restore one file from every backup you make so you know it works.

```bash
# copy home to an external drive, mirror deletions
rsync -a --delete --exclude='.cache' ~/ /run/media/$USER/BACKUP/home/

# test: pull one file back and compare
diff ~/Documents/somefile /run/media/$USER/BACKUP/home/Documents/somefile
```

Encrypt the external drive (LUKS, in GNOME Disks or `cryptsetup`).

---

## 5. Omarchy, become hackerman just like on TV!

Want to look cool in front of babes or chads? From Plasma power to hackerman's tower is easier than most are willing to admit.

I absolutely love this one. Omarchy is the setup you've seen in screenshots and assumed took someone a month of config files. Dark screen, windows that snap into a perfect grid on their own, everything driven from the keyboard, the whole machine changing colour with one shortcut. It's made by David Heinemeier Hansson, the guy behind Ruby on Rails, and it gives you that whole look finished and working out of the box.

Under the hood it's Arch Linux with a tiling window manager called Hyprland on top. Tiling means windows never overlap. You open a second program and the screen splits in two, you open a third and it splits again, and you move between them with the keyboard. It feels strange for about an hour and then a normal desktop starts to feel like pushing papers around a table.

I've put it right after the desktop section on purpose. If section 4 was your first day on Linux, stay on Fedora for a while and come back. If you're comfortable in a terminal and you want your computer to feel like yours, this is the fun part.

### What you get

- A finished desktop from a short install. You write the ISO to a USB stick, answer five questions and it does the rest, including full disk encryption.
- A long list of built-in themes, and a theme changes the terminal, the top bar, the notifications and the wallpaper together.
- A developer setup already in place, with a terminal, Neovim as the editor, Docker, Git tools and a way to install programming languages from a menu.
- AI agents wired in. It supports Claude Code among others, and current versions can run local models, so it lines up with section 7 of this guide.
- A Windows virtual machine you can set up from the menu with a shared clipboard and folder, which covers the one app that won't run on Linux.
- Gaming through Steam.

### Try it before you commit

You don't have to wipe anything to see if you like it. The Omarchy site has an app for Mac and one for Windows that run it in a window, plus a version that streams to your browser. Spend ten minutes there first. If the keyboard-only style annoys you, that's a fair answer and Fedora is still a great daily driver.

### Installing it

1. Back up first, same as section 4.
2. Download the ISO from [omarchy.org](https://omarchy.org) and write it to a USB stick the same way you wrote the Fedora one.
3. Turn off Secure Boot in the firmware settings before you boot the stick. The Omarchy manual says the install won't work with it on.
4. Boot the stick, answer the questions and pick the drive. On a recent machine it's done in a couple of minutes.

It installs to a whole disk or alongside another system. If this is your first go I'd put it on a spare machine, and a used ThinkPad from section 4 is a good fit.

### The first hour

When it first starts you can't do much with the mouse, and that's by design. These get you moving.

| Keys | What it does |
| --- | --- |
| `Super + Alt + Space` | Opens the Omarchy menu, where almost everything lives |
| `Super + Ctrl + Shift + Space` | Theme picker |
| `Super + W` | Close the current window |

`Super` is the Windows key. Hotkeys have shifted between versions, so open the hotkey page in the manual on your phone for the first day and keep it next to you.

### What to know going in

- It's Arch underneath, so it's a rolling release (see the chart in section 1). You get new software fast, and you should update regularly and read what an update is about to do.
- It's opinionated. Someone has made the choices for you and they're good ones, but if you want a mouse-first desktop this isn't it.
- It moves quickly. What I describe here is the version out in December 2026, so trust the manual over me on details.
- Everything else in this guide still applies. Permissions, privacy, backups, Tailscale and Git all work the same, and only the package commands change, since Arch uses `pacman` where Fedora uses `dnf`.

Links: [omarchy.org](https://omarchy.org) · [The Omarchy Manual](https://learn.omacom.io/2/the-omarchy-manual)

---

## 6. Privacy

What I mean by privacy is fewer copies of your stuff sitting in fewer places where fewer people can read it. If you only do the first two or three things in this section you're already in better shape than most.

### Disk and device

- Full-disk encryption on every laptop and every backup drive.
- Lock screen on a short timer. `Super+L` when you stand up.
- Separate user accounts for separate people. No shared logins.

### Passwords and keys

- One password manager database, encrypted, with a long passphrase. KeePassXC is in every major distro's repo:

  ```bash
  sudo dnf install -y keepassxc     # Fedora
  sudo apt install -y keepassxc     # Ubuntu
  ```

- The database file can sit in a synced folder. The passphrase never does.
- SSH private keys stay on the machine that made them. A new machine gets a new key.
- Two-factor on every account that offers it. Shared inboxes can't hold a second factor, so use a group address that forwards to named people instead.

### Files you share

Photos, PDFs and office files carry metadata: author, device, location, edit history.

```bash
sudo dnf install -y mat2
mat2 --show report.pdf      # see what is in there
mat2 report.pdf             # writes report.cleaned.pdf
```

### Network

- Leave the firewall on. Desktop Linux needs no inbound ports.
- Encrypted DNS with what the system already has:

  ```bash
  sudo mkdir -p /etc/systemd/resolved.conf.d
  sudo tee /etc/systemd/resolved.conf.d/dot.conf > /dev/null <<'EOF'
  [Resolve]
  DNS=RESOLVER_IP#RESOLVER_HOSTNAME
  DNSOverTLS=yes
  EOF
  sudo systemctl restart systemd-resolved
  resolvectl status | grep -i 'DNSOverTLS\|DNS Server'
  ```

  Use a resolver you have chosen on purpose.

### Git and code

- Secrets never go in a repository, public or private. Use environment variables or a file listed in `.gitignore`.
- Before the first push of any repo:

  ```bash
  git log -p | grep -inE 'api[_-]?key|secret|token|password' | head
  ```

- A key that was ever committed or published is burned. Rotate it, because deleting the commit isn't enough.
- Web-facing files (site themes, front-end JavaScript) are public downloads. An admin credential placed there is exposed to everyone.

### AI tools

- Before pasting anything into a cloud AI tool, ask whether you would email it to a vendor. Customer lists, payroll, health and banking details usually fail that test.
- Strip names and account numbers first, or use a local model for that job (section 7).
- Give an AI agent the narrowest access that does the task: read-only where possible, one folder, one mailbox. Tokens issued for an agent belong to the company account, not a personal one.
- Review what a connector can do before turning it on, and turn it off when the task ends.

### Publishing anything (including this guide)

Scrub before posting: IP addresses, hostnames, usernames, provider account IDs, key fingerprints, internal names. Replace them with placeholders.

---

## 7. AI on Linux: local models, frontier models and coding assistants

When I say AI in this guide I mean three things. A local model that runs on your own computer for free, a frontier model you rent from a company (I use Claude), and a coding assistant that plugs either one into your terminal or editor so it can do the work with you.

You can have free AI running in a few commands on the machine you already own, and it doesn't need to be a beast. If you do have a strong rig, put it to work, and keep a Claude subscription as air support for the jobs a local model can't handle.

![Local model versus frontier model, the coding assistant for each, and what size model your memory can run](assets/ai.svg)

### Local and frontier, what's the difference

A local model is a file you download once. It runs on your hardware, works with the internet unplugged, costs nothing per question and nothing you type leaves the machine. It's smaller, so it's slower and makes more mistakes, and it's best at summarising, rewording, drafting, explaining a command or an error, and small scripts.

A frontier model is the biggest and smartest kind, and it lives in a company's data centre because nobody's desk can hold it. You pay a subscription and your text goes to them. It handles the hard stuff, like a long document, a multi-step job, a whole codebase, or anything where a wrong answer costs you.

I use both. Local covers the everyday and the private, and Claude covers the hard.

### What your machine can run

Memory is what matters. A model has to fit in RAM, or in the graphics card's memory if you have one, with room left over.

| Your machine | What to expect | A model to start with (December 2026) |
| --- | --- | --- |
| 8 GB RAM, no graphics card | Usable chat and short summaries, a little slow | `qwen3.5:4b` or the lighter `phi4-mini` |
| 16 GB RAM, no graphics card | The sweet spot without a GPU, good for daily use | `qwen3.5:9b` |
| Graphics card with 12 to 16 GB | Fast, and good enough to code with | A model in the 9B to 14B range |
| Graphics card with 24 GB or more | Close to the paid tools on everyday work | A model in the 26B to 32B range |

The number with a B is billions of parameters, which is roughly the size of the model's brain. Bigger is smarter and needs more memory. Model names go stale within months, so check the Ollama library for what's current before you download.

### Three ways to run a local model

You need a program to load the model and talk to it. These are the three worth knowing, and they all use the same model files.

| Program | What it is | Pick it when |
| --- | --- | --- |
| LM Studio | A desktop app with a built-in model browser and a chat window. You search for a model, click download and start typing | You want it working in a few clicks and you like seeing your options |
| Ollama | An open-source command line tool that downloads and runs models and stays out of the way | You're comfortable in a terminal, or you want other programs like a coding assistant to use the model |
| llama.cpp | The open-source engine that does the real work underneath the other two | You want full control, the newest features first, or to squeeze the most out of odd hardware |

For a good time every time, LM Studio is my go-to. It tells you up front which models will fit your machine, which saves a lot of guessing.

One thing to know since this is a free software guide. LM Studio costs nothing to use, at home or at work, but the app itself isn't open source. The engine inside it is llama.cpp, which is. If everything on your machine has to be open source, use Ollama or llama.cpp.

On Linux, LM Studio comes as a single file called an AppImage. Download it from [lmstudio.ai](https://lmstudio.ai), then make it runnable and start it.

```bash
cd ~/Downloads
chmod +x LM-Studio-*.AppImage
./LM-Studio-*.AppImage
```

### Ollama in three commands

Ollama is an open-source program that downloads and runs models. Same habit as the rest of this guide, download the installer and skim it before you run it.

```bash
curl -fsSL https://ollama.com/install.sh -o ollama-install.sh
less ollama-install.sh
sh ollama-install.sh
```

Then pick a model from the table and talk to it. The first run downloads it, and after that it starts in seconds.

```bash
ollama run qwen3.5:4b
```

Type a question and press Enter. `/bye` gets you out. A few more commands you'll use:

```bash
ollama list            # models you have
ollama ps              # what's loaded, and whether it's on the GPU or CPU
ollama rm MODEL        # delete one to free disk space
```

Ollama listens on `127.0.0.1:11434`, which means only this machine can reach it. Leave it that way. If you want it from your phone or another computer, go through Tailscale (section 10) and never open that port to the internet. Ollama also offers hosted cloud models now, so if privacy is the reason you're here, make sure the model you picked is a local one.

### Coding assistants

A coding assistant is a model that can read your files and run commands, with your permission, where a chat window can only talk. This is where AI gets useful for people who don't code, because you describe the job and it writes the script, runs it, reads the error and fixes it.

**The frontier one is Claude Code.** It runs in your terminal, reads the project folder you start it in, and asks before it changes anything. You sign in with your Claude subscription.

```bash
curl -fsSL https://claude.ai/install.sh -o claude-install.sh
less claude-install.sh
bash claude-install.sh

cd ~/projects/myproject
claude
```

Start it inside a project folder that's under Git (section 11) so every change it makes is one command away from being undone.

**The free local one is Continue plus Ollama.** Continue is an open-source extension for VS Code that talks to the model Ollama is running, so nothing leaves your machine and there's no bill.

```bash
code --install-extension continue.continue
mkdir -p ~/.continue
cat > ~/.continue/config.yaml <<'CFG'
name: Local
version: 1.0.0
schema: v1
models:
  - name: Local model
    provider: ollama
    model: qwen3.5:4b
    roles:
      - chat
      - edit
      - apply
CFG
```

Open VS Code, click the Continue icon in the sidebar and ask it something about the file you have open. Turn off anonymous telemetry in Continue's settings if you want it fully local.

### How I split the work

- Anything with customer names, payroll, health or banking details goes to the local model.
- Quick questions like "what does this command do" or "reword this email" go to the local model because it's free and right there.
- Building a tool, fixing something across many files, reading a long contract or planning a migration goes to Claude.
- When the local model gives me an answer I'm not sure about, I ask Claude to check it.
- When I'm offline or the service is down, the local model is still there.

### What to expect

- A small local model will get things wrong and say them confidently. Check anything that matters, and run commands it suggests only after you've read them.
- On a laptop with no graphics card it types slower than you read. That's normal.
- A bigger model on too little memory is worse than a smaller one that fits. If it crawls, drop down a size.
- Neither kind replaces reading the output. The assistant types and you're still the one who signs off.

Links: [Ollama on Linux](https://docs.ollama.com/linux) · [Claude Code setup](https://code.claude.com/docs/en/setup) · [Continue](https://github.com/continuedev/continue)

---

## 8. Network-wide DNS filtering with Pi-hole

Pi-hole is a DNS server you run yourself. Every device on the network asks it where a domain lives, and ad, tracker and known-malware domains get no answer. One box covers phones, TVs and laptops with nothing installed on them.

It needs almost nothing: an old PC, a Raspberry Pi, or a small virtual machine. Despite the name, it doesn't have to be a Pi.

### Before you start

- A machine on your **local network** running a supported, maintained release of Debian, Ubuntu, Fedora or Raspberry Pi OS.
- A fixed IP address for it. Reserve one in the router's DHCP settings. Called `PIHOLE_IP` below.
- Never run this on a public server with port 53 open. An open DNS resolver gets abused within hours.

Check that nothing already holds port 53:

```bash
sudo ss -lntup | grep ':53 '
```

On Ubuntu, `systemd-resolved` listening on `127.0.0.53` is expected and doesn't block the install.

### Install

Download the installer, skim it, then run it. Running a script straight off the internet without looking is how people get burned.

```bash
wget -O basic-install.sh https://install.pi-hole.net
less basic-install.sh
sudo bash basic-install.sh
```

The installer asks for an upstream DNS provider. Pick one on purpose: it sees every domain that isn't blocked.

### Set the admin password and check status

```bash
sudo pihole setpassword
pihole status
pihole version
```

The web interface is at `http://PIHOLE_IP/admin`. Current versions serve it from the Pi-hole service itself, with no separate web server.

### Firewall: local network only

Replace `192.168.1.0/24` with your subnet.

```bash
sudo ufw allow from 192.168.1.0/24 to any port 53
sudo ufw allow from 192.168.1.0/24 to any port 80 proto tcp
sudo ufw allow from 192.168.1.0/24 to any port 443 proto tcp
sudo ufw status numbered
```

Don't forward port 53 or the admin ports from the router to the internet.

### Test before switching the network

From another machine:

```bash
dig @PIHOLE_IP example.com +short          # expect a real address
dig @PIHOLE_IP doubleclick.net +short      # expect 0.0.0.0
```

### Point the network at it

In the router's DHCP settings, set the DNS server to `PIHOLE_IP` and nothing else. A second public DNS server listed beside it lets devices skip the filter. Reconnect a device and confirm:

```bash
resolvectl status | grep 'DNS Servers'
```

If the Pi-hole box goes down, the network loses DNS. Either keep the old router setting written down, or run a second Pi-hole and list both.

### Day-to-day

```bash
pihole -q example.com      # is this domain on a list, and which one
pihole -t                  # live query log
pihole -g                  # refresh blocklists
sudo pihole -up            # update Pi-hole
```

When a site breaks, find the blocked domain with `pihole -t`, then allow that one domain in the web interface. Don't disable blocking for the whole network.

### Privacy and business notes

- The query log is a browsing history for everyone on the network. In the web interface settings, lower the privacy level so it stores no client names or domains you don't need, and keep the log retention short.
- At a business, tell staff the filter exists and what it records. Put it in the acceptable-use policy.
- Lock the admin page behind a strong password and keep it off guest Wi-Fi.
- Treat blocklists as a first layer. They don't replace updates, a firewall, or 2FA.

Full documentation: [docs.pi-hole.net](https://docs.pi-hole.net/)

---

## 9. Server setup (Ubuntu)

This section sets up a small rented server (a VPS) that only lets you in with your key, serves a website over HTTPS and shows nothing else to the internet.

### Order matters

1. Add your public key to the server.
2. Confirm you can log in with the key.
3. Only then turn off passwords.

Keep your provider's web console open in a tab the whole time. If you lock yourself out, that's your way back in. Everybody locks themselves out once.

### Add the key and test

```bash
ssh-copy-id USER@SERVER_IP
ssh USER@SERVER_IP             # must work without the account password
```

### Key-only SSH

We add one small file and leave the main config alone, so it's easy to undo.

```bash
sudo tee /etc/ssh/sshd_config.d/00-keyonly.conf > /dev/null <<'EOF'
PasswordAuthentication no
KbdInteractiveAuthentication no
PermitRootLogin prohibit-password
EOF

sudo sshd -t && sudo systemctl reload ssh
sudo sshd -T | grep -Ei '^(passwordauth|kbdinter|permitroot)'
```

The last line must show `no`, `no`, `prohibit-password`. The file starts with `00-` because sshd uses the first value it reads.

### Firewall

Two layers if your provider has a panel firewall: the provider's, and `ufw` on the server. Same rules in both.

```bash
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw limit 22/tcp          # rate-limits repeated SSH attempts
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw enable
sudo ufw status verbose
```

That leaves 22 open for you, 80 and 443 open for the website and everything else shut.

### Admin panels and desktops go through an SSH tunnel

Don't open a port for an admin panel, a database, or a remote desktop. Don't allowlist your home IP either: it changes, and a firewall rule checks where traffic comes from, not who you're. A tunnel uses your SSH key instead.

```bash
# admin panel that listens on the server's port 8443
ssh -L 8443:127.0.0.1:8443 USER@SERVER_IP
# then browse to https://localhost:8443
```

### Optional: XFCE desktop over the tunnel

```bash
sudo apt update && sudo apt install -y xfce4 xfce4-goodies xrdp
echo xfce4-session > ~/.xsession
sudo sed -i 's/^port=3389/port=tcp:\/\/127.0.0.1:3389/' /etc/xrdp/xrdp.ini
sudo systemctl restart xrdp
sudo ss -tlnp | grep 3389      # must show 127.0.0.1, not 0.0.0.0
```

From your machine:

```bash
ssh -L 3390:127.0.0.1:3389 USER@SERVER_IP
```

Point any RDP client at `localhost:3390`. Log in with a normal user account, not root. RDP uses the account's Linux password, which still works locally even though SSH no longer accepts it.

### A simple HTTPS site

Check what is already installed before adding a web server. Many VPS images ship a control panel that already runs nginx and installing a second one causes port conflicts.

```bash
sudo ss -tlnp | grep -E ':80|:443'
```

If nothing is listening:

```bash
sudo apt install -y nginx certbot python3-certbot-nginx
echo '<h1>Coming soon</h1>' | sudo tee /var/www/html/index.html
sudo certbot --nginx -d example.com
curl -I https://example.com    # expect HTTP 200
```

The domain's DNS A record must point at the server before `certbot` runs.

### Automatic security updates

```bash
sudo apt install -y unattended-upgrades
sudo dpkg-reconfigure -plow unattended-upgrades
systemctl status unattended-upgrades --no-pager
```

---

## 10. Remote access with Tailscale and RustDesk

This is how I get to my own computers from anywhere and see their screens without opening a single port to the internet.

- **Tailscale** builds a private network between your devices using WireGuard encryption. Each device gets a private `100.x.x.x` address that works from any network. No port forwarding, no router changes.
- **RustDesk** is open-source remote desktop: see and control another computer's screen. Works on Linux, Windows, macOS, Android and iOS.

Tailscale is the private road and RustDesk is the car. RustDesk connects straight to the other machine's Tailscale address, so its public relay servers aren't involved and you don't need to host your own.

![Two of your devices joined by an encrypted private network with RustDesk running inside it and no ports open to the internet](assets/remote.svg)

What is and isn't open: RustDesk is open source. Tailscale's Linux client is open source, but the coordination service that introduces your devices to each other is run by the company and closed. If that matters to you, Headscale is an open-source replacement for that service that you run yourself, using the same clients.

### Install Tailscale on every machine

Same habit as before: download, skim, run.

```bash
curl -fsSL https://tailscale.com/install.sh -o tailscale-install.sh
less tailscale-install.sh
sudo sh tailscale-install.sh
```

Bring it up and sign in through the link it prints:

```bash
sudo tailscale up
tailscale status           # every device on your network
tailscale ip -4            # this machine's private address
```

Test from a second device:

```bash
ping -c 3 100.x.x.x
ssh USER@100.x.x.x
```

### Install RustDesk on both ends

Get the package for your system from the official releases page: [github.com/rustdesk/rustdesk/releases](https://github.com/rustdesk/rustdesk/releases).

On the machine you want to control:

1. Open RustDesk, then Settings, then Security. Click to unlock the section.
2. Tick **Enable direct IP access**.
3. Set a permanent password. Make it long and keep it in the password manager.

On the machine you're sitting at: type the other machine's Tailscale address (`100.x.x.x`) into RustDesk's connect box and enter the password.

### Lock it to the private network

Direct IP connections in RustDesk are only safe inside an encrypted network. Allow the RustDesk port on the Tailscale interface and nowhere else.

```bash
# Ubuntu
sudo ufw allow in on tailscale0 to any port 21118 proto tcp
sudo ufw status verbose

# Fedora
sudo firewall-cmd --permanent --zone=trusted --add-interface=tailscale0
sudo firewall-cmd --reload
```

Never forward port 21118 from a router, and never open it on a public server.

### What else this replaces

- The SSH tunnels in section 9: an admin panel bound to localhost is reachable with `ssh -L` over the Tailscale address, or directly if you bind it to the Tailscale interface.
- A public SSH port: once Tailscale works, a server can accept SSH on `tailscale0` only. Keep the provider's web console as the way back in before closing port 22 to the world.
- Remote support for family or staff: install both tools once, and you can fix their machine from yours.

### Notes

- Turn on two-factor for the account you sign in to Tailscale with. That account is the key to every device.
- Remove devices you no longer use from the network.
- On a business network, write down who can reach which machine. Tailscale's access rules can enforce it.
- Remote desktop on Linux Wayland sessions has limits, especially at the login screen. Check RustDesk's documentation for your desktop.

Links: [Tailscale install](https://tailscale.com/docs/install) · [Tailscale + RustDesk walkthrough](https://tailscale.com/kb/1599/rustdesk) · [RustDesk docs](https://rustdesk.com/docs/en/) · [Headscale](https://github.com/juanfont/headscale)

---

## 11. Git, Docker and Kubernetes in plain words

Three names you'll hear constantly. None of them is as scary as it sounds, and you only need the first one right away.

![Git as save points, Docker as a sealed box, Kubernetes keeping copies running across machines](assets/git-docker-k8s.svg)

### Git: an undo button with a memory

Git keeps the full history of a folder. Every time you say "save this point," it takes a snapshot. You can go back to any snapshot, see exactly what changed between two of them, and see who changed it.

It works like save points in a video game, except you can label each one and you never run out of slots.

The words people use:

- **Repository (repo)**: a folder Git is watching.
- **Commit**: one snapshot, with a note saying what you did.
- **Branch**: a side copy where you can try something without touching the working version.
- **Merge**: bringing a branch's changes back into the main one.
- **Clone**: download someone's whole repo, history included.
- **Push / pull**: send your snapshots up to a server / bring other people's down.
- **GitHub, GitLab**: websites that host repos. Git is the tool and they're where you park it.
- **Pull request**: "here are my changes, please look before you merge them."

The whole daily routine:

```bash
sudo dnf install -y git            # or: sudo apt install -y git
git config --global user.name "Your Name"
git config --global user.email "you@example.com"

mkdir notes && cd notes
git init                           # start watching this folder
echo "first line" > todo.txt
git add todo.txt                   # pick what goes in the snapshot
git commit -m "Start my todo list" # take the snapshot
git log --oneline                  # see the history
```

If you made a mess you can see what changed or throw it away:

```bash
git status                         # what's different right now
git diff                           # the exact lines
git restore todo.txt               # put the file back to the last snapshot
```

It isn't only for code. It works on config files, documents, this guide and anything else in plain text. It's also why secrets don't belong in a repo. Git remembers everything, including the password you deleted a minute later.

### Docker: an app packed with everything it needs

Installing software the normal way spreads files across your system, and two apps can fight over the same parts. A container fixes that: the app, plus every library and setting it needs, sealed in one box. The box runs the same on your laptop, your server and someone else's machine.

It's the same idea as a shipping container. The crane doesn't care what's inside because every box has the same corners, so it moves anywhere.

The words people use:

- **Image**: the packed box, sitting on a shelf. A template.
- **Container**: a box that's been opened and is running.
- **Dockerfile**: the packing list. A short text file that says how to build an image.
- **Registry**: the warehouse images are downloaded from. Docker Hub is the big one.
- **Volume**: a folder on your real disk that the container is allowed to use, so your data survives when the container is deleted.
- **Port mapping**: connecting a door on your machine to a door on the container.
- **Compose**: one file that starts several containers together, like a site and its database.

It's lighter than the virtual machines from KVM. A VM pretends to be a whole computer with its own operating system. A container shares your system's core and only carries the app. Containers start in a second and VMs take a minute.

Try it:

```bash
sudo apt install -y docker.io                 # Ubuntu
sudo docker run --rm hello-world              # download, run, clean up

# a web server on port 8080, serving the current folder
sudo docker run -d --name web -p 8080:80 -v "$PWD":/usr/share/nginx/html:ro nginx
curl -I http://localhost:8080

sudo docker ps                                # what's running
sudo docker stop web && sudo docker rm web    # stop it and throw the box away
```

Fedora ships **Podman** instead. Same commands, swap the word `docker` for `podman`, and it doesn't need `sudo`.

Two things to know before you trust a container:

- An image is someone else's software. Use official images, and check who publishes anything else.
- A container isn't a security wall. Don't run one you wouldn't run as a normal program.

### Kubernetes: a manager for lots of containers

Docker runs containers on one machine. Kubernetes (people write "k8s") runs them across many machines and keeps them running. You tell it what you want, "five copies of this app, always," and it makes that true. A machine dies, it starts the missing copies somewhere else. Traffic spikes, it adds more.

If Docker is the shipping container then Kubernetes is the port, with the cranes, the schedules and someone deciding which ship each box goes on.

The words people use:

- **Cluster**: the whole group of machines.
- **Node**: one machine in the group.
- **Pod**: the smallest unit it runs. Usually one container.
- **Deployment**: your standing order. "Keep three of these running."
- **Service**: one stable address in front of a set of pods, so it doesn't matter which copy answers.
- **Ingress**: the front door from the internet to your services.
- **kubectl**: the command you type to talk to it (say "cube control").
- **YAML**: the text format the instructions are written in.
- **Helm**: a package manager for Kubernetes apps.

What it looks like:

```bash
kubectl get nodes                               # the machines
kubectl create deployment web --image=nginx --replicas=3
kubectl get pods                                # three copies running
kubectl delete pod <one-of-them>                # kill one...
kubectl get pods                                # ...and it's already replaced
```

You probably don't need it and that's fine. Kubernetes solves problems that come with many servers and many teams. For a small business, one server running a few containers with Compose does the job with a fraction of the moving parts. Learn it when you're curious or when a job asks for it, and a small single-machine version such as k3s or minikube is enough to practise on an old PC.

### How the three fit together

1. **Git** holds your code and config, with every change recorded.
2. **Docker** packs that code into a box that runs anywhere.
3. **Kubernetes** runs lots of those boxes across lots of machines.

Most people need Git, plenty need Docker and few need Kubernetes, so start with the first and stop when your problem is solved.

---

## 12. Programming languages in plain words: C, Rust, Python, Node.js

You don't need to be a programmer to run Linux. People throw language names around like everyone already knows what they mean, so this section explains them in plain words.

### The jargon, decoded

- **Source code**: the text a person writes.
- **Compiled**: the text is translated once, ahead of time, into a program the processor runs directly. Fast to run, slower to build. C and Rust.
- **Interpreted**: another program reads the text and carries it out as it goes. Easy to change and rerun, slower to run. Python and JavaScript.
- **Runtime**: that other program. Python needs the Python runtime installed. Node.js *is* a runtime, for JavaScript.
- **Memory management**: every program borrows memory and has to give it back. Who keeps track is the biggest difference between these four.
- **Garbage collector**: a helper inside the runtime that gives memory back for you. Convenient, costs some speed.
- **Memory safety**: whether the language stops a program from reading or writing memory it should not touch. A large share of serious security bugs come from exactly this.
- **Package manager**: the tool that downloads other people's code for yours to use. `pip` for Python, `npm` for Node.js, `cargo` for Rust. C has none of its own so the distro's package manager fills in.
- **Dependency**: any piece of other people's code your program needs. Each one is something you now trust.

### The four, side by side

| | C | Rust | Python | Node.js (JavaScript) |
| --- | --- | --- | --- | --- |
| In one line | Talks almost directly to the hardware | As fast as C, with a strict safety inspector | Reads close to plain English | The language of web browsers, run on a server |
| First released | 1972 | 2015 | 1991 | 2009 |
| How it runs | Compiled | Compiled | Interpreted | Interpreted, sped up as it runs |
| Speed | Fastest | Fastest | Slow, and usually it doesn't matter | Medium, strong at handling many connections |
| Who manages memory | You, by hand | The compiler checks your work before it will build | Garbage collector | Garbage collector |
| Easy to learn | Small language, sharp edges | Hardest of the four | Easiest | Easy to start, quirky |
| What goes wrong | Memory bugs that become security holes | It refuses to build until you satisfy the rules | Too slow for heavy number work on its own | Hundreds of small dependencies to trust |

### What each is best at, and why

**C**: operating systems, drivers, firmware, anything on tiny hardware.
Nothing sits between the code and the machine, so it runs anywhere and wastes nothing. The Linux kernel is C. So is the firmware on most microcontroller boards in section 13, and the engine inside Pi-hole. The downside is the programmer does every safety check by hand and people miss some.

**Rust**: new system software where speed and security both matter.
It gives C's speed, but the compiler rejects whole categories of memory mistakes before the program ever runs. That's why it exists. RustDesk in section 10 is Rust, and Rust is now accepted in the Linux kernel alongside C. It's hard to learn and slow to build.

**Python**: automation, data work, reports, glue between systems, AI.
It's quick to write and easy to read back a year later, and almost every data and AI library is built for it. When Python needs speed, it hands the heavy lifting to libraries written in C underneath. The Meshtastic command-line tool and garak in this guide are Python. It's slow at raw number crunching and each project needs its own virtual environment (section 4).

**Node.js**: web servers, APIs, dashboards, real-time features like chat.
Browsers only run JavaScript, so using it on the server too means one language for the whole web app. It's built to juggle thousands of open connections at once without stalling. The catch is a small project can pull in hundreds of packages, so check what gets installed.

### The same job in each

Print one line:

```c
// C: compile with  gcc hello.c -o hello  then run  ./hello
#include <stdio.h>
int main(void) { printf("Hello\n"); return 0; }
```

```rust
// Rust: compile with  rustc hello.rs  then run  ./hello
fn main() { println!("Hello"); }
```

```python
# Python: run with  python hello.py
print("Hello")
```

```javascript
// Node.js: run with  node hello.js
console.log("Hello");
```

C and Rust produce a standalone program. Python and Node.js need their runtime present to run the file.

### How to pick

- Automating a task, cleaning a spreadsheet, calling an API, a one-off report, use **Python**
- A website's backend, or anything that lives in a browser, use **Node.js / JavaScript**
- Firmware for a microcontroller, or a driver, use **C** (or C++, its larger sibling)
- A new tool that must be fast and will face the internet, use **Rust**
- A five-line job on a Linux box, skip all four and write a shell script.
- Not sure, use **Python**. It's the one you will be able to read later.

When you're looking at someone else's project the language tells you what to check. With C, check that it's still maintained and patched. Rust is usually a good sign for memory safety but still check who maintains it. With Python, look for a pinned list of dependencies. With Node.js, look at how many dependencies it has and whether they're current.

With an AI assistant doing the typing, writing code in any of these is cheap. Reading it, running it and maintaining it's still on you. Pick the language you can read.

Not everything is one of these four. Tailscale is written in Go, Android apps in Kotlin or Java, and most Linux glue in shell. The same questions apply: how does it run, who manages memory, and whose code does it depend on.

---

## 13. Hands-on hardware to learn with

This is the gear I'd hand anyone who wants to learn. It's all cheap, open and well documented, and each piece teaches you something real and then has a job to do afterwards. Everything here runs open-source firmware and is set up from a Linux machine.

### Meshtastic: off-grid text and location over radio

Meshtastic is open-source firmware that turns small LoRa radio boards into a mesh network. Messages hop from node to node with no cell service, Wi-Fi or internet. No license is needed in most countries, and a node costs about as much as lunch.

You'll learn radio basics, antennas, mesh routing, encryption keys, flashing firmware.

People use it for a comms fallback when phones or internet are down, messaging at a site with no coverage, location of vehicles or people across a property, sensor readings from somewhere without power or network.

Getting going:

1. Buy a board in the frequency band for your country. The official device list compares boards from RAK, Heltec, LILYGO, Seeed and others.
2. Flash it with the Meshtastic web flasher over USB, then pair with the phone app.
3. **Set the region before transmitting.** It controls frequency and power limits, and it's the law.
4. Attach the antenna before powering on. Transmitting without one can damage the radio.

From Linux, the Python CLI talks to a node over USB:

```bash
sudo usermod -aG dialout $USER     # serial port access; log out and back in
python -m venv .venv && source .venv/bin/activate
python -m pip install -U meshtastic
meshtastic --info
```

The default channel is public: anyone nearby with a node can read it. For anything that matters, create a private channel with its own key and share the key in person.

- [Getting started](https://meshtastic.org/docs/getting-started/)
- [Supported devices](https://meshtastic.org/docs/hardware/devices)

### M5Stack Cardputer-Adv: a pocket computer you program yourself

A card-sized ESP32-S3 computer with a keyboard, a small screen, battery, microSD, infrared, microphone and speaker, at around thirty dollars. Programmable with Arduino, PlatformIO, ESP-IDF or a block-based editor.

You'll learn microcontrollers, C++ or MicroPython, Wi-Fi and Bluetooth, reading sensors, building a tool you carry and use.

People use it for a handheld serial terminal for network gear, a Wi-Fi and Bluetooth survey tool for your own premises, a universal IR remote, a data logger, a standalone Meshtastic handset.

That last one is the pairing worth knowing: with the snap-on LoRa cap (sold together as the Cardputer Mesh Kit, with Meshtastic preloaded) it becomes a mesh radio with its own keyboard and GPS, no phone required.

- [Cardputer-Adv documentation](https://docs.m5stack.com/en/core/Cardputer-Adv)
- [Cardputer Mesh Kit with Meshtastic](https://docs.m5stack.com/en/guide/lora/meshtastic/cardputer_mesh_kit)
- [Meshtastic's page for the kit](https://meshtastic.org/docs/hardware/devices/m5stack/cardputer/)

### Other gear worth owning

| Tool | What it teaches | What it does afterwards |
| --- | --- | --- |
| Any old PC or laptop | Linux, KVM, networking | Home or office server, Pi-hole, backups, test lab |
| Raspberry Pi (any model) | Linux on small hardware, GPIO | Pi-hole, sensors, kiosk display, Meshtastic node |
| Bare ESP32 dev board | Embedded programming from zero | Wi-Fi sensors, relays, door and temperature monitors |
| RTL-SDR USB receiver | How radio actually works (receive only) | Weather, aircraft and sensor signals, and checking what your own devices emit |
| USB-to-serial adapter | Console access, boot logs | Recovering routers and switches that would otherwise be scrap |
| Multimeter | Voltage, continuity, basic diagnosis | Fixing chargers, cables and battery packs before replacing them |
| Logic analyzer with sigrok/PulseView | Digital protocols (I2C, SPI, UART) | Debugging any of the above |

The serial adapter and the multimeter are the e-waste tools. Most "dead" network gear and small electronics have a fault that those two can find.

### Ground rules

- Transmit only on bands and power levels legal where you're.
- Scan, probe and test only networks and devices you own or have written permission to test.
- Buy the board with good documentation over the board with better specs.
- Finish one project before you buy the next board.

---

## 14. Small business use cases with Claude and FOSS

These are jobs a small company can run on Linux and free software, on hardware it already owns. Where AI helps, Claude does the drafting and a person does the checking. Nothing here needs a developer on staff.

The same four steps work for all of them:

1. Describe the job and the constraint in plain words.
2. Ask for the smallest thing that works: one file, standard tools, no extra services.
3. Read what comes back. If you can't follow it, ask for a simpler version.
4. Run it on test data before real data.

### Single-file internal tools

A customer tracker, a cost tracker, a checklist. One HTML file that opens in a browser, stores data locally, and exports to CSV. There's no server, login or monthly fee and you can read the whole thing top to bottom.

Good for: a first CRM, recurring vs. one-time cost tracking, route or delivery checklists.
Limit: data lives in one browser. Export on a schedule, and move to a database when more than one person needs to write.

### A reporting database you own

Sales and inventory data copied out of your store or billing platform into PostgreSQL, so reports and forecasts run against your copy instead of the live system.

```bash
sudo dnf install -y postgresql-server
sudo postgresql-setup --initdb
sudo systemctl enable --now postgresql
```

Give reporting tools a read-only role:

```sql
CREATE ROLE reporting LOGIN PASSWORD 'CHANGE_ME';
GRANT pg_read_all_data TO reporting;
```

Claude is useful for writing the SQL, explaining a query plan, and building the forecast logic. You check the numbers against a known week before trusting any of it.

### Shared password vault for leadership

A KeePassXC database in a shared drive folder, passphrase given in person. Covers vendor logins, agency portals, recovery codes. One owner, a short list of who has it, and a note of when the passphrase last changed.

### Staff guides and process documents

Write the guide as HTML, print it to PDF with a headless browser. One command, repeatable, no design software.

```bash
chromium-browser --headless --no-pdf-header-footer --print-to-pdf=guide.pdf guide.html
```

Good for: 2FA rollout instructions, onboarding sheets, meeting agendas, change notices. Claude drafts it and you cut it down to what staff will read on a phone.

### Company website on your own server

Section 9 is the whole recipe: a small VPS, key-only SSH, nginx, a free certificate. A static page has almost nothing to attack.

### Code and repository hygiene

If the company has any code at all:

- Repositories live in a company-owned organization, not a contractor's personal account.
- Two people have owner access.
- Dependency alerts turned on.
- Protected main branch, with changes arriving by pull request.
- Offboarding list: remove the user, rotate every token they could see, check app installs and webhooks.

### Testing an AI agent before trusting it

If someone builds an agent that can read mail or touch the store, test a copy of it with hostile prompts first. `garak` is an open-source scanner for this.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -U garak
python -m garak --version
```

Point it at a test instance, never production. A normal code scanner won't find prompt injection or an agent with too many permissions.

### Local models for sensitive data

For work you wouldn't send to any outside service, run a model on your own machine so the data never leaves the building. Section 7 shows how to set one up in a few commands and what size your hardware can handle. I keep anything with customer or payroll detail local and send the rest to Claude.

### Compliance and admin research

State registrations, tax nexus questions, permit renewals, vendor contract review. Claude is good at finding the governing rule and laying out the steps, but the filing itself and anything with legal weight gets checked against the agency's own page or a professional.

### Change control

Even at ten people, write changes down before making them: what, why, who is affected, how to undo it. A weekly review with a simple impact-and-urgency sort keeps tools and automations from piling up unowned. This matters more once AI makes building things cheap.

---

## 15. Troubleshooting

Things break. That's normal, and it's usually one of these.

### GNOME keyring keeps prompting or is locked (Fedora)

Usually the login password changed and the keyring didn't. Reset it and saved Wi-Fi and app passwords will be asked for again.

```bash
mv ~/.local/share/keyrings/login.keyring ~/.local/share/keyrings/login.keyring.bak
```

Log out and back in. A new keyring is created with the current password.

### Locked out of SSH

Use the provider's web console. Remove or fix the drop-in file, then:

```bash
sshd -t && systemctl reload ssh
```

### "Address already in use" when starting a web server

Something else has the port.

```bash
sudo ss -tlnp | grep -E ':80|:443'
```

### Checking the firewall

```bash
sudo ufw status numbered           # Ubuntu
sudo firewall-cmd --list-all       # Fedora
```

Check the provider's panel firewall too. Panel changes can take a few minutes to apply.

### Seeing what changed recently

```bash
journalctl -p err -b --no-pager | tail -30     # errors since boot
sudo dnf history | head                        # Fedora package changes
grep " install \| upgrade " /var/log/dpkg.log | tail   # Ubuntu
```

---

## 16. Checklists

**New laptop**

- [ ] Disk encrypted
- [ ] Updates applied
- [ ] Firewall running
- [ ] New SSH key with passphrase
- [ ] Password manager installed, database synced
- [ ] Backup run and one file restored

**New server**

- [ ] Key login confirmed before passwords turned off
- [ ] `sshd -T` shows passwords off
- [ ] Only 22, 80, 443 open, in both firewalls
- [ ] SSH rate-limited
- [ ] Admin panels reachable by tunnel only
- [ ] HTTPS certificate installed
- [ ] Automatic security updates on

**Before publishing or sharing**

- [ ] No IPs, hostnames, usernames, account IDs
- [ ] No keys, tokens, passwords in files or git history
- [ ] Metadata stripped from attachments

**Before giving an AI tool access**

- [ ] Access is the minimum for the task
- [ ] Token belongs to a company account
- [ ] Tested on a copy first
- [ ] Someone owns turning it off

---

## 17. Further reading

When you want to go deeper, these community-run lists are where to look. Check when a list was last updated before you lean on it.

**Linux**

- [Awesome Linux Software](https://github.com/luong-komorebi/Awesome-Linux-Software) - applications and command-line tools by category. Actively maintained.
- [awesome-linux](https://github.com/inputsh/awesome-linux) - distributions, desktop environments, learning resources. Archived, still a good map.

**FOSS you can run yourself**

- [awesome-selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted) ([website](https://awesome-selfhosted.net/)) - free software network services and web apps for your own server, with license and stack listed for each. Start here before paying per seat for anything.

**KVM and virtualization**

- [awesome-virtualization](https://github.com/Wenzel/awesome-virtualization) - KVM, QEMU and hypervisor documentation, books, courses and papers.
- [virt-manager](https://github.com/virt-manager/virt-manager) - the standard desktop tool for running KVM virtual machines through libvirt. In every major distro's repo.

One old machine with KVM can replace several: a test server, a Windows VM for the one app that needs it, a throwaway box for opening files you don't trust.

**OSINT**

- [awesome-osint](https://github.com/jivoi/awesome-osint) - open-source intelligence tools and resources by category.

Use it on yourself and your own company first. What a stranger can find about you in an hour is your real exposure.

**OPSEC and privacy**

- [awesome-privacy](https://github.com/Lissy93/awesome-privacy) - privacy-respecting software and services by category.
- [personal-security-checklist](https://github.com/Lissy93/personal-security-checklist) - a long, prioritized checklist for personal digital security.
- [awesome-opsec](https://github.com/RichardLitt/awesome-opsec) - operational security guides. Small and no longer updated, but the principles hold.
