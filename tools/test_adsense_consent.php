<?php
/** Standalone regression test; WordPress and ad requests are stubbed. */
define('ABSPATH', __DIR__ . '/');
$state = [];
function flag($name) { return !empty($GLOBALS['state'][$name]); }
function add_action($hook, $callback, $priority = 10) {}
function apply_filters($hook, $default) { return $GLOBALS['state'][$hook] ?? $default; }
function is_admin() { return flag('admin'); }
function is_feed() { return flag('feed'); }
function is_preview() { return flag('preview'); }
function is_category($terms) { return flag('category_archive'); }
function is_tag($terms) { return flag('tag_archive'); }
function is_singular() { return !flag('archive'); }
function get_queried_object_id() { return 7; }
function get_post_meta($id, $key, $single) { return $GLOBALS['state']['meta'] ?? ''; }
function has_category($terms, $id) { return flag('category'); }
function has_tag($terms, $id) { return flag('tag'); }
function get_post_field($name, $id) { return $GLOBALS['state']['slug'] ?? 'wet-palette-diy'; }
require dirname(__DIR__) . '/adsense/warpstorm-adsense/warpstorm-adsense.php';
$consent = ['warpstorm_adsense_consent_ready' => true];
$force = $consent + ['warpstorm_adsense_enabled' => true];
$cases = [
    ['no CMP', [], true],
    ['denied consent', ['warpstorm_adsense_consent_ready' => false], true],
    ['string consent denied', ['warpstorm_adsense_consent_ready' => 'false'], true],
    ['positive consent', $consent, false],
    ['disable filter', $consent + ['warpstorm_adsense_enabled' => false], true],
    ['enabled cannot bypass no consent', ['warpstorm_adsense_enabled' => true], true],
    ['protected category', $force + ['category' => true], true],
    ['protected tag', $force + ['tag' => true], true],
    ['protected category archive', $force + ['category_archive' => true, 'archive' => true], true],
    ['protected tag archive', $force + ['tag_archive' => true, 'archive' => true], true],
    ['protected slug', $force + ['slug' => 'best-warhammer-40k-army'], true],
    ['explicit exclusion', $force + ['meta' => '1'], true],
    ['admin', $force + ['admin' => true], true],
    ['preview', $force + ['preview' => true], true],
    ['feed', $force + ['feed' => true], true],
];
$fail = 0;
foreach ($cases as [$name, $state, $expected]) {
    if (warpstorm_adsense_is_excluded() !== $expected) {
        fwrite(STDERR, "FAIL: $name\n");
        ++$fail;
    } else {
        echo "PASS: $name\n";
    }
}
exit($fail ? 1 : 0);
