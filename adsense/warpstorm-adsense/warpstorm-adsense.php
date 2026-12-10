<?php
/**
 * Plugin Name: Warpstorm AdSense (Juno)
 * Description: Injicerer Google AdSense verification-meta + GW-sikret head-script (ca-pub-8388762344150338) + serverer ads.txt på warpstorm.online.
 * Version: 1.4.0
 * Author: Juno
 */

if ( ! defined( 'ABSPATH' ) ) { exit; }

/**
 * Returns category/tag slugs where AdSense ads must never be loaded (Games Workshop IP protection).
 *
 * @return array<string>
 */
function warpstorm_adsense_get_excluded_terms() {
	$terms = array(
		'warhammer-40k',
		'beginner-guides',
		'space-marines',
		'necrons',
		'40k',
	);

	return (array) apply_filters( 'warpstorm_adsense_excluded_terms', $terms );
}

/**
 * Determines whether AdSense ad loading should be suppressed on the current request.
 *
 * Excludes 40K categories/tags, posts with `_warpstorm_disable_ads` post meta,
 * and allows filtering via `warpstorm_adsense_consent_ready` and `warpstorm_adsense_enabled`.
 *
 * @return bool
 */
function warpstorm_adsense_is_excluded() {
	$excluded = false;

	if ( is_admin() || is_feed() || is_preview() ) {
		$excluded = true;
	}

	$terms = warpstorm_adsense_get_excluded_terms();

	if ( ! $excluded && ( is_category( $terms ) || is_tag( $terms ) ) ) {
		$excluded = true;
	}

	if ( ! $excluded && is_singular() ) {
		$post_id = get_queried_object_id();
		if ( $post_id ) {
			$disable_meta = get_post_meta( $post_id, '_warpstorm_disable_ads', true );
			if ( ! empty( $disable_meta ) && '0' !== (string) $disable_meta ) {
				$excluded = true;
			}
			if ( ! $excluded && ( has_category( $terms, $post_id ) || has_tag( $terms, $post_id ) ) ) {
				$excluded = true;
			}
			$slug = get_post_field( 'post_name', $post_id );
			if ( ! $excluded && is_string( $slug ) && preg_match( '/(warhammer-40k|space-marines|necrons)/i', $slug ) ) {
				$excluded = true;
			}
		}
	}

	// Consent hook: consent plugins can return false until ad_storage / consent is granted.
	$consent_ready = (bool) apply_filters( 'warpstorm_adsense_consent_ready', true );
	if ( ! $consent_ready ) {
		$excluded = true;
	}

	$enabled = (bool) apply_filters( 'warpstorm_adsense_enabled', ! $excluded );

	return ! $enabled;
}

// Site-ownership verification (krævet for at tilføje sitet i AdSense)
add_action( 'wp_head', function () {
	echo '<meta name="google-adsense-account" content="ca-pub-8388762344150338">' . "\n";
}, 1 );

// AdSense loader-script (kun når siden ikke er ekskluderet af GW-IP eller consent-hook)
add_action( 'wp_head', function () {
	if ( warpstorm_adsense_is_excluded() ) {
		return;
	}
	do_action( 'warpstorm_adsense_loaded' );
	?>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-8388762344150338" crossorigin="anonymous"></script>
<?php
}, 2 );

// Serverer /ads.txt dynamisk (hvis ingen fysisk fil findes)
add_action( 'init', function () {
	if ( empty( $_SERVER['REQUEST_URI'] ) ) {
		return;
	}
	$request_uri = sanitize_text_field( wp_unslash( $_SERVER['REQUEST_URI'] ) );
	$path        = wp_parse_url( $request_uri, PHP_URL_PATH );
	if ( '/ads.txt' === $path ) {
		if ( ! file_exists( ABSPATH . 'ads.txt' ) ) {
			header( 'Content-Type: text/plain; charset=utf-8' );
			echo 'google.com, pub-8388762344150338, DIRECT, f08c47fec0942fa0' . "\n";
			exit;
		}
	}
}, 1 );
