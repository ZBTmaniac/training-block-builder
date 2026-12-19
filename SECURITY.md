# Security and privacy

## How do I report a problem privately?

Please don't open a public issue or feedback post. Issues and feedback posts are public, so anyone could read the details before there's a fix.

Instead, use GitHub's private report form: open the repository's **Security** tab and choose **Report a vulnerability**, or go straight to
https://github.com/ZBTmaniac/training-block-builder/security/advisories/new. Only the maintainer can see what you send.

Helpful things to include:

- What the problem is, and what someone could do with it.
- Steps to see it happen, such as a file, a link, or the screens you went through.
- The app version (shown at the bottom of the Whole plan tab), and your browser and device.

Please don't include real personal data or a working Intervals.icu API key. Made-up examples are fine.

## What happens after I report?

This is a one-person, free project, so there's no fixed timeline, but reports are read and answered as soon as possible, usually within a week. You'll hear whether it's confirmed, and when a fix is published. If you'd like credit in the release notes, say so.

## What counts as a security problem?

Anything that could expose or change someone's data without them choosing it. For example:

- Text from a file, backup, shared link, or Intervals.icu showing up as working HTML or script in the page.
- The app contacting any site other than itself and intervals.icu.
- The Intervals.icu API key leaving the device in any way other than a request to intervals.icu, including in a backup, export, or share link.
- "Erase everything" or "Forget my key" leaving data behind.

Training advice you disagree with isn't a security problem. Please send that as feedback instead.

## How does the app protect people's data?

- No accounts, no server, no tracking, and no outside code. Everything is saved in the browser on the device.
- A content security policy in the page lets it run only its own script and connect only to itself and intervals.icu.
- Everything that comes from outside (uploaded files, pasted tables, backups, shared links, and Intervals.icu replies) is checked and escaped before it's shown. Oversized or damaged files are rejected with a message. `tests/hostile.py` tries to break each of these on every change.
- The Intervals.icu key is stored only on the device and sent only to intervals.icu. "Forget my key" removes it, and "Erase everything on this device" removes all of the app's saved data.
- The test workflow has read-only permissions, and its GitHub Actions are pinned to exact commits.
