===========
Screenshots
===========
.. TODO Screenshots update

.. image:: /attachment/doc/r4.0-xfce-desktop.png
   :alt: Qubes Desktop running Xfce 
   :width: 100%

The default desktop environment is `Xfce4 <https://www.xfce.org/>`__.


----

.. image:: /attachment/doc/r4.0-xfce-three-domains-at-work.png
   :alt: Qubes OS desktop with overlapping windows from three domains: work (blue), work-web (yellow), and untrusted (red). Each window’s colored frame and title bar identify its domain.
   :width: 100%


In this example, the word processor runs in the *work* :term:`qube`, which has been assigned the :color:blue-500:`blue` label. It is fully isolated from other qubes, such as the *untrusted* and the *work-web* qube. The *untrusted* qube is assigned the :color:red-600:`red` label, the red color standing for “Watch out!” and “Danger!”, since this qube is used for random Web browsing and news reading. The *work-web* qube is assigned the :color:yellow-400:`yellow` label and is used for work-related Web browsing that is not security critical. All of these applications run in different qubes each of which has its own X server, filesystems, etc. Notice the different color frames (labels) and qube names in the titlebars. These are drawn by the trusted Window Manager running in :term:`dom0`, and apps running in qubes cannot fake them.


----



.. image:: /attachment/doc/r2b3-windows-seamless-filecopy.png
   :alt: Qubes OS desktop showing a file being sent from a Windows qube to another using the context menu.
   :width: 100%


Windows qubes are fully integrated with the rest of the Qubes OS system: this includes things such as secure, policy governed, inter-qube file copy, clipboard, and generally our whole elastic qrexec infrastructure for secure inter-qube RPC! Installing :doc:`/user/templates/windows/qubes-windows-tools` adds these integration features. Qubes can also use :ref:`user/templates/windows/qubes-windows:windows as a template` as the shared root filesystem for multiple app qubes, while keeping each app qube's private data separate, just like Linux qubes.


----

.. image:: /attachment/doc/r2b3-windows-seamless-1.png
   :alt: Windows seamless mode on a Qubes OS desktop. Each window has a colored frame and title bar identifying its Windows qube, showing Windows apps integrated alongside the desktop.
   :width: 100%

Qubes can also run Windows 7 in seamless mode, integrated into the common Qubes trusted desktop, just like Linux qubes. This requires :doc:`/user/templates/windows/qubes-windows-tools` to be installed in the Windows qube first. Seamless mode for Windows 10 and 11 is experimental and may not work reliably.


----

.. image:: /attachment/doc/r4.0-password-prompt.png
   :alt: A blue-framed passphrase prompt titled [qubes] appears over a red Tor Browser window. The blue frame and title bar identify the prompt as belonging to the [qubes] domain, while the browser beneath it is in an untrusted domain.
   :width: 100%


You can always see clearly to which qube a given window belongs. Here it’s immediately clear that the passphrase-prompting window belongs to some qube with the :color:blue-500:`blue` label. When we look at the titlebar, we see *[qubes]*, which is the name of the actual qube. Theoretically, the untrusted application (here, the red Tor Browser running in a :term:`disposable`) beneath the prompt window could draw a similar looking window within its contents. In practice, this would be very hard, because it doesn’t know, e.g., the exact decoration style that is in use. However, if this is a concern, the user can simply try to move the more trusted window onto some empty space on the desktop such that no other window is present beneath it. Or use the KDE Present Windows effect. A malicious application from an untrusted qube cannot spoof the whole desktop because the trusted Window Manager will never let any qube take control over the whole screen. Its titlebar will always be visible.


----


.. image:: /attachment/doc/r4.3/tray.png
   :alt: Qubes OS desktop panel showing tray icons, including icons from other qubes. The red network icon belongs to the NetworkManager running in a separate networking qube
   :align: center
   :scale: 100%


Qubes is all about seamless integration from the user’s point of view. In the above screenshot you can see how it virtualizes tray icons from other qubes. Notice the network icon is in red. This icon is in fact managed by the Network Manager running in a separate :term:`net qube`.


----



.. image:: /attachment/doc/r4.0-manager-and-sysnet-network-prompt.png
   :alt: Qubes desktop showing a NetworkManager prompt in a red-framed window. The red frame identifies the dialog as running in the unprivileged networking qube.
   :width: 100%


All the networking runs in a special, unprivileged :term:`net qube`. (Notice the red frame around the Network Manager dialog box on the screen above, which reflects the color assigned to the net qube.) This means that in the event that your network card driver, Wi-Fi stack, or DHCP client is compromised, the integrity of the rest of the system will not be affected! This feature requires Intel VT-d or AMD IOMMU hardware (e.g., Core i5/i7 systems).


----


.. image:: /attachment/doc/r4.3/qubes-os-update.png
   :alt: Qubes Update window listing qubes and templates with available updates, letting the user select which ones to update
   :width: 100%

Qubes lets you update all the software in all the qubes all at once, in a centralized way. This is possible thanks to Qubes’ unique template technology. Note that the user is not required to shut down any qubes for the update process to run. This can be done later, at a convenient moment, and separately for each qube.


----


.. image:: /attachment/doc/r4.0-copy-paste.png
   :alt: Qubes desktop showing information window about data securely copied to the global clipboard
   :width: 100%


Qubes supports secure text copy-and-paste operations between qubes. Only the user can initiate these operations using special key combinations. :kbd:`Ctrl-Shift-C` is the default shortcut for copying content from a qube. Other qubes have no access to the clipboard buffer, so they cannot steal data from the clipboard. Only the user decides which qubes should be given access to the clipboard, which is accomplished by selecting the destination qubes’ window and pressing the default :kbd:`Ctrl-Shift-V` combination.


----


.. image:: /attachment/doc/r4.0-copy-to-other-appvm-1.png
   :alt: Qubes OS file manager showing the option to copy a selected file to another app qube, initiating a user-controlled file transfer between qubes
   :width: 100%


.. image:: /attachment/doc/r4.0-copy-to-other-appvm-2.png
   :alt: Qubes OS displays a dom0 confirmation dialog for a file transfer between qubes, asking the user to approve or cancel the copy.
   :width: 100%

Qubes also supports secure :doc:`file copying and moving between qubes </user/how-to-guides/how-to-copy-and-move-files>`.


----


.. image:: /attachment/doc/r4.3-domU-filemanager-disp-pdfviewer.png 
   :alt: A file manager in an app qube shows a PDF selected, with an option to open it in a disposable qubei.
   :width: 100%


.. image:: /attachment/doc/r4.3-domU-filemanager-disp-pdfviewer-open.png
   :alt: PDF viewer displaying a document opened from a disposable qube. The window’s colored frame and title bar identify the qube it is running in.
   :width: 100%


Qubes' unique :term:`disposable` qubes allow the user to open any file in a disposable in a matter of seconds! A file can be edited in a disposable, and any changes are sent back to the original file.

----


.. image:: /attachment/doc/r4.0-convert-to-trusted-pdf-1.png
   :alt: File manager context menu showing the option to convert a PDF to a trusted PDF using a disposable qube.
   :width: 100%


.. image:: /attachment/doc/r4.1-converting-pdf.png
   :alt: Qubes desktop showing progress bar for PDF conversion process
   :width: 100%

Qubes provides an advanced infrastructure for programming inter-qube services, such as a PDF converter for untrusted files, described in `this article <https://blog.invisiblethings.org/2013/02/21/converting-untrusted-pdfs-into-trusted.html>`__.


----


.. image:: /attachment/doc/r4.3/settings-firewall.png
   :alt: Qube Settings window open to the Firewall tab, showing controls for limiting the qube’s outgoing network connections and specifying allowed destinations.
   :width: 100%

Qubes provides a dedicated firewall that itself runs in an isolated *sys-firewall* qube, both a :term:`net qube` and a :term:`service qube`.


----


And some more screenshots:

.. image:: /attachment/doc/r4.0-xfce-red-and-green-terminals.png
   :alt: Qubes desktop with terminal windows open from different qubes, each with own color assigned.
   :width: 100%


.. image:: /attachment/doc/r2b3-windows-seamless-2.png
   :alt: Windows application windows running in seamless mode on the Qubes desktop, with colored frames and title bars identifying the qube each window belongs to
   :width: 100%

