# PHP builds for LaravelChamp

PHP 8.2–8.5 for Apple Silicon, built with [static-php-cli](https://github.com/crazywhalecc/static-php-cli),
with two differences from its official builds:

- curl is built **without c-ares**, so PHP finds local development domains through `/etc/resolver`.
- **Xdebug** is built as a loadable extension.

## Building

Actions → "Build PHP for LaravelChamp" → "Run workflow". It also runs every Monday and then only builds
the versions for which php.net has a new patch release; `force` rebuilds all of them. Each run that builds
creates a release with all four versions (unchanged ones are copied from the last release);
the app reads `releases/latest/download/versions.json`.

GitHub switches off scheduled workflows in public repositories after 60 days without activity;
you can switch them on again on the Actions page.
