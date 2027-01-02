set -e
npx esbuild main.js --bundle --outfile=bundle.js --log-level=warning
rm -rf st; node film.mjs list "$1" st
cd st; montage $(ls | sort -V) -resize ${3:-300x} -tile $2x -geometry +4+4 ../${4:-a}.jpg
