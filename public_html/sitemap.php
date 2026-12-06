<?php
require __DIR__ . '/private/seo.php';
header('Content-Type: application/xml; charset=utf-8');
$U = seo_base();
$pages = ['', 'column/', 'column/custom-surfboard-order/', 'column/one-of-a-kind-surfboard/', 'column/unique-surfboards/', 'column/mid-length-surfboard/', 'column/how-to-choose-surfboard/', 'column/pu-vs-eps/', 'column/surfboard-tail-types/', 'column/surfboard-fin-setup/', 'column/surfboard-repair/', 'column/shirasuka-surf-guide/', 'column/shaper-vs-stock/', 'column/surfboard-care/', 'privacy.html'];
echo '<?xml version="1.0" encoding="UTF-8"?>' . "\n";
echo '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' . "\n";
$dated = ['column/minamiboso-surfing/' => '2026-11-25', 'column/original-surfboard/' => '2026-11-26', 'column/chiba-south-surfing/' => '2026-11-27', 'column/ripstix-surfboard/' => '2026-12-01', 'column/splash-shirasuka/' => '2026-12-02', 'column/shaper-yoshida-masayuki/' => '2026-12-03', 'column/minamiboso-sightseeing/' => '2026-12-04', 'column/minamiboso-surf-trip/' => '2026-12-05', 'column/minamiboso-surf-experience/' => '2026-11-29', 'column/splash-surf-trial/' => '2026-12-07', 'column/minamiboso-access/' => '2026-12-08', 'column/wadaura-whale/' => '2026-12-09', 'column/splash-surf-stepup-school/' => '2026-12-10', 'column/minamiboso-flower-picking/' => '2026-12-11', 'column/minamiboso-gourmet/' => '2026-12-12', 'column/splash-surf-stay-daytrip/' => '2026-12-13', 'column/nojimazaki-lighthouse/' => '2026-12-14', 'column/minamiboso-strawberry/' => '2026-12-15', 'column/minamiboso-rainy-day/' => '2026-12-16', 'column/minamiboso-day-trip/' => '2026-12-17', 'column/minamiboso-family/' => '2026-12-18', 'column/wadaura-beach/' => '2026-12-19'];
$latest = '2026-10-30';
foreach ($dated as $p => $d) if (rx_today() >= $d) $latest = max($latest, $d);
foreach ($pages as $p) {
  $upd = ['column/pu-vs-eps/' => '2026-11-30', 'privacy.html' => '2026-11-30'];
  $lm = ($p === '' || $p === 'column/') ? $latest : ($upd[$p] ?? '2026-10-30');
  echo '  <url><loc>' . htmlspecialchars($U . $p, ENT_XML1) . '</loc><lastmod>' . $lm . '</lastmod></url>' . "\n";
}
foreach ($dated as $p => $d) {
  if (rx_today() < $d) continue;
  echo '  <url><loc>' . htmlspecialchars($U . $p, ENT_XML1) . '</loc><lastmod>' . $d . '</lastmod></url>' . "\n";
}
echo '</urlset>' . "\n";
