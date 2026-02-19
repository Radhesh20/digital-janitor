# Digital Janitor

**A zero-friction, one-click file organizer for chaotic Downloads folders.**

> **Want the easy, 1-click Windows executable?** > You don't need to touch Python to use this. [Download the free .exe on my Gumroad here](https://radheshk.gumroad.com/l/digitaljanitor).

## The Problem
Is your Downloads folder a massive, chaotic dumping ground of installers, PDFs, random images, and `.zip` files? Mine was. I got tired of sorting it manually, so I wrote a lightweight script to do the heavy lifting for me. 

Digital Janitor instantly organizes your messy folders into neat, categorized sub-folders based on file extensions.

## Features
* **Zero friction:** One click and your folder is clean.
* **Smart Sorting:** Automatically groups files into logical directories (Images, Documents, Programs, Archives, etc.).
* **Lightweight:** Runs instantly with minimal overhead.
  
##  How it Works
The script scans the target directory and moves files into the following precise sub-folders based on their extensions:

* `📁 Images` (.jpg, .jpeg, .png, .gif, .svg, .webp, .bmp)
* `📁 Presentations` (.ppt, .pptx)
* `📁 Words` (.doc, .docx, .txt)
* `📁 PDFs` (.pdf)
* `📁 ebooks` (.epub, .mobi)
* `📁 Spreadsheets` (.xls, .xlsx, .ods, .csv)
* `📁 Installers` (.exe, .msi, .dmg, .pkg, .deb, .iso)
* `📁 Archives` (.zip, .rar, .7z, .tar, .gz)
* `📁 Video` (.mp4, .mkv, .avi, .mov, .flv)
* `📁 Audio` (.mp3, .wav, .flac, .m4a)
* `📁 Code` (.py, .js, .html, .css, .java, .cpp, .json)
* `📁 Photoshop` (.psd, .ai)
## For Developers (Running from Source)
If you prefer to audit the code and run the Python script yourself rather than downloading the compiled `.exe`, you can easily do so.

Clone this repository:
   ```bash
   git clone https://github.com/radheshkumar/digital-janitor.git
