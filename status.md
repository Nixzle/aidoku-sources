# Aidoku Source Status

Status last changed: 2026-12-25T02:41:15+00:00

Last website sweep: 2026-12-25T02:41:04+00:00
Website reachability, package delivery and chapter reading are separate checks.
[Public feed acceptance](https://github.com/Nixzle/aidoku-sources/actions/workflows/public-acceptance.yml) | [Functional source checks](https://github.com/Nixzle/aidoku-sources/actions/workflows/functional-smoke.yml)

- Maintained: 116
- Legacy-only: 43
- Manually quarantined: 5
- Automatically quarantined: 14
- Degraded/under observation: 21

## Required source health

- **Atsumaru** (`en.atsumaru`): healthy (healthy); reader not certified by reachability
- **Comix WS** (`en.comixws`): healthy (healthy); reader not certified by reachability
- **MangaDistrict** (`en.mangadistrict`): healthy (healthy); reader not certified by reachability
- **Read Comics Online** (`en.readcomicsonline`): degraded (cloudflare_protected); reader not certified by reachability

## Quarantined

- **Aqua Manga** (`en.aquamanga`): The site/parser changed and the source needs a rewrite before it is installable again. ([upstream issue](https://github.com/Aidoku-Community/sources/issues/605))
- **Comix** (`en.comix`): Comix v140 was published and verified byte-for-byte but failed the owner's iPhone reading acceptance (reported 2026-11-02; exact error not yet captured). Earlier versions also failed. Source remains manually quarantined; do not treat its green CI as chapter success. See docs/COMIX_DEVICE_RECOVERY.md for a publisher-hosted replacement route without deleting the library. ([upstream issue](https://github.com/Aidoku-Community/sources/issues/814))
- **Fire Scans** (`en.firescans`): The configured source domain does not currently resolve.
- **Qi Scans** (`en.qiscans`): The configured source domain does not currently resolve.
- **ReadComicOnline** (`en.readcomiconline`): The original ReadComicOnline service has no live domain; use en.readcomicsonline instead. ([upstream issue](https://github.com/Aidoku-Community/sources/issues/639))
- **en.grimscans** (`en.grimscans`): unreachable for 3 consecutive daily checks
- **Hennoveltranslations** (`en.hennoveltranslations`): unreachable for 3 consecutive daily checks
- **en.hijalascans** (`en.hijalascans`): unreachable for 3 consecutive daily checks
- **LewdManhwa** (`en.lewdmanhwa`): unreachable for 3 consecutive daily checks
- **Madokami** (`en.madokami`): unreachable for 3 consecutive daily checks
- **en.mangasect** (`en.mangasect`): unreachable for 3 consecutive daily checks
- **en.mangatx** (`en.mangatx`): unreachable for 3 consecutive daily checks
- **en.manhuagold** (`en.manhuagold`): unreachable for 3 consecutive daily checks
- **MKissa** (`en.mkissa`): unreachable for 3 consecutive daily checks
- **Rizz Fables** (`en.rizzfables`): unreachable for 3 consecutive daily checks
- **S2Read** (`en.s2read`): unreachable for 3 consecutive daily checks
- **Toonx** (`en.toonx`): unreachable for 3 consecutive daily checks
- **Toonz** (`en.toonz`): unreachable for 3 consecutive daily checks
- **WebtoonClub** (`en.webtoonclub`): unreachable for 3 consecutive daily checks

## Under observation

- **Armageddon** (`en.armageddon`): 0 failed sample(s); forbidden; last probe 2026-12-21T22:05:12+00:00
- **BatCave** (`en.batcave`): 0 failed sample(s); cloudflare_protected; last probe 2026-12-25T02:41:04+00:00
- **Hive Scans** (`en.hivescans`): 1 failed sample(s); http_error; last probe 2026-12-25T02:41:04+00:00
- **Kaizen Scan** (`en.kaizenscan`): 0 failed sample(s); cloudflare_protected; last probe 2026-12-25T02:41:04+00:00
- **Ken Scans** (`en.kenscans`): 0 failed sample(s); forbidden; last probe 2026-12-25T02:41:04+00:00
- **Lagoon Scans** (`en.lagoonscans`): 0 failed sample(s); forbidden; last probe 2026-12-25T02:41:04+00:00
- **Luna Toons** (`en.lunatoons`): 0 failed sample(s); cloudflare_protected; last probe 2026-12-25T02:41:04+00:00
- **Rage Scans** (`en.ragescans`): 0 failed sample(s); cloudflare_protected; last probe 2026-12-25T02:41:04+00:00
- **Raven Scans** (`en.ravenscans`): 0 failed sample(s); cloudflare_protected; last probe 2026-12-25T02:41:04+00:00
- **Read Comics Online** (`en.readcomicsonline`): 0 failed sample(s); cloudflare_protected; last probe 2026-12-25T02:41:04+00:00; protected as a required source
- **Renascans** (`en.renascans`): 0 failed sample(s); forbidden; last probe 2026-12-25T02:41:04+00:00
- **Thunder Scans** (`en.thunderscans`): 1 failed sample(s); tls_failure; last probe 2026-12-25T02:41:04+00:00
- **Toonkotsu** (`en.toonkotsu`): 0 failed sample(s); cloudflare_protected; last probe 2026-12-25T02:41:04+00:00
- **ValirScans** (`en.valirscans`): 0 failed sample(s); cloudflare_protected; last probe 2026-12-25T02:41:04+00:00
- **WebtoonXYZ** (`en.webtoonxyz`): 0 failed sample(s); cloudflare_protected; last probe 2026-12-25T02:41:04+00:00
- **Weeb Central** (`en.weebcentral`): 0 failed sample(s); forbidden; last probe 2026-12-25T02:41:04+00:00
- **E-Hentai** (`multi.ehentai`): 0 failed sample(s); restricted; last probe 2026-12-25T02:41:04+00:00
- **Kagane** (`multi.kagane`): 0 failed sample(s); cloudflare_protected; last probe 2026-12-25T02:41:04+00:00
- **MangaDot** (`multi.mangadotnet`): 0 failed sample(s); cloudflare_protected; last probe 2026-12-25T02:41:04+00:00
- **MyReadingManga** (`multi.myreadingmanga`): 0 failed sample(s); cloudflare_protected; last probe 2026-12-25T02:41:04+00:00
- **OniSaga** (`multi.onisaga`): 0 failed sample(s); cloudflare_protected; last probe 2026-12-25T02:41:04+00:00
