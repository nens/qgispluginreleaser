qgispluginreleaser
==========================================

Add-on for zest.releaser for releasing QGIS plugins.

Zest.releaser can be extended, see its `entrypoints documentation
<http://zestreleaser.readthedocs.org/en/latest/entrypoints.html>`_.

What we do:

- We hook into the "release" step and create a zipfile with a version number
  and copy it to the current directory. You can scp it to a server afterwards.

- In the "prerelease" and "postrelease" steps we change the version number in
  the (mandatory) QGIS ``metadata.txt`` file.

Note: a QGIS plugin doesn't have a ``setup.py``, so you'll need to add a
``version.txt`` or ``version.rst`` or ``VERSION`` file so that zest.releaser
recognizes the current directory as a releasable project and so that it can
find the version number somewhere. Simply put the version number ("1.2") by
itself on the first line. A newline at the end is fine.


Installation
------------

You'll have to install it globally (or in a custom virtualenv) as qgis plugins
normally don't have a full python setup.

The plugin checks whether there's a ``metadata.txt`` (lowercase) with a
``qgisMinimumVersion`` string inside it. If found, the plugin runs. Otherwise
it stays out of the way. So it should be safe to install globally.


Preparing the plugin archive
----------------------------

The release hook runs ``make zip`` in the tag checkout. Commit a Makefile with
a ``zip`` target there. You can write one by hand or adapt the Makefile from
QGIS Plugin Builder. The target must leave the archive in the checkout root,
even if your usual packaging command puts it in a build directory.

For example, if the checkout contains a ``myplugin/`` directory with
``__init__.py`` and ``metadata.txt``, this Makefile uses the ``zip`` utility::

    .PHONY: zip
    zip:
            zip -r myplugin.zip myplugin

Start the recipe line with a literal tab. If your existing ``make package``
already creates the right ZIP in the checkout root, use ``zip: package``
instead. Check the result in a clean checkout with ``make zip`` and
``unzip -l myplugin.zip``. The entries should start with ``myplugin/``.

For release 1.2, the hook copies ``myplugin.zip`` to ``myplugin.1.2.zip`` in
the original working directory. Keep unrelated ZIPs out of the checkout
root, since the hook copies all matching archives. A failed build or a
missing archive stops the release.


Development of the plugin
-------------------------

Use ``uv`` for installing the project in development. Some commands::

    $ uv run pytest
    $ pre-commit run --all
