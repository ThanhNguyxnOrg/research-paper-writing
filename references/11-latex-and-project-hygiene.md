# LaTeX, manuscript sources, and project hygiene

## 1. Treat source organization as a collaboration choice

A single `main.tex` can make global search easy for some teams; split files can improve modularity and collaboration for others. Neither layout is universally superior. Preserve the project's established structure unless there is a concrete reason to change it.

When inspecting a LaTeX project:

- find the root document by locating `\begin{document}` or build configuration;
- identify included files and subfiles;
- inspect all `.bib` databases and referenced figure assets;
- check the template/class file and package requirements;
- distinguish generated files from source files;
- avoid deleting or renaming project files without explicit authorization.

## 2. Keep the project reproducible and navigable

Use clear names, remove obsolete copies only after confirming they are unused and backed up, preserve version-control history, and document build dependencies. Keep source code for figures when possible. Record which file is authoritative for each manuscript version.

Do not require Dropbox, Overleaf, a particular editor, or a single-file source layout unless the team explicitly adopts that workflow.

## 3. Compile safely

If compilation is requested and the environment supports it:

- inspect the build instructions before running commands;
- avoid `--shell-escape` unless necessary and trusted;
- do not execute untrusted build scripts blindly;
- capture warnings and errors;
- rerun enough times for cross-references and bibliography resolution;
- report package/font limitations and unresolved warnings.

A successful compile is not proof that content, references, figures, or page limits are correct.

## 4. PDF and source consistency

Check that the PDF corresponds to the current source, not an old build. Verify page count, text extraction, figures, captions, links, bookmarks, math rendering, comments/annotations, and final metadata as appropriate. After final edits, rebuild and inspect the resulting PDF.

## 5. Submission hygiene

Before public release, inspect source bundles for private comments, unused files, reviewer responses, credentials, internal notes, and hidden metadata. Remove only after confirming the file is not required and after preserving an appropriate backup.
