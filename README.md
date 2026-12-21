# saminabano.com

The website of Samina Bano.

The pages are put together by the program in `build/`. Each time it runs, it reads the parts that change from an editor: the lists that grow (talks and articles, press, paintings, fellowships and awards), the moments of "My story", the figures and the yearly chart. It lays them out with the fixed words and pictures kept here, and GitHub Pages publishes the result.

- `build/make.py` builds the site into a folder.
- `build/words.py` holds the fixed words, and `build/pictures/` the fixed pictures.
- `build/editor.py` reads the editor. Only what is published there is read.
- `.github/workflows/` runs the build when something is published in the editor, when a file here changes, and on a regular check.

The words, photographs and paintings are © Samina Bano. Please ask before reusing them.

The typefaces are Inter and Newsreader, used under the SIL Open Font License. The licences are in `build/fonts/`.
