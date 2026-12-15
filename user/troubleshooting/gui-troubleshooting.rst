===================
GUI troubleshooting
===================


Can't click on parts of the screen after connecting high-resolution external display
------------------------------------------------------------------------------------


When you connect a high-resolution external display, you may be unable to click on parts of the screen.

When a qube starts, a fixed amount of RAM is allocated to the graphics buffer called video RAM. This buffer needs to be at least as big as the whole desktop, accounting for all displays that are or will be connected to the machine. By default, it is as much as needed for the current display and an additional full HD (FHD) display (1920×1080 8 bit/channel RGBA). This logic fails when the machine has primary display in FHD resolution and, after starting some qubes, a high-resolution display is connected. If the buffer is too small, and internal desktop resize fails.

To determine if this is the problem affecting you, look at the Xorg log inside the Qube at ``/home/user/.local/share/xorg/Xorg.0.log`` for lines like the following:

.. code:: text

      [  1623.988] (EE) DUMMYQBS(0): Unable to set up a virtual screen size of 3440x1440 with 17101 Kb of video memory available.  Please increase the video memory size.



The solution to this problem is to increase the minimum size of the video RAM buffer, as explained in :ref:`GUI Configuration <user/advanced-topics/gui-configuration:video ram adjustment for high-resolution displays>`.

Screen blanks / Weird computer glitches like turning partially black or black boxes
-----------------------------------------------------------------------------------


You may encountering seemingly random screen blanking while using Qubes, where the screen will black and shows the logon screen, yet, only the active window will show when you move the mouse or use the keyboard. Sometimes, you will get random black screens or black boxes.

Similarly, while working, the XScreenSaver dialog may pop up (indicating the screen is locked) and the screen goes black. However, the screen is not locked, and you have to move a window to redraw the screen.

If you are experiencing the any of the above symptoms, try disabling the window compositor:

``Q → System Tools → Window Manager Tweaks → Compositor → uncheck “Enable display compositing”``

Post installation, screen goes black and freezes following LUKS decryption
--------------------------------------------------------------------------


After installing Qubes, you may experience a black screen after entering your LUKS decryption password. To fix the problem, use your preferred text editor (``nano`` works) to edit ``/mnt/sysimage/boot/efi/EFI/qubes/xen.cfg``, adding the ``efi=no-rs`` option to the end of the ``options= line``. For example:

.. code:: text

      [4.14.18-1.pvops.qubes.x86_64]
      options=loglvl=all dom0_mem=min:1024M dom0_mem=max:4096M iommu=no-igfx ucode=scan efi=no-rs



Note that the ``/mnt/sysimage/boot/efi/EFI/qubes/xen.cfg`` path applies when running from the installer (either directly after installation, before the reboot, or by starting the installer again in recovery mode). On the actual installed system, the file to edit is ``/boot/efi/EFI/qubes/xen.cfg`` – but it may be hard to access directly when your system won’t boot.

Can start VM, but can't launch any applications
-----------------------------------------------


If you can start your VM, but can’t launch any applications, then you need to fix the issues from the ``VM console``, accessible from xen through:

.. code:: console

      $ qvm-start <VMname> # Make sure the VM is started
      $ qvm-console-dispvm <VMname>


After launching a VM console using ``qvm-console-dispvm``, you may look at the ``qubes-gui-agent`` service state with:

.. code:: console

      $ systemctl status -l qubes-gui-agent



If the service is in a failed state, you should see some messages on why it failed.

Another helpful place to look into is ``/home/user/.xsession-errors``, which may also contain some hints what is wrong.

Arch Linux: no applications start after installing a package that needs Vulkan
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^


Some Arch Linux packages, for example ``zed`` or ``steam``, depend on ``vulkan-driver``. Several packages provide it, and pacman offers ``nvidia-utils``, the proprietary NVIDIA driver, as the default choice. Once ``nvidia-utils`` is installed in a template, Xorg no longer starts in the qubes based on it: ``qubes-gui-agent`` fails with ``Xorg exited in the meantime, aborting`` and no applications can be launched. See `issue #10763 <https://github.com/QubesOS/qubes-issues/issues/10763>`__.

To avoid this, install ``vulkan-swrast``, a software Vulkan driver, in the same command as the package that needs Vulkan:

.. code:: console

      [user@archlinux ~] $ sudo pacman -S zed vulkan-swrast


Alternatively, when pacman asks which provider of ``vulkan-driver`` to install, choose ``vulkan-swrast`` instead of the default.

If ``nvidia-utils`` is already installed in the template, you can fix it from dom0 without the GUI, by installing ``vulkan-swrast`` and then removing ``nvidia-utils``:

.. code:: console

      [user@dom0 ~] $ qvm-run --pass-io --user root <template> 'pacman -S --noconfirm vulkan-swrast && pacman -R --noconfirm nvidia-utils'


Then shut down the template and restart the qubes based on it. Packages that need Vulkan stay installed, because ``vulkan-swrast`` now provides ``vulkan-driver``.

Disable audited messages
^^^^^^^^^^^^^^^^^^^^^^^^


During troubleshooting, you may be getting a lot of ‘audit’ messages which make the log very noisy. To disable audited messages, you need to edit your VM kernel parameters:

.. code:: console

      $ previous_kernel_parameters=$(qvm-prefs --get <VMname> kernelopts) # Get current kernel parameters
      $ qvm-prefs --set <VMname> kernelopts "<previous_kernel_parameters> audit=0"


Then, restart your VM.

Once your troubleshooting is done, don’t forget to remove this kernel parameters, it makes troubleshooting VMs not starting easier.
