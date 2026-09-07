# CURRENT — Phase 12D.1: candidato normalizado

Este suplemento tiene prioridad para el estado actual. El contenido anterior
conservado debajo es evidencia histórica de Phase 12/12A: sus expresiones
«actual», «vigente», índices vacíos, hashes y siguientes autorizaciones describen
aquellas ejecuciones, no sustituyen este suplemento ni autorizan repetir staging.

El propietario autorizó exactamente 26 eliminaciones de whitespace ordinario,
84 normalizaciones de EOF y seis conversiones de hard break Markdown a `<br>`.
No cambian palabras, funcionalidad, dependencias, rutas ni permisos. Se conservan
los 608 paths aprobados, las tres eliminaciones de producto y la exclusión de
SQLite/media/cache; no se repiten las 114 retiradas ni las 515 acciones originales.
Los cuatro documentos de manifiesto 01/02/03/04 reciben únicamente suplementos
de consistencia; no se reasigna autoría ni se borra la aprobación histórica.

La validación debe ejecutarse de nuevo sobre una materialización nueva del índice.
Los resultados efectivos, tree ID, blobs, modos y SHA-256 finales de los 608 archivos
se fijan exclusivamente en el manifiesto externo de Phase 12D.1, sin hashes
circulares de estos suplementos ni tree ID incrustado en documentación versionada.
Los PASS históricos no se presentan como una ejecución nueva.
RELEASE_SHA=NOT_YET_CREATED. RELEASE_COMMIT=NOT_YET_AUTHORIZED.
No commit/tag/push, historia, rotación externa ni despliegue quedan autorizados.

## Huellas vigentes de los 88 paths normalizados

La siguiente tabla sustituye SOLO las afirmaciones de hash vigente de estos paths
en las tablas históricas inferiores y en los manifiestos históricos relacionados.
Las huellas antiguas siguen siendo hechos históricos. Los demás archivos de
producto conservan sus hashes. Los documentos 01/02/03/04 se identifican por sus
blobs y hashes en el recibo externo, evitando referencias circulares.

Las dos entradas Markdown con seis saltos preservan párrafos y contenido mediante
SEMANTIC_PRESERVING_MARKDOWN_BREAK_NORMALIZATION. Las otras 86 entradas reciben
SEMANTIC_NEUTRAL_WHITESPACE. El baseline 00 también cambia únicamente por su EOF;
su versión histórica y huella se preservan en el árbol BEFORE y recibos previos.

| Path | SHA-256 histórico BEFORE | SHA-256 vigente normalizado | Normalización |
| --- | --- | --- | --- |
| `company/templates/list_patient.html` | `b4b4eaee71e2f508899d5cab727f713b27871f58f0b89deb60387f43e4d8a189` | `684ff644357305e569e5e2405daa8278490bb1a759739283e67f91bd833cfa9b` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/adr/ADR-001-backend-technology.md` | `efa89e6bfe22ac634c56b90a0cafb491dfc00a1208723e2d24baad9ada00f427` | `0c18bb933768478617a21b31073b7dc13fc186caf9ce2a02b93aac27dc6a6cd9` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/adr/ADR-002-frontend-technology.md` | `7a45b9d2b1235f1b76f2ef21b38a65c82cd00461a2c55b6e90cecceb8d768c21` | `5ab123ab594a0719793361fd99d306dc6f5893f4934fd0651ba66eee6392e6f8` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/adr/ADR-003-database.md` | `4572139ca78c89e3312e655a9b8eae61bbef16aa24979bf33d1fe6f630aef426` | `4e96b3f938229f5e45b9ebdf8807c625ece549969079b70bfd62765e74ae9b08` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/adr/ADR-004-authentication.md` | `199f1b257b0fa7d6eddb47df193ad7c987546e81a24e30dba903d018082ae222` | `b857427a2fa3e0015a762587d257c24f400a2ab816cbfaf5d360c7241e86da29` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/adr/ADR-005-architecture.md` | `accff0e677321dca890a8d752f81a416b41c8bbb4c2aca6e56e5ed35ad5242e7` | `3c6fc3c1f65412b7121dbbfac4b7527c2c7761d3e0eb1b238475abb984bac44f` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/adr/ADR-006-background-processing.md` | `4343e52d841d37e2fae99e3ea3405cfb921e1774f7761b3e545d6f1dbdde6408` | `2ba8d2e8edd887cd1d6fa1d62a58375d2e1c459241bab27f61b23898b12510c1` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/00_EXECUTIVE_SUMMARY.md` | `dc40a73f99ecbde6b5e30db4090164b5871199266f637572451de73067045766` | `2a7cada7661d17f23b38825566442f7e1ee8a25ff7e83ffeaa2c48e42ad752a6` | SEMANTIC_PRESERVING_MARKDOWN_BREAK_NORMALIZATION |
| `docs/modernization/02_FUNCTIONAL_MAP.md` | `d5201ee83679159d494aaa6f17f91b607e16e2e1c7af1121f421e53bc97a87e0` | `a29298aed1e0c22d9789a6370eeb58e30ce3db52a55238c724c10dba14b4fad9` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/03_CURRENT_DATA_MODEL.md` | `b159420e7718d2538bce2a5b5c3e3947c1eca34119d563400e2b1acad85d5a37` | `35d34a374268f58ae864be94959a2a3a90474ea9ca5fa5ba5ff1ad3524f72914` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/05_TECHNICAL_DEBT.md` | `00bae0bac572edb6ca045ccad042ff0ce5a4a8ff0e121482009f118ee2d1b5e4` | `4d24da991b2cc2866ee5eb90bc20bafd36c2c48cff6a1b30599358c32a09924e` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/06_TECHNOLOGY_COMPARISON.md` | `7011aa4add68cc9eba37ce32df7fdc266bab3c4a61a8e8ba095e4885c5754a0c` | `5fb8f7e68b18f2f64e24ec21d2466bd22b42a925ad453f8703e320f0d5dc3aa6` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/07_ASYNC_ANALYSIS.md` | `593fb32078f33fad3cc0cadd371e4f90b8771f4953163f297a1a8cc261b78365` | `d2a70d5d7bd794f33b253ead316819d56c56bdd05bca6674f5f2cba2a86d84e3` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/08_TARGET_ARCHITECTURE.md` | `0b6b1144bdd91878356500a73ffdbfed2a0431d7d311cb0fb633b88b87e9fe0e` | `aadf38fd5dac8f562296103a2ec4214636bb71cabd58f5e7af803a8cea7fc9f7` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/09_MIGRATION_PLAN.md` | `0fa960991d94b2850a1ab8dcd86101aa8f0713b4dd27af177792b99c4b486c8b` | `633a29c9bc8caae3c352d4d91ac87870d4a7674003861846af82d6056f887a3d` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/10_DATABASE_MIGRATION.md` | `551b05ca7ab6e440fd54c0b755e330b3253795038a5dff1a49725a81de7b5d42` | `bd0d7f4c6449b7872a2dd1273d2e69e143959f95d3e75d921b7f057fed49e702` | SEMANTIC_PRESERVING_MARKDOWN_BREAK_NORMALIZATION |
| `docs/modernization/11_API_CONTRACT.md` | `861a6001ed3018697e66b9cb1f96fcfabe3f60fcf89d8c07b96dafc99e0b3c54` | `a6c0d5d3a7edaef266a1f0667db2dc899963ab360dc33a72045e4fc6d013a150` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/12_TEST_STRATEGY.md` | `6291f29c0cf7aac29558c4d1a15efde7d8c336c8634195113045dc938040434e` | `688a06d7231ac65db2a7779075eff45cc9551bc66488181be66ec9fb984c9242` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/13_DEPLOYMENT_STRATEGY.md` | `865fdc4896b6dedf0dc2a725f1cc92149ba1ac047a6d434e021e825367c26f33` | `4f278804c738e615812635a1bd7ef7d1636eb644041a2e0fae5026febba7fb3d` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/14_RISK_REGISTER.md` | `67db9db9166973d6d6e3f5f7d5dffc2084072a80ec7e77f8c7c8defa8f6fc50c` | `85c7bb6489e582886af7533e0a0df1b38e4742e9550296a37e5ffc7044cad473` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/15_ROLLBACK_PLAN.md` | `118a92a99210d7fa786ef5c00d5747cccea123de14ee6f322128c32e1fcb6962` | `c29b42da26104892a1537737ca9e27ebdfd3a406271405cbfcfe0913e498dd12` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/16_FUTURE_GROWTH_STRATEGY.md` | `42109cddb1f0a642b06dd924c8027e1d18350781c1dfe539a9c0ca705d3c08b6` | `3553792c2b3bd6af67c7dc96d20f5252334893ae299b1be9a856c3af7a1a0c7e` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/17_FUNCTIONAL_MIGRATION_MATRIX.md` | `0ce462195e8ef1891760a46697af1d0f64b2a7a92336a8bb773a2116fd68e15d` | `cf7950607347b77f658db75998b1117c9eecd2ccb9aaef985f00677582556729` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-1/01_GIT_BASELINE.md` | `ae04a5a83fdf42e28eda21b9f1e98076d6a318ba7a605f19e1563fee2b396c04` | `aede184de2dee36c3e7f7958f1e0e6538521cfb5167f2ba9e91874f4e79ab9da` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-1/02_POSTGRESQL_SOURCE_OF_TRUTH.md` | `182ed7e187d57181dadaa369655229dfa2018c6cad87b418dd77fd6efd47fc07` | `78de1a241a634d4caa2f6917c33dd98198a4b0baecfede3d1645d2a287dde9cc` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-1/03_DEPENDENCY_RECONCILIATION.md` | `2ab0ff4c238a4164263252e0c429bf4801ed7620ebc30c0901068b2d5351076a` | `7a0c62286366e377f12db6c041d2b09f56d583f3257892b90f26ee6c5a10b58e` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-1/04_MIGRATION_STATE.md` | `1637bdb8f66897ce1eaa6d87ec629a54a1ea242831430f9ce4ebadf601aa24fc` | `24331b4fa7ab3cdfbc8bbe2ce22e18722b75e37cb536e1d6ed2c7a5f31b76d79` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-1/05_REPRODUCIBLE_ENVIRONMENT.md` | `ad7cc1ef854116c2302a994858631b5ef4e3cbe24217c4f5283d0e480a130b0f` | `ca5f7e68da7ba5f1f198186c23ce36f591e9a7a5e5261b50387e9cf4f2e326a2` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-1/06_PHASE_1_RISK_AND_BLOCKERS.md` | `0368553d4f12709168222d9a473756e8d8209732ba8ba36e03aa366aca6c9ddd` | `a0f432d0385f8e86f3320493216c9d1da21f3a622b58d2dfa2e25bc059b82ea5` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-1/07_PHASE_2_HANDOFF.md` | `ea8c384413f85dbb5b2058366d11d3065c45771a9e77f8aef7afad2057606068` | `a679d8e55ee2e3e816f6174add9d593ad681759e4a71e18f2e503210fced0559` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-10/03_REACT_AUTH_ARCHITECTURE.md` | `c629dc9891aa4f62b84561d370e4f3cdcdd55a7833b8134ccdb70340bf54f262` | `2191c0dbc1147d7ce73974cf4f386b1d9d7d02de69481b6dc6d3d0444931e0bb` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-10/05_LOGIN_RATE_LIMIT_UX.md` | `3ab9c8ae48329a61b941c6bce8bca2a6c015a32f10d86044c99003fc3556a1a2` | `4e61db3503d67bc51d2d94f5c1666fc47e21a2e35155e5508dc77aa97834d8b3` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-10/07_AUTH_AUDIT_VALIDATION.md` | `59d944bd8e502f86391244b66d63f8b7249be71327e4830c6f10724012afddd3` | `ad2ae3ca2810cbba99db0dbccf36919997ce9e4e5d04df819e965055f7d26464` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-10/08_AUTH_SECURITY_REVIEW.md` | `57992d1a11128842fc4c558b06d054618fb77aa9254bb0cf121d482e1d3cf166` | `27e3d3f19ea8f8e38a13d2f92af85e94a3240010ca1c1f00a8a2886df7018cb3` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-10/11_STRANGLER_STATUS.md` | `7b0fbc46980d5525ea81ba1ec81a9cc2114fb03f1fc4e27e23b134e3d681c799` | `0477a2f60d0afcdb9ec2a4eae2a52f380c3bb93dd6ba918abae5f632a8f4ba43` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-10/12_NEXT_PHASE_DECISION.md` | `575d5761586457713079cfa64e2a2b63cc6d9250b0615bd7af806c7a75926131` | `5ec0f7b552b894211114a26945a15d04838d2d848a36c3295061842f4d69b1c7` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-12/00_PRE_ACTION_BASELINE.md` | `5a7483ec7487b60959a9e1622792e93fb82afd9047042e8f13ecd510156e8973` | `941e9f6393964a07a0c4e9f3abe3e8f03e9c3cedf0370f713ca1e5bb7c058612` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-1b/01_DATA_RECONCILIATION.md` | `2b4035e4eeaf3a619055d780ccffa7017b4463132078c9160e6c31dc0d28a10a` | `0a39a30b889bde25ad24c73cfda6e9fd02ce96f2f784224d83efc8b786e1b733` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-1b/02_MIGRATION_RECONCILIATION.md` | `85ba1e8c0c415eaab4ab91f89822bf0c92ec5a073f8cc2f8a2789cb1e3837334` | `7d5b26512fd103274a8de980b9dd7fc206dc046a60ecb4e61adccb9b3ca1e220` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-1b/04_BACKUP_AND_RESTORE_VALIDATION.md` | `ecea08b751b9c744ecb5d49a415d7cd33f328004f288ebb6717d8785c5bd9824` | `1907e81871f2012347182aad739b4d098916a9b60244a6bf91eff7985e7bebdb` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-1b/05_LEGACY_RUNTIME.md` | `581803f86aa6b42050687257d41522b9a531f28d613b2ed1c9be06fc68bf3591` | `3b90a35dfc4b8e4591d2dec7788b7e313f325b32db38fb78d3002c2f09791a63` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-1b/06_BASELINE_VALIDATION.md` | `58451abe3a050e15e02b376b8d491571f8af3248dcd659df31197951eef63c5b` | `d70e30955da245a9d7f0a9b8ab694c76c17ff16d119606a28e4d84097d1342ed` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-1c/01_LEGACY_DELTA_FREEZE.md` | `810e54d3a8ee229b5f44c1f2af8328c273b03e3c63f15759a0f5215fea6a347b` | `dfcac45fb5b2599d9173933801f882aeb0aae005aaecc926373a27b631a99b4b` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-1c/02_MIGRATION_FORWARD_REPRODUCIBILITY.md` | `0490b2a007b38ead25dda49c2315f3def43ef6f00bd673e34b1a869c00d093df` | `2f57bc76bbb9c6de98173c72116f78745affbbc60afb8c9667bb9106fdb70fcb` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-1c/03_SCHEMA_EQUIVALENCE.md` | `633339de9d1e8af81f54fc47b9c51e580cf4c2b9515145c1d98972956dc7d733` | `386041655d278516be5772d221d7a91de07dea341dff9e9c4126a02977630b1f` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-1c/04_UNTRACKED_MIGRATION_CLASSIFICATION.md` | `4f4227ffb9d871e03949ee01e8e77d7aa494947d3a488c7d7455bef1d09997f0` | `3d0206da2eb201325e1ef439a3757379c75ef9a391065a2a674807f24b41b78b` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-1c/05_SECRET_REMEDIATION.md` | `b07515253116bfe94bd4792a99527bea4d54017b6fd86e2ba5f8c10d047001e5` | `2834fe09073f8642044b205b31462e3f7e0fd90b434abd78da7ab9b097dc7ff4` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-1c/06_POSTGRESQL_TEST_DATABASE_STRATEGY.md` | `bc83ff39ce4a0a7ff63f92622f7a519ef911441ff159f30c8a734ec8d8e0a2e5` | `46c2fbe72aa86d5483fa4dbdd3e95dcb5a3b6c9ad159bdb748965dc05e932084` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-1c/07_PHASE_2_FINAL_READINESS.md` | `6a968a538b3c164e8b64b51af45c66dc322e293c737aa6239601ce527044e424` | `6d48fcc530117778fc13eaa9d8fa6790bc3f5985dc8f9b8fd5de76bf1416db18` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-3d/02_CSP_READINESS.md` | `336345f0a3c6279b70bd5e30fdeee5b3d3ed4943f9edfb95fa5f892533faa41c` | `c24242e34fd25b1a25778fb29f7543547856adfa833c03ebb6cb173a7a970760` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-3d/03_DJANGO_DEPLOY_CHECK.md` | `5a94f9027228f5e1049af75dcc6139f1962d90a77f7d48348138d89809bd0fe7` | `571101e7644dd5b4e743b95c4a8dc36ff504eb3437c4a1e6cfa7502352074820` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-3d/04_SESSION_SECURITY.md` | `5b845e09eb16826c66c43b363b0d29847f9560488430321aa4fa5887b4c1f209` | `8dae9fb8d4bea9efc9ae0ac728b62d498b381be70a5f7627a339daf9191af456` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-3d/09_PRODUCTION_SECURITY_CONFIGURATION.md` | `adb90b92f6a2b4df41347dc2478b7b2face13721b46b9a854a351579cbf40f2b` | `91b2a1f95c62412e9eeddaec71a7e86af56c391bec1cbfa094e8f27f2d1b6bd8` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-3d/11_PHASE_4_HANDOFF.md` | `33db96ed5ded07737927db64bb1eeaf8c9485f626ea8a4624bebbc65b23ca185` | `bfd0be229a6fd4f7583d9603860a3dfce3e15ca40699bfc93f3087badd52e872` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-4/00_PRE_CHANGE_BASELINE.md` | `5199329b4d0aa2bf9854a9a7fe5f32da770fffb9282b5afb831c3e6a170af1b5` | `772684001ab92c855e0a8a0441ba6d303e80464de6ff8e98384ce1e41cb52fbd` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-4/01_REPOSITORY_CHANGE_PROVENANCE.md` | `d6fb8a6571d90285e1cbc4e13cc71c22a563ff0639dac89a1a96de49e227659c` | `3e586c733c96bc8f136ac3b764f4be103f3d8bf468473abd406da4c008d13162` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-4/02_PROTECTED_MIGRATION_VERSIONING.md` | `c374f9cb0f2a509aaf47dc658d6496a6577841391ac659ae597d56b743d9bb03` | `4173217182395554afe5521bed5abd26b337f82d68b441aa14b0ac788206379a` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-4/03_DEPENDENCY_INVENTORY.md` | `ad80203b4d671e8f7a9f3c50d8a4d43f083f965ccf6b60a2546e29786e733c70` | `87b5a355b93da9cf1979958264e371efb5512bc5ff064246cc1f31860c5240a4` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-4/04_CELERY_FINAL_AUDIT.md` | `addc80c2417622afaeef63c4f95c25b9ace02a0ed421ae8257bfcb46cd6a2473` | `5dcc82f576c05bb8e1121efe865b198685aa228f5b060740f6f458ff198c8f34` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-4/05_DEPENDENCY_SECURITY_DELTA.md` | `b6668b18b35963d8b456e9d8951a735f30ef2e27b141c60277f6a82b7006371a` | `5d026599f177dfae6078db09fbe08ef8e81a8b925466f4db7767d0b47e17cffa` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-4/06_SETTINGS_CONSOLIDATION.md` | `4fa8bce21287e6ecc5533b2193d7e16e22f8c05532cfe7fa8d9b44c1b82d8fa3` | `2cf2c15d103f4353fe29f8c8e4684b67c3f5cdf415136c0d21ea3a030dc59978` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-4/07_CHECKPOINT_MANIFEST.md` | `2cebd2057ae23318293f88bd7a6f9eb763b02e83f53f6bc0177b355d936715d5` | `b32fb0bfb22f6a533d91be2866a5395930e2048f887a100f05d7f9f79542354e` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-4/09_PHASE_5_READINESS.md` | `988cc6df1a5177a45262aae977723e9d40f80e2c9267971a1502b24ce0706997` | `db3d3dacd371ad94a10c532f58b50b678feb870acc85729d4c18e99ee91f134c` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-8e/03_REPORT_ACCESS_AUDIT_REQUIREMENT.md` | `9744ac5d5c9a439278f1b4b5c54a620847f2bb8aa0ab4b36aadccb8ce5d0aa4b` | `67b6c23b6b1c446162d478f35f33b2ea045014219d174bc481eea4d81a2530a1` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-8e/06_REPORT_VIEW_MIGRATION.md` | `d0473359c854b6d415ab2a647fae651182a707e613cd6efca34ac1d08a6488bb` | `0cf1a4d9a2e16539ad5e04a06f1fa60d50637a38fc572dcd54ea89f54adf0cc9` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-8e/07_FRONTEND_SECURITY_REVIEW.md` | `433655a719ce91b1b3cf81d7d3c1b07959ff2929cb956acb3b9def6a44a6ab85` | `71b62e9cb5b9e49955194500cc431dd74349b1ddea26fc3aafef9559c2297cd2` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-8e/08_FRONTEND_TEST_RESULTS.md` | `577d6448a05340f50e6563bd1825dc5d79764f6f74ecc59cfecf2e3eae03acfe` | `f2f345ddcf6f5cc4cd07004d30eb3b7b88600f888bb18f3adcdf091486f6968f` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-8e/09_BACKEND_SECURITY_VALIDATION.md` | `76b619bf6d799ad7b6038a9a9e5bc705aa61c899a2bf4f9825a7700e7d70b117` | `99c2c31e68f5a0ee07de126007bfaf63c5c56db056b979af3a97a9d395e2a22c` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-8e/10_BUILD_AND_AUDIT_RESULTS.md` | `dbc6c7b1f0af7c007dda305f189809edba941c2b72429a7480d63177ee379e83` | `23c1238e66d6dcf1bf62fa24e287b3949d1458808c73541124aacacf0e68d965` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-8e/11_STRANGLER_STATUS.md` | `c32379d822fe3f6500731a454ffc96ce980a0773d8c17f7475dcabdeff7aff36` | `6d71daf382eaeccd1dab07ddb0854fd1a068cb91157a8f77e33d904bd7465487` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-8e/12_NEXT_PHASE_DECISION.md` | `c0896f544f3e8c8ae961d3811468da5b726e347a35e2442aa10af48ed342395d` | `4966bad8e6de25410f77e7c17be38c2442c29b89d6d7b09e48fc7bda80a8abd9` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-9/01_AUDIT_ARCHITECTURE.md` | `a65504a464c19b53083fae759db0c8608b90df9478e2fc8cb71b5e7f4627a7f5` | `e7d35f5f79e5937c751697c926bcb51a3bc8afca365757bdde78250230445d16` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-9/02_AUDIT_FAILURE_POLICY.md` | `4c12972b3ae0b9983a39f42cdaf1a1bf82e0b6b2a954788d55faffd49b4f062b` | `79c50453e14ed336896cf64e7b9d19258464b4cef9452cc82b3e4cd9f9c726be` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-9/03_WRITE_IDEMPOTENCY_POLICY.md` | `1d1358c84c576d5185ac463ed33d69161af24b12d6b52efe0444ed39fde4c8a6` | `c41b345a4870d5773474142398c6d8081b496d1389da64202c707fdc9810a118` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-9/04_PRODUCTION_PROXY_ARCHITECTURE.md` | `b1f4f09fc713fc7956885c97f47850602489d601f2a0535bb274ddc5487d3d41` | `40474d8b62f08dff67a5213653369269ff1e18b3f79b0eaf1e74cef54580d7ab` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-9/05_EXTERNAL_SECRET_ROTATION_RUNBOOK.md` | `bd4b7783298952817473440501a6a745f2594c8b840912febdd6a789de8b6b17` | `7114203e4d6b86f54021b67ccde8449c1738244df6db3219010cb6413106e286` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-9/06_GIT_HISTORY_REMEDIATION_RUNBOOK.md` | `b9b3f10f335c1ec862c0ddaf90443ed76a16087686eee7d869e0407ef41ba7b0` | `5cca0146b0f9cd9988baaacdc69f5cf0fa7d055b048f224cde0a3093d33ecb90` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-9/07_SECURITY_SCHEMA_CHANGES.md` | `fc81d89e2f7fcdfd45586b059d0291c60c713baad0266d596c161add0210fe9c` | `bb237060e521289db96cba38db34e6900718facac6b403a6b8d1b80cb5da3ef1` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-9/08_RATE_LIMITING_IMPLEMENTATION.md` | `518706969010b895039214847d4f86435a7c2b3ad5b92b8524868fcc2f356bad` | `c3f93413f7f80f5c65983895c3a00f98571646e2de48155c07cf4e2e591e95a2` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-9/09_REQUEST_CORRELATION_MODEL.md` | `34d21cd8f7082b9fecf3dc3f463766a80a76b6f5d481f4e1d16691afb59a30ae` | `6370a89b769fd5af1d23fe0714bc07de5c12adf22b2293cf47fa554bb088870e` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-9/10_REACT_CSP_POLICY.md` | `1c2f4c8d032ce18a1f689b711dd70e5a9bb6aa6ef89eb83540bed794587303f3` | `c630afbc5a276ee6e057f6c886fca68390932b8f818efe403ecc07cdd12f480e` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-9/11_PRODUCTION_SECURITY_CONTRACT.md` | `1fc30888efc78eafed6f30efd05f242b6b6a40fcb83477e5f483c589f9b9fb3c` | `851455f546d25d2d8eb5f266cebb943f74998c97872b1fea1775b833cf13b441` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-9/12_PREPRODUCTION_GATE_RESULTS.md` | `95f15d7b5084f9d74ae7c341d3c0d025e75392aaa5bf28afd389de20f2258dce` | `a4646f7f6f047ca044ffa465028aecba5645bb2ce670bffd310a397f409d08e3` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-9/13_CHECKPOINT_MANIFEST.md` | `432e752575ee4f72a5fa1673f9728d078384eee70794d2825a60a93d628c199f` | `16ba594ef87660330e92158396599786570d52a5b4d5e1cc12de9ba782c29a89` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/phase-9/14_PHASE_10_HANDOFF.md` | `5f1b125b576fe16d197626ed8a5d1343c52ca5cb1656317fcfcdd425ed08b799` | `ff0449ff13340987bb9eb99fe1d8f3429ea8775e09d70df6cb9971ff2a48bc67` | SEMANTIC_NEUTRAL_WHITESPACE |
| `exam/templates/reports/reportExam01.html` | `eef4e20533eab7d6d36895e56c485dbcfaaa77b4c4eda8efe720e7a38130c728` | `9c629077b6e400a44acc361857780304e5a83290816f2483f128f8d9b69a9517` | SEMANTIC_NEUTRAL_WHITESPACE |
| `exam/templates/stream/streamExam.html` | `4f5577a788b5e2edd35a67f8c164dd1cefc575d933cc71ce5070cb883a6ccc01` | `9fd78355d40c01613fa4cc395fddc293b568d97b186145845a391d421970499c` | SEMANTIC_NEUTRAL_WHITESPACE |
| `user/templates/home.html` | `8ffe9370913d776cdba55725a421a2d734d22536e721771d63b9443536ae2e21` | `87dd549f345155f0f8b1975861e17d64d0fcaf6e9fb2697e6162636705c51e21` | SEMANTIC_NEUTRAL_WHITESPACE |

## Alcance de la autorización vigente

OWNER_APPROVED_WHITESPACE_NORMALIZED_SNAPSHOT aplica a los cuatro snapshots mixtos
identificados en 04. Esta autorización sustituye solamente sus bytes normalizados,
no su procedencia histórica. No hay nuevos paths ni decisiones RC_HOLD.
El plan 02 histórico no debe reconstruir el índice actual.

---

## Registro histórico conservado íntegramente

# Phase 12 — Release candidate file manifest

## Estado vigente: decisión del propietario, Phase 12A — 2026-09-06

Repositorio `exam_core`; branch `main`; HEAD `c45f19188b3b990dd2fb39a9387204199d6cf261`.

`PHASE_12A_STATUS = PASS`.
`OWNER_DECISIONS_MATCH_CURRENT_STATE = YES`.
`OWNER_APPROVED_CURRENT_SNAPSHOT = YES`.
`SAFE_RELEASE_COMPOSITION = YES`.
`RC_HOLD = 0`.
`UNKNOWN_UNRESOLVED_DECISIONS = 0`.
`COMMIT_PLAN = READY_FOR_STAGING_APPROVAL`.
`RELEASE_SHA = NOT_YET_CREATED`.

El propietario aprueba los 12 snapshots mixtos completos, las dos eliminaciones
y el favicon del anterior RC_HOLD. Las 13 huellas coinciden EXACTAMENTE con el
manifiesto Phase 12 y las dos ausencias persisten. Se conserva Capture/JS completo,
comentarios, CSRF, mensajes neutros y todo settings.py; no se dividió ni reescribió
ningún hunk. La autoría histórica desconocida NO se reasigna ni se afirma resuelta.
La decisión de composición sí queda resuelta: ver 04_OWNER_RC_DECISIONS.md.

La retirada futura de 114 entradas del índice está aprobada EN PRINCIPIO. Esta
fase NO ejecuta git add, git rm --cached, commits, tags, push, historia ni despliegue.
Siguiente autorización: APPROVE_RC_STAGING_AND_INDEX_CLEANUP. SAFE se refiere
solo a composición; validación del árbol staged y aprobación de commit pendientes.
READY_FOR_PRODUCTION=NO.

## Inventario actual / árbol proyectado

| Medida | Valor |
| --- | ---: |
| Modificados rastreados | 54 |
| Eliminados rastreados | 19 |
| Untracked físicos, incluyendo 04_OWNER_RC_DECISIONS.md | 484 |
| Total de cambios físicos inventariados | 557 |
| RC_INCLUDE (acciones por path) | 515 |
| Archivos presentes en RC_INCLUDE | 512 |
| Eliminaciones de producto incluidas | 3 |
| RC_EXCLUDE dentro del diff | 42 |
| RELEASE_CANDIDATE_INDEX_REMOVE | 114 |
| CACHE_METADATA / SQLITE_LEGACY / CLINICAL_MEDIA | 91 / 1 / 22 |
| Paths base rastreados sin cambios que permanecen | 96 |
| RELEASE_CANDIDATE_INCLUDE_FINAL_TREE (archivos presentes) | 608 |
| RC_HOLD anterior / actual | 15 / 0 |
| UNKNOWN_OWNER_DECISIONS | 0 |
| Staged paths / commits / tags / pushes / rewrite | 0 / 0 / 0 / 0 / 0 |

Aritmética: 499 elegibles anteriores + 15 decisiones del propietario + 1 documento
nuevo = 515 acciones. Incluyen las ausencias de celery.py, exam_core/celery.py y
patient/templates/list_patient.html, no tres archivos físicos. El árbol futuro
contiene (515 - 3) + 96 = 608 archivos; también equivale a 241 rastreados - 114
excluidos - 3 eliminaciones + 484 untracked. Las 42 exclusiones del diff son
SUBCONJUNTO de las 114 retiradas del índice, no se suman dos veces. Los 12 archivos
mixtos siguen teniendo clasificación histórica mixta, pero ya no son RC_HOLD.

Los 607 archivos presentes no sensibles anteriores a este documento fueron
comprobados; ningún path/estado/hash elegible difiere del manifiesto anterior.
La nueva documentación es el único incremento de composición de esta fase;
01/02/03 se actualizan y 00 permanece byte-idéntico. No se ejecutaron tests nuevos.
Los PASS backend 388 / frontend 146 corresponden al baseline Phase 12, no a un
árbol staged aún inexistente.

## Conteos históricos de Phase 12 (2026-09-05)

| Concepto | Antes de documentos Phase 12 | Con estos cuatro documentos |
| --- | ---: | ---: |
| Modificados rastreados | 54 | 54 |
| Eliminados rastreados | 19 | 19 |
| Untracked físicos no ignorados | 479 | 483 |
| Total paths con cambio | 552 | 556 |
| RC_INCLUDE elegibles, aún no autorizados | 495 | 499 |
| RC_HOLD | 15 | 15 |
| RC_EXCLUDE dentro del diff | 42 | 42 |
| Mixtos preusuario/modernización | 13 | 13 |
| Archivos con UNKNOWN_HUNKS | 12 | 12 |
| Paths sin clasificación | 0 | 0 |
| Paths staged | 0 | 0 |

Los 499 RC_INCLUDE son 498 archivos presentes y la eliminación ya existente de
`exam_core/celery.py`. Los 15 RC_HOLD son 12 archivos mixtos y 3 cambios
preexistentes del usuario (dos eliminaciones y un favicon). UNKNOWN_FILES en el
informe final cuenta archivos con hunks no atribuibles, NO paths sin inventariar.

Git status abreviado agrupa directorios: 113 entradas (54 M / 19 D / 40 ??).
No usar 40 como número de archivos untracked. `git status --porcelain=v1 -z
--untracked-files=all` fue expandido path a path. La tabla incluye también estos
cuatro documentos nuevos; no se atribuyen los demás cambios a Phase 12.


## Evidencia de procedencia

Se leyeron íntegramente los siguientes manifiestos. P4/P6 preservan la lista de
13 mixtos; los demás identifican trabajo acumulado, no una historia de commits.
Los paths abreviados de P9/P10/P11 se expandieron a sus archivos reales. Varias
fases de modernización en un frontend nuevo NO se presentan como trabajo exclusivo
de la última fase ni como autoría pre-Phase1: se propone un único snapshot integrado.

- `docs/modernization/phase-10/13_CHECKPOINT_MANIFEST.md`
- `docs/modernization/phase-11/17_CHECKPOINT_MANIFEST.md`
- `docs/modernization/phase-11a/07_CHECKPOINT_MANIFEST.md`
- `docs/modernization/phase-4/01_REPOSITORY_CHANGE_PROVENANCE.md`
- `docs/modernization/phase-4/07_CHECKPOINT_MANIFEST.md`
- `docs/modernization/phase-5/13_CHECKPOINT_MANIFEST.md`
- `docs/modernization/phase-6/12_CHECKPOINT_MANIFEST.md`
- `docs/modernization/phase-7/13_CHECKPOINT_MANIFEST.md`
- `docs/modernization/phase-8/13_CHECKPOINT_MANIFEST.md`
- `docs/modernization/phase-8b/11_CHECKPOINT_MANIFEST.md`
- `docs/modernization/phase-8c/13_CHECKPOINT_MANIFEST.md`
- `docs/modernization/phase-8d/13_CHECKPOINT_MANIFEST.md`
- `docs/modernization/phase-8e/13_CHECKPOINT_MANIFEST.md`
- `docs/modernization/phase-9/13_CHECKPOINT_MANIFEST.md`

Comprobación histórica Phase 12, no repetida en Phase 12A: el literal SECRET_KEY histórico recuperable en HEAD se
comparó en memoria contra 603 archivos actuales no excluidos; coincidencias 0.
No se emitió su valor. Esto NO es un escaneo completo de historia ni prueba de
rotación/revocación externa.

También se consultaron Phase 1/01_GIT_BASELINE, Phase 3B (pacientes/exámenes),
Phase 3C (CSRF/WebSocket/rutas), Phase 4 (Celery/settings), y la evidencia
operativa Phase 11/11A enumerada en 00_PRE_ACTION_BASELINE.


## RELEASE_CANDIDATE_INCLUDE / EXCLUDE: lista exacta de cambios

RC_INCLUDE y los tres tipos RC_INCLUDE_OWNER_APPROVED forman la allowlist de
acciones, siempre sobre archivos COMPLETOS. D significa conservar una eliminación
ya existente. RC_EXCLUDE nunca añade contenido local/sensible al release.
Las huellas originales de código se preservan. Guion en documentos de la serie
Phase 12 evita hashes circulares; el registro del árbol staged fijará sus blobs.
Las redacciones clínicas son identificadores, nunca paths para ejecutar en shell.

| Path | Git | Clase | Evidencia | Decisión | SHA-256 |
| --- | --- | --- | --- | --- | --- |
| `.DS_Store` | M | LOCAL_ONLY + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | `1ac8e97e3b68f660d7f5f4fe7832ddc854b270920da7376ef1436f2a01da221b` |
| `.env.example` | ?? | DEPLOYMENT | phase-11, phase-4, phase-9 | RC_INCLUDE | `b4022dadf3fb0292db1d94e3d4afded601028f730ebc8c847e1a4c4848c86757` |
| `.gitignore` | ?? | MIXED_PROVENANCE | P4/P6: pre-Phase1; ver revisión de hunks | RC_INCLUDE_OWNER_APPROVED | `bd1e208f006a4a5069a0661a1266bfa3be6409f072ed8dbbc4f031baab6363a8` |
| `celery.py` | D | LEGACY_PRESERVED | P4/P6: pre-Phase1; aprobación propietario | RC_INCLUDE_OWNER_APPROVED_DELETION | — |
| `company/__pycache__/forms.cpython-311.pyc` | M | LOCAL_ONLY + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | `e011ae78ee7fa8151b7d51721a252d1aa1ebab66812d6c725111e04eb02ac440` |
| `company/__pycache__/models.cpython-311.pyc` | M | LOCAL_ONLY + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | `9b2f42ff8be0b834475ab00503e940122fb3195158ffe5cbe0610872b7ef7ef7` |
| `company/__pycache__/urls.cpython-311.pyc` | M | LOCAL_ONLY + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | `05bbff80385820dfeb7b39f3436715033ea245e03c38cad4fc04dcb855ada9d9` |
| `company/__pycache__/views.cpython-311.pyc` | M | LOCAL_ONLY + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | `11acc4173b8d461dbe87070fdaa3686614966ed54a7a36a22654f06605d6d1d9` |
| `company/api/__init__.py` | ?? | PRODUCT_CODE | phase-7 | RC_INCLUDE | `4a4018237b0a8707e5ec3567315304cc8f9079b212682075e04da55b13902786` |
| `company/api/serializers.py` | ?? | PRODUCT_CODE | phase-7 | RC_INCLUDE | `bb8041fbf263bc73bdec625fc7c5533d514d6c39cd7d68b9937374cca6879721` |
| `company/api/urls.py` | ?? | PRODUCT_CODE | phase-7 | RC_INCLUDE | `480c18cf1650df54dffe0cba4af205c83114c3bffcad086c2693b8968d658cf1` |
| `company/api/views.py` | ?? | PRODUCT_CODE | phase-7 | RC_INCLUDE | `9d67c8ed204dbee2f604863b42e0cee866f4411c9ed5b439043751a28f28e3c8` |
| `company/authorization.py` | ?? | SECURITY | phase-4 | RC_INCLUDE | `4f5e9f822ac98dfb098c9dde7a189382eb74f3755c95e7c70c7d42d45845cbc5` |
| `company/migrations/0027_company_custom_signature_text_and_more.py` | ?? | MIGRATION | phase-4, phase-5 | RC_INCLUDE | `c6b49f583348f6a54cd407639c472d58bbe64945716b8d9cbe3621cfcb3138d8` |
| `company/selectors.py` | ?? | PRODUCT_CODE | phase-6, phase-7 | RC_INCLUDE | `2223cb0af77b62ea3a73fecf90246de9200ae38450229c8ed693b7f3dd6bcb05` |
| `company/services.py` | ?? | PRODUCT_CODE | phase-6, phase-9 | RC_INCLUDE | `24c063b3ce2f6ad041a11392d221ee3819e0126ce14c1add2ef3ea16e74e554b` |
| `company/templates/list_patient.html` | M | MIXED_PROVENANCE | P4/P6: pre-Phase1; ver revisión de hunks | RC_INCLUDE_OWNER_APPROVED | `b4b4eaee71e2f508899d5cab727f713b27871f58f0b89deb60387f43e4d8a189` |
| `company/templates/location/city/city.html` | M | PRODUCT_CODE | phase-4 | RC_INCLUDE | `eafd630e717c10ac445fcc6c0981b7f632ccb47af463e01c0ef512495a82a703` |
| `company/templates/location/city/list_city.html` | M | PRODUCT_CODE | phase-4 | RC_INCLUDE | `683c1032d46e6bc19275989b447c6eaa5937871b6fc0b9f6fad87b0da6f63f80` |
| `company/templates/location/country/country.html` | M | PRODUCT_CODE | phase-4 | RC_INCLUDE | `a7e15601bacaf9a4ca7e7b4995781b99145a8561971bdcd628aa95edd2a3f196` |
| `company/templates/location/country/list_country.html` | M | PRODUCT_CODE | phase-4 | RC_INCLUDE | `a71ffb07863d1169f79a7b70c5a55cf74f2274a273607c29549c23dd84dc9387` |
| `company/templates/location/province/list_province.html` | M | PRODUCT_CODE | phase-4 | RC_INCLUDE | `6bd641dddb20cc795bff97cc21ad0ed18572faedac6801cd5cc9abfdaa4d31b6` |
| `company/templates/location/province/province.html` | M | PRODUCT_CODE | phase-4 | RC_INCLUDE | `5916002e951ab7654252c0ec22044a551e6f7943880e06a71c9eae76547eccd1` |
| `company/templates/membership/list_membership.html` | M | PRODUCT_CODE | phase-4 | RC_INCLUDE | `b3f4cdb9d4b911f164032eee89add63820b2a1bb9447376a887ff412dd81354f` |
| `company/templates/membership/membership.html` | M | PRODUCT_CODE | phase-4 | RC_INCLUDE | `c9437c9c44fe86ca2828f7608d129f765d4657cc4feedfd52851a08a73339c0a` |
| `company/urls.py` | M | PRODUCT_CODE | phase-4 | RC_INCLUDE | `4468e082585a99908d5a009842d849922bc0b12c4cfbcb875584d741450c19eb` |
| `company/views.py` | M | PRODUCT_CODE | phase-4, phase-6, phase-9 | RC_INCLUDE | `8d78abe2796f8f4b3513fd9eb81241b9a7dd25936659e03e8433204ce241e9d4` |
| `db.sqlite3` | M | LEGACY_PRESERVED + SECRET_OR_SENSITIVE + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` |
| `deploy/gunicorn.conf.py` | ?? | DEPLOYMENT | phase-11 | RC_INCLUDE | `386fd552fdc8a07fd35e23acc5972d65ed23c619e8e93ef80cdc64ccaff9502f` |
| `deploy/nginx/diagnosys.conf.template` | ?? | DEPLOYMENT | phase-11, phase-9 | RC_INCLUDE | `152f13842ba59609fbc6d9db27bcb35ca0e3e38297221a91b4a57e1ab8dd7dda` |
| `diagnosys_api/__init__.py` | ?? | PRODUCT_CODE | phase-7 | RC_INCLUDE | `0b247a1bf1317ade94e20126d4803bf441aacc0f1d4229df7a0a5c36f22fb8e3` |
| `diagnosys_api/exceptions.py` | ?? | PRODUCT_CODE | phase-11, phase-7 | RC_INCLUDE | `8bcca8b53bc1d6b086adb6231659f33e6340491a06fbc0de25e44372a9e75c5e` |
| `diagnosys_api/pagination.py` | ?? | PRODUCT_CODE | phase-7 | RC_INCLUDE | `b6919e083a806bc832ecd1fa77830ab95506671e68eb54a7b4ffea52012e1084` |
| `diagnosys_api/urls.py` | ?? | PRODUCT_CODE | phase-7 | RC_INCLUDE | `54465cfddf57fe6a2f65ae95d13ff332afd4a87d692b9fffd89cba2de3a3b55a` |
| `docs/adr/ADR-001-backend-technology.md` | ?? | DOCUMENTATION | AUDIT (P4) | RC_INCLUDE | `efa89e6bfe22ac634c56b90a0cafb491dfc00a1208723e2d24baad9ada00f427` |
| `docs/adr/ADR-002-frontend-technology.md` | ?? | DOCUMENTATION | AUDIT (P4) | RC_INCLUDE | `7a45b9d2b1235f1b76f2ef21b38a65c82cd00461a2c55b6e90cecceb8d768c21` |
| `docs/adr/ADR-003-database.md` | ?? | DOCUMENTATION | AUDIT (P4) | RC_INCLUDE | `4572139ca78c89e3312e655a9b8eae61bbef16aa24979bf33d1fe6f630aef426` |
| `docs/adr/ADR-004-authentication.md` | ?? | DOCUMENTATION | AUDIT (P4) | RC_INCLUDE | `199f1b257b0fa7d6eddb47df193ad7c987546e81a24e30dba903d018082ae222` |
| `docs/adr/ADR-005-architecture.md` | ?? | DOCUMENTATION | AUDIT (P4) | RC_INCLUDE | `accff0e677321dca890a8d752f81a416b41c8bbb4c2aca6e56e5ed35ad5242e7` |
| `docs/adr/ADR-006-background-processing.md` | ?? | DOCUMENTATION | AUDIT (P4) | RC_INCLUDE | `4343e52d841d37e2fae99e3ea3405cfb921e1774f7761b3e545d6f1dbdde6408` |
| `docs/modernization/00_EXECUTIVE_SUMMARY.md` | ?? | DOCUMENTATION | AUDIT (P4) | RC_INCLUDE | `dc40a73f99ecbde6b5e30db4090164b5871199266f637572451de73067045766` |
| `docs/modernization/01_CURRENT_ARCHITECTURE.md` | ?? | DOCUMENTATION | AUDIT (P4) | RC_INCLUDE | `16d3b78427600157704ec3a21be313374aafa7f6aba7d67777b5eb688bcdeb5a` |
| `docs/modernization/02_FUNCTIONAL_MAP.md` | ?? | DOCUMENTATION | AUDIT (P4) | RC_INCLUDE | `d5201ee83679159d494aaa6f17f91b607e16e2e1c7af1121f421e53bc97a87e0` |
| `docs/modernization/03_CURRENT_DATA_MODEL.md` | ?? | DOCUMENTATION | AUDIT (P4) | RC_INCLUDE | `b159420e7718d2538bce2a5b5c3e3947c1eca34119d563400e2b1acad85d5a37` |
| `docs/modernization/04_SECURITY_AUDIT.md` | ?? | DOCUMENTATION | AUDIT (P4) | RC_INCLUDE | `a13ee068e60332d192849304e93fc7cc606b73396a7d5b5cea08a81179483030` |
| `docs/modernization/05_TECHNICAL_DEBT.md` | ?? | DOCUMENTATION | AUDIT (P4) | RC_INCLUDE | `00bae0bac572edb6ca045ccad042ff0ce5a4a8ff0e121482009f118ee2d1b5e4` |
| `docs/modernization/06_TECHNOLOGY_COMPARISON.md` | ?? | DOCUMENTATION | AUDIT (P4) | RC_INCLUDE | `7011aa4add68cc9eba37ce32df7fdc266bab3c4a61a8e8ba095e4885c5754a0c` |
| `docs/modernization/07_ASYNC_ANALYSIS.md` | ?? | DOCUMENTATION | AUDIT (P4) | RC_INCLUDE | `593fb32078f33fad3cc0cadd371e4f90b8771f4953163f297a1a8cc261b78365` |
| `docs/modernization/08_TARGET_ARCHITECTURE.md` | ?? | DOCUMENTATION | AUDIT (P4) | RC_INCLUDE | `0b6b1144bdd91878356500a73ffdbfed2a0431d7d311cb0fb633b88b87e9fe0e` |
| `docs/modernization/09_MIGRATION_PLAN.md` | ?? | DOCUMENTATION | AUDIT (P4) | RC_INCLUDE | `0fa960991d94b2850a1ab8dcd86101aa8f0713b4dd27af177792b99c4b486c8b` |
| `docs/modernization/10_DATABASE_MIGRATION.md` | ?? | DOCUMENTATION | AUDIT (P4) | RC_INCLUDE | `551b05ca7ab6e440fd54c0b755e330b3253795038a5dff1a49725a81de7b5d42` |
| `docs/modernization/11_API_CONTRACT.md` | ?? | DOCUMENTATION | AUDIT (P4) | RC_INCLUDE | `861a6001ed3018697e66b9cb1f96fcfabe3f60fcf89d8c07b96dafc99e0b3c54` |
| `docs/modernization/12_TEST_STRATEGY.md` | ?? | DOCUMENTATION | AUDIT (P4) | RC_INCLUDE | `6291f29c0cf7aac29558c4d1a15efde7d8c336c8634195113045dc938040434e` |
| `docs/modernization/13_DEPLOYMENT_STRATEGY.md` | ?? | DOCUMENTATION | AUDIT (P4) | RC_INCLUDE | `865fdc4896b6dedf0dc2a725f1cc92149ba1ac047a6d434e021e825367c26f33` |
| `docs/modernization/14_RISK_REGISTER.md` | ?? | DOCUMENTATION | AUDIT (P4) | RC_INCLUDE | `67db9db9166973d6d6e3f5f7d5dffc2084072a80ec7e77f8c7c8defa8f6fc50c` |
| `docs/modernization/15_ROLLBACK_PLAN.md` | ?? | DOCUMENTATION | AUDIT (P4) | RC_INCLUDE | `118a92a99210d7fa786ef5c00d5747cccea123de14ee6f322128c32e1fcb6962` |
| `docs/modernization/16_FUTURE_GROWTH_STRATEGY.md` | ?? | DOCUMENTATION | AUDIT (P4) | RC_INCLUDE | `42109cddb1f0a642b06dd924c8027e1d18350781c1dfe539a9c0ca705d3c08b6` |
| `docs/modernization/17_FUNCTIONAL_MIGRATION_MATRIX.md` | ?? | DOCUMENTATION | AUDIT (P4) | RC_INCLUDE | `0ce462195e8ef1891760a46697af1d0f64b2a7a92336a8bb773a2116fd68e15d` |
| `docs/modernization/phase-1/01_GIT_BASELINE.md` | ?? | DOCUMENTATION | phase-1 | RC_INCLUDE | `ae04a5a83fdf42e28eda21b9f1e98076d6a318ba7a605f19e1563fee2b396c04` |
| `docs/modernization/phase-1/02_POSTGRESQL_SOURCE_OF_TRUTH.md` | ?? | DOCUMENTATION | phase-1 | RC_INCLUDE | `182ed7e187d57181dadaa369655229dfa2018c6cad87b418dd77fd6efd47fc07` |
| `docs/modernization/phase-1/03_DEPENDENCY_RECONCILIATION.md` | ?? | DOCUMENTATION | phase-1 | RC_INCLUDE | `2ab0ff4c238a4164263252e0c429bf4801ed7620ebc30c0901068b2d5351076a` |
| `docs/modernization/phase-1/04_MIGRATION_STATE.md` | ?? | DOCUMENTATION | phase-1 | RC_INCLUDE | `1637bdb8f66897ce1eaa6d87ec629a54a1ea242831430f9ce4ebadf601aa24fc` |
| `docs/modernization/phase-1/05_REPRODUCIBLE_ENVIRONMENT.md` | ?? | DOCUMENTATION | phase-1 | RC_INCLUDE | `ad7cc1ef854116c2302a994858631b5ef4e3cbe24217c4f5283d0e480a130b0f` |
| `docs/modernization/phase-1/06_PHASE_1_RISK_AND_BLOCKERS.md` | ?? | DOCUMENTATION | phase-1 | RC_INCLUDE | `0368553d4f12709168222d9a473756e8d8209732ba8ba36e03aa366aca6c9ddd` |
| `docs/modernization/phase-1/07_PHASE_2_HANDOFF.md` | ?? | DOCUMENTATION | phase-1 | RC_INCLUDE | `ea8c384413f85dbb5b2058366d11d3065c45771a9e77f8aef7afad2057606068` |
| `docs/modernization/phase-10/00_PRE_CHANGE_BASELINE.md` | ?? | DOCUMENTATION | phase-10 | RC_INCLUDE | `a9560a3e60689a180556e42e173b9cd5c5f1118f5fdd0bdcd7e0a57be6a2a79f` |
| `docs/modernization/phase-10/01_AUTH_API_CONTRACT.md` | ?? | DOCUMENTATION | phase-10 | RC_INCLUDE | `46f60f5418aa2207491c9811cf029156ec96d40e7409a18352254c5765d89586` |
| `docs/modernization/phase-10/02_LEGACY_AUTH_PARITY.md` | ?? | DOCUMENTATION | phase-10 | RC_INCLUDE | `d8d568884b872311de5c646f45630ab2a0e3a0319d4bda80758ed0ce7e1ef52f` |
| `docs/modernization/phase-10/03_REACT_AUTH_ARCHITECTURE.md` | ?? | DOCUMENTATION | phase-10 | RC_INCLUDE | `c629dc9891aa4f62b84561d370e4f3cdcdd55a7833b8134ccdb70340bf54f262` |
| `docs/modernization/phase-10/04_SAFE_RETURN_PATH_POLICY.md` | ?? | DOCUMENTATION | phase-10 | RC_INCLUDE | `fef8d56c388dc8acd74e78a051d13c1110498306c5df5d252617d7ad72282839` |
| `docs/modernization/phase-10/05_LOGIN_RATE_LIMIT_UX.md` | ?? | DOCUMENTATION | phase-10 | RC_INCLUDE | `3ab9c8ae48329a61b941c6bce8bca2a6c015a32f10d86044c99003fc3556a1a2` |
| `docs/modernization/phase-10/06_SESSION_CACHE_ISOLATION.md` | ?? | DOCUMENTATION | phase-10 | RC_INCLUDE | `1c35c91fb1194aad8aa25901aaae72624b761597911fc544de04ddc8b4284fd9` |
| `docs/modernization/phase-10/07_AUTH_AUDIT_VALIDATION.md` | ?? | DOCUMENTATION | phase-10 | RC_INCLUDE | `59d944bd8e502f86391244b66d63f8b7249be71327e4830c6f10724012afddd3` |
| `docs/modernization/phase-10/08_AUTH_SECURITY_REVIEW.md` | ?? | DOCUMENTATION | phase-10 | RC_INCLUDE | `57992d1a11128842fc4c558b06d054618fb77aa9254bb0cf121d482e1d3cf166` |
| `docs/modernization/phase-10/09_FRONTEND_TEST_RESULTS.md` | ?? | DOCUMENTATION | phase-10 | RC_INCLUDE | `e32cb91e38a8042acdb4f3eb10bfb001ba22b0516bdc831388821fdc1903b7ce` |
| `docs/modernization/phase-10/10_BACKEND_REGRESSION_RESULTS.md` | ?? | DOCUMENTATION | phase-10 | RC_INCLUDE | `34f54e7565f377581cd3f3d987c2b20445568b7949947471cc40a17142416898` |
| `docs/modernization/phase-10/11_STRANGLER_STATUS.md` | ?? | DOCUMENTATION | phase-10 | RC_INCLUDE | `7b0fbc46980d5525ea81ba1ec81a9cc2114fb03f1fc4e27e23b134e3d681c799` |
| `docs/modernization/phase-10/12_NEXT_PHASE_DECISION.md` | ?? | DOCUMENTATION | phase-10 | RC_INCLUDE | `575d5761586457713079cfa64e2a2b63cc6d9250b0615bd7af806c7a75926131` |
| `docs/modernization/phase-10/13_CHECKPOINT_MANIFEST.md` | ?? | DOCUMENTATION | phase-10 | RC_INCLUDE | `8253416a327f1997798acf06c733fcb90aca4e9f2448c3b85b84cf3345797c02` |
| `docs/modernization/phase-11/00_PRE_CHANGE_BASELINE.md` | ?? | DOCUMENTATION | phase-11 | RC_INCLUDE | `33263f0a6d1149e9b2657d01c9b2c45d57a96e66227822f05526a1324add23b5` |
| `docs/modernization/phase-11/00B_RESUMED_BASELINE_AFTER_11A.md` | ?? | DOCUMENTATION | phase-11 | RC_INCLUDE | `a64734f00c11f4ba805ec46dc2b0fd2698c99e9382c580d71943e7193f83c9d9` |
| `docs/modernization/phase-11/01_PRODUCTION_ENVIRONMENT_CONTRACT.md` | ?? | DOCUMENTATION | phase-11 | RC_INCLUDE | `dea316d6b4f9213a1f46069d7bd8658394b133ffc0db48372b8f643019667fb1` |
| `docs/modernization/phase-11/02_STATIC_ASSET_DEPLOYMENT.md` | ?? | DOCUMENTATION | phase-11 | RC_INCLUDE | `49e9bd1f7d45cf4cef693c089db988f8891533dc64a5e5cc4526a7e096936a3b` |
| `docs/modernization/phase-11/03_PRIVATE_BACKEND_NETWORK_CONTRACT.md` | ?? | DOCUMENTATION | phase-11 | RC_INCLUDE | `1af80463d72bb5f9c2ab52c6e8ef856f9dbb9facf6f89c4716df6d38ba8fdda2` |
| `docs/modernization/phase-11/04_TLS_DOMAIN_RUNBOOK.md` | ?? | DOCUMENTATION | phase-11 | RC_INCLUDE | `d5f6317f865e20b5c2164744df42b2d0998e9104e24d292b3bd13e3f91ac7028` |
| `docs/modernization/phase-11/05_HSTS_DECISION.md` | ?? | DOCUMENTATION | phase-11 | RC_INCLUDE | `138fb7bebed3cc3cc0ae59b571c5399e444feb22e369b5a7b6899189a84c495e` |
| `docs/modernization/phase-11/06_AUDIT_RETENTION_DECISION.md` | ?? | DOCUMENTATION | phase-11 | RC_INCLUDE | `a09b28aadcc9d87c1bac5da80e34c0b329a02d03f139a93e316883ebdf1e9864` |
| `docs/modernization/phase-11/07_CAPTURE_REQUEST_SIZE_POLICY.md` | ?? | DOCUMENTATION | phase-11 | RC_INCLUDE | `95fa89863f9898c32497d81b0cc9957dba6c1a508ad41433986bbacfbcb48f03` |
| `docs/modernization/phase-11/08_SECRET_ROTATION_CHECKLIST.md` | ?? | DOCUMENTATION | phase-11 | RC_INCLUDE | `3443047effe365532a9ee4ad3c29b89665085ba6e9263e42164cfb86cdae19c8` |
| `docs/modernization/phase-11/09_GIT_HISTORY_PRECHECK.md` | ?? | DOCUMENTATION | phase-11 | RC_INCLUDE | `4a1e7b4f32ce40f02921d2a3e467fb20564d2ebc0d51a4863e2e941a5847befd` |
| `docs/modernization/phase-11/10_SQLITE_LEGACY_DISPOSITION.md` | ?? | DOCUMENTATION | phase-11 | RC_INCLUDE | `0dc7e3b3eb3f446a64eeca6cdf58878f2d27a884048d27ae5ecf48f2bfbf931a` |
| `docs/modernization/phase-11/11_PRODUCTION_LOGGING_POLICY.md` | ?? | DOCUMENTATION | phase-11 | RC_INCLUDE | `56cbdbe7671a7fd1929d8b0c0525b4ec147b4a5dc2a980165e4a6947797c0887` |
| `docs/modernization/phase-11/12_POSTGRESQL_BACKUP_RESTORE_RUNBOOK.md` | ?? | DOCUMENTATION | phase-11 | RC_INCLUDE | `8492f070c07b0f03142262e135dc45fd94f37d57d4e6eb2e678e6bf29abe0dbb` |
| `docs/modernization/phase-11/13_PRODUCTION_CUTOVER_RUNBOOK.md` | ?? | DOCUMENTATION | phase-11 | RC_INCLUDE | `7423bdfdbe902138b0118e02cf89542743a6f903897a0ed358ba24ec2bd5f9e2` |
| `docs/modernization/phase-11/14_PRODUCTION_ROLLBACK_RUNBOOK.md` | ?? | DOCUMENTATION | phase-11 | RC_INCLUDE | `7d2846c4a38b5413fc2f75ac7ae0f164e61060bd9b9917aa2d97497ebea055cc` |
| `docs/modernization/phase-11/15_MANUAL_PRODUCTION_CHECKLIST.md` | ?? | DOCUMENTATION | phase-11 | RC_INCLUDE | `6e2750df87c0318eb9a45f6fc4b422ea46e06759a4ca94d48dd1dd4c9ca1ca05` |
| `docs/modernization/phase-11/16_PRODUCTION_READINESS_MATRIX.md` | ?? | DOCUMENTATION | phase-11 | RC_INCLUDE | `0b7f9b14fa699c7cbd69f83ceb5ceb1ccadf5b5e2f6108ada008f473b5b9950e` |
| `docs/modernization/phase-11/17_CHECKPOINT_MANIFEST.md` | ?? | DOCUMENTATION | phase-11 | RC_INCLUDE | `bc31fa94bc2eb0567e64e13c5ac1ba04caf141cb0d26e19266bcaffcd62e84e7` |
| `docs/modernization/phase-11a/00_FAILURE_BASELINE.md` | ?? | DOCUMENTATION | phase-11a | RC_INCLUDE | `77d4854dde33be7df10f85bfe6efa8a46a1057fed107f5c256fcbd0c392ab11e` |
| `docs/modernization/phase-11a/01_RATE_LIMIT_SEMANTICS.md` | ?? | DOCUMENTATION | phase-11a | RC_INCLUDE | `8994fe7ca3f595d6616cefe292f3854318f5c1692e32dffca6ec635b941a7065` |
| `docs/modernization/phase-11a/02_ROOT_CAUSE.md` | ?? | DOCUMENTATION | phase-11a | RC_INCLUDE | `7cd86a23b6a26e95dbac64f0948d3159d118508f120fb9c3a983bd1e11e32e55` |
| `docs/modernization/phase-11a/03_FIX_DECISION.md` | ?? | DOCUMENTATION | phase-11a | RC_INCLUDE | `57a85ed0b33528c587e407f4303fd9873e45eb1a53f6b6199cc88c5c963c2736` |
| `docs/modernization/phase-11a/04_DETERMINISTIC_CLOCK_TESTS.md` | ?? | DOCUMENTATION | phase-11a | RC_INCLUDE | `48b18c0c50ac7767d0eb53fc7b00abc7b0cc030d306c8620543688e004ae344e` |
| `docs/modernization/phase-11a/05_RATE_LIMIT_REGRESSION_RESULTS.md` | ?? | DOCUMENTATION | phase-11a | RC_INCLUDE | `bdd35afd3eae38fe5a7989676ae3e6ff786b1201c4971efbccf34b562721de0b` |
| `docs/modernization/phase-11a/06_PHASE11_RESUME_HANDOFF.md` | ?? | DOCUMENTATION | phase-11a | RC_INCLUDE | `8359d8d4a3e6db09dcd4d10c125748ddcd424d747a9c1f3270dcad5a2b459cc4` |
| `docs/modernization/phase-11a/07_CHECKPOINT_MANIFEST.md` | ?? | DOCUMENTATION | phase-11a | RC_INCLUDE | `328614333eaa938432e0e8ff6bfce07c3769e3c16fd4a99636b5b8325d4c635a` |
| `docs/modernization/phase-12/00_PRE_ACTION_BASELINE.md` | ?? | DOCUMENTATION | P12: documento de esta ejecución | RC_INCLUDE | — |
| `docs/modernization/phase-12/01_RELEASE_CANDIDATE_FILE_MANIFEST.md` | ?? | DOCUMENTATION | P12: documento de esta ejecución | RC_INCLUDE | — |
| `docs/modernization/phase-12/02_RELEASE_COMMIT_PLAN.md` | ?? | DOCUMENTATION | P12: documento de esta ejecución | RC_INCLUDE | — |
| `docs/modernization/phase-12/03_RELEASE_ARTIFACT_MANIFEST.md` | ?? | DOCUMENTATION | P12: documento de esta ejecución | RC_INCLUDE | — |
| `docs/modernization/phase-12/04_OWNER_RC_DECISIONS.md` | ?? | DOCUMENTATION | P12A: decisiones explícitas del propietario | RC_INCLUDE | — |
| `docs/modernization/phase-1b/01_DATA_RECONCILIATION.md` | ?? | DOCUMENTATION | phase-1b | RC_INCLUDE | `2b4035e4eeaf3a619055d780ccffa7017b4463132078c9160e6c31dc0d28a10a` |
| `docs/modernization/phase-1b/02_MIGRATION_RECONCILIATION.md` | ?? | DOCUMENTATION | phase-1b | RC_INCLUDE | `85ba1e8c0c415eaab4ab91f89822bf0c92ec5a073f8cc2f8a2789cb1e3837334` |
| `docs/modernization/phase-1b/03_SECRET_ROTATION_PLAN.md` | ?? | DOCUMENTATION | phase-1b | RC_INCLUDE | `655774e9082ed330725371a4a3570d2e25b5eb3526f5604c0432ef4faaa64358` |
| `docs/modernization/phase-1b/04_BACKUP_AND_RESTORE_VALIDATION.md` | ?? | DOCUMENTATION | phase-1b | RC_INCLUDE | `ecea08b751b9c744ecb5d49a415d7cd33f328004f288ebb6717d8785c5bd9824` |
| `docs/modernization/phase-1b/05_LEGACY_RUNTIME.md` | ?? | DOCUMENTATION | phase-1b | RC_INCLUDE | `581803f86aa6b42050687257d41522b9a531f28d613b2ed1c9be06fc68bf3591` |
| `docs/modernization/phase-1b/06_BASELINE_VALIDATION.md` | ?? | DOCUMENTATION | phase-1b | RC_INCLUDE | `58451abe3a050e15e02b376b8d491571f8af3248dcd659df31197951eef63c5b` |
| `docs/modernization/phase-1b/07_PHASE_2_READINESS.md` | ?? | DOCUMENTATION | phase-1b | RC_INCLUDE | `2bdada56a84513c579db146471164aa7643f2475c70e9e3138f6137fba2f8d0c` |
| `docs/modernization/phase-1c/01_LEGACY_DELTA_FREEZE.md` | ?? | DOCUMENTATION | phase-1c | RC_INCLUDE | `810e54d3a8ee229b5f44c1f2af8328c273b03e3c63f15759a0f5215fea6a347b` |
| `docs/modernization/phase-1c/02_MIGRATION_FORWARD_REPRODUCIBILITY.md` | ?? | DOCUMENTATION | phase-1c | RC_INCLUDE | `0490b2a007b38ead25dda49c2315f3def43ef6f00bd673e34b1a869c00d093df` |
| `docs/modernization/phase-1c/03_SCHEMA_EQUIVALENCE.md` | ?? | DOCUMENTATION | phase-1c | RC_INCLUDE | `633339de9d1e8af81f54fc47b9c51e580cf4c2b9515145c1d98972956dc7d733` |
| `docs/modernization/phase-1c/04_UNTRACKED_MIGRATION_CLASSIFICATION.md` | ?? | DOCUMENTATION | phase-1c | RC_INCLUDE | `4f4227ffb9d871e03949ee01e8e77d7aa494947d3a488c7d7455bef1d09997f0` |
| `docs/modernization/phase-1c/05_SECRET_REMEDIATION.md` | ?? | DOCUMENTATION | phase-1c | RC_INCLUDE | `b07515253116bfe94bd4792a99527bea4d54017b6fd86e2ba5f8c10d047001e5` |
| `docs/modernization/phase-1c/06_POSTGRESQL_TEST_DATABASE_STRATEGY.md` | ?? | DOCUMENTATION | phase-1c | RC_INCLUDE | `bc83ff39ce4a0a7ff63f92622f7a519ef911441ff159f30c8a734ec8d8e0a2e5` |
| `docs/modernization/phase-1c/07_PHASE_2_FINAL_READINESS.md` | ?? | DOCUMENTATION | phase-1c | RC_INCLUDE | `6a968a538b3c164e8b64b51af45c66dc322e293c737aa6239601ce527044e424` |
| `docs/modernization/phase-2/01_TEST_INFRASTRUCTURE.md` | ?? | DOCUMENTATION | phase-2 | RC_INCLUDE | `1c855595cd5190539e0ee5b3ef3a7af76917a56ad4945b7708a324782cdc5d58` |
| `docs/modernization/phase-2/02_CHARACTERIZATION_RESULTS.md` | ?? | DOCUMENTATION | phase-2 | RC_INCLUDE | `2cbf057e864c8f96e592c9b52579c682ec5cb06145c93855460e766d480cc542` |
| `docs/modernization/phase-2/03_AUTH_CHARACTERIZATION.md` | ?? | DOCUMENTATION | phase-2 | RC_INCLUDE | `6082ed1da2ccac5e9e1d70ea7cae691439305ee86b3d2d4142b2d22c8bb15286` |
| `docs/modernization/phase-2/04_COMPANY_CHARACTERIZATION.md` | ?? | DOCUMENTATION | phase-2 | RC_INCLUDE | `c24458770d5746dea01b57d4421302930626b2b9db710ef3b9decfdd6eef772e` |
| `docs/modernization/phase-2/05_PATIENT_CHARACTERIZATION.md` | ?? | DOCUMENTATION | phase-2 | RC_INCLUDE | `73e7014370e769ec6673c3e24c7107809b41d812bcdfcac7336cdb5d4081456d` |
| `docs/modernization/phase-2/06_EXAM_CHARACTERIZATION.md` | ?? | DOCUMENTATION | phase-2 | RC_INCLUDE | `2946c58e50b5b121e049e1cbc236f749a13f698ff59b13be0a60d2b434aabf4e` |
| `docs/modernization/phase-2/07_CAPTURE_CHARACTERIZATION.md` | ?? | DOCUMENTATION | phase-2 | RC_INCLUDE | `916b62c259a49005d71a9d9e61fd698772cf37c821e28c23cb11ef2319e4a36f` |
| `docs/modernization/phase-2/08_PDF_CHARACTERIZATION.md` | ?? | DOCUMENTATION | phase-2 | RC_INCLUDE | `a047eb58d635b1fd63b36303363d47670ad4e8c1fde14004fc0d39a46b939756` |
| `docs/modernization/phase-2/09_WEBSOCKET_CHARACTERIZATION.md` | ?? | DOCUMENTATION | phase-2 | RC_INCLUDE | `31c5f72509a320862d55e73b948ee755901281a6cd2b846e9a571f674d393e07` |
| `docs/modernization/phase-2/10_SECURITY_BASELINE.md` | ?? | DOCUMENTATION | phase-2 | RC_INCLUDE | `f82ef0b78446dd1639e4596a2143d45b92b9c3a7f0b085e1e483e89820f0c10b` |
| `docs/modernization/phase-2/11_COVERAGE_REPORT.md` | ?? | DOCUMENTATION | phase-2 | RC_INCLUDE | `5fec2467db3a84852bc61b92e8bc68a234c9996b835cb76504760b5365cd5d8c` |
| `docs/modernization/phase-2/12_PHASE_3_READINESS.md` | ?? | DOCUMENTATION | phase-2 | RC_INCLUDE | `456fefef02a17ce85c0b3b2c32e737485ac8c40e719aadbf101ff2e5c202203f` |
| `docs/modernization/phase-2/MIGRATION_FILES_TO_VERSION.md` | ?? | DOCUMENTATION | phase-2 | RC_INCLUDE | `450d0c15662f8bf9ed4d2129080fdd72d90fd647cb1a27d45e3e98505606140d` |
| `docs/modernization/phase-2/SECURITY_ACCESS_MATRIX.md` | ?? | DOCUMENTATION | phase-2 | RC_INCLUDE | `6bd533ca5f0203938d5f0d6cd4b201893457474226cb5937951e82b21f9c15bb` |
| `docs/modernization/phase-3a/00_PRE_CHANGE_BASELINE.md` | ?? | DOCUMENTATION | phase-3a | RC_INCLUDE | `473daa2eb0578c5b211e5f46a2c65f7821c4a91d490f095287de337cd9727169` |
| `docs/modernization/phase-3a/01_AUTHORIZATION_MODEL.md` | ?? | DOCUMENTATION | phase-3a | RC_INCLUDE | `2f7b9cc1d5b4bac8812a3e4279cb062095286afdc8967f1c2634d9577a2d2f88` |
| `docs/modernization/phase-3a/02_COMPANY_SECURITY.md` | ?? | DOCUMENTATION | phase-3a | RC_INCLUDE | `93f8b45fed8652bde2a517b8415484c1d5134838190afd869861194fef82cb8e` |
| `docs/modernization/phase-3a/03_USER_SECURITY.md` | ?? | DOCUMENTATION | phase-3a | RC_INCLUDE | `4a0228d58bfbd8540951bb15a3f5e8ecf3d73aa60dba31574b8091807cf930a7` |
| `docs/modernization/phase-3a/04_PASSWORD_SECURITY.md` | ?? | DOCUMENTATION | phase-3a | RC_INCLUDE | `b9eb5f3a67d27ed7fb9133533df0f4265df38c9cf3a0cc62f9a380a6562a30bb` |
| `docs/modernization/phase-3a/05_SECURITY_TEST_TRANSITIONS.md` | ?? | DOCUMENTATION | phase-3a | RC_INCLUDE | `1457541a6d186e279d25100d7888987a344cb2e33734f7fb5c48dde4affc4698` |
| `docs/modernization/phase-3a/06_REGRESSION_RESULTS.md` | ?? | DOCUMENTATION | phase-3a | RC_INCLUDE | `9fb0a7fd190a9bed8c8652f7764360221e1e40bae49e4348f6414130c4c3753c` |
| `docs/modernization/phase-3a/07_PHASE_3B_HANDOFF.md` | ?? | DOCUMENTATION | phase-3a | RC_INCLUDE | `b330bdf49d6800131d768a6bbbb0b2d28e3e1206c61aeaeac2776b560b851042` |
| `docs/modernization/phase-3b/00_PRE_CHANGE_BASELINE.md` | ?? | DOCUMENTATION | phase-3b | RC_INCLUDE | `af66096e49f992689dda7ce7418f192e9fcf41f33a23ce1ae7ab82a3c922ee06` |
| `docs/modernization/phase-3b/01_RESOURCE_OWNERSHIP_MODEL.md` | ?? | DOCUMENTATION | phase-3b | RC_INCLUDE | `179243ee120784bd8ed81797beb39e7863fbb54bb27058e12d5e303150bd77a5` |
| `docs/modernization/phase-3b/02_PATIENT_SECURITY.md` | ?? | DOCUMENTATION | phase-3b | RC_INCLUDE | `2c5926c0ca5a1199859751bd43d2a5f35a1b253bc9855644957be5c26f59f440` |
| `docs/modernization/phase-3b/03_EXAM_SECURITY.md` | ?? | DOCUMENTATION | phase-3b | RC_INCLUDE | `56f52542373a4a72e6757e3671c442cbac1efe75e5b99ffb2354f04c44ec034e` |
| `docs/modernization/phase-3b/04_SAMPLE_SECURITY.md` | ?? | DOCUMENTATION | phase-3b | RC_INCLUDE | `32dd9e84e75640ce6a5b28b9355a38f46de3461d2b74a09c5a20790246d0503a` |
| `docs/modernization/phase-3b/05_CAPTURE_SECURITY.md` | ?? | DOCUMENTATION | phase-3b | RC_INCLUDE | `e24877b315c7fdb06076ada99f72bf40b429eebb209b53d12936f7d90ea0b761` |
| `docs/modernization/phase-3b/06_PDF_SECURITY.md` | ?? | DOCUMENTATION | phase-3b | RC_INCLUDE | `e3a9a54df58716f24a9e61fba1be36f16b53412a07ed1ae9e778c4d7f19a3a7f` |
| `docs/modernization/phase-3b/07_SECURITY_TEST_TRANSITIONS.md` | ?? | DOCUMENTATION | phase-3b | RC_INCLUDE | `11d782df04a7e68ff11ce671df4604edaf3765cf29d5042be7433acd9b07d1c1` |
| `docs/modernization/phase-3b/08_SECURITY_ACCESS_MATRIX.md` | ?? | DOCUMENTATION | phase-3b | RC_INCLUDE | `536172cb5e3f9ab402ab042a088ceff519cd57f65b45aa92adaba7fa8d915601` |
| `docs/modernization/phase-3b/09_REGRESSION_RESULTS.md` | ?? | DOCUMENTATION | phase-3b | RC_INCLUDE | `ddbf52f514c225a16424b3d7e1b81ccda797d07a587519082c2eb0301e1aa583` |
| `docs/modernization/phase-3b/10_PHASE_3C_HANDOFF.md` | ?? | DOCUMENTATION | phase-3b | RC_INCLUDE | `4ab576037743ed8bbc764badf0fb2a80404fc70e9e445534a235f4527455c25f` |
| `docs/modernization/phase-3c/00_PRE_CHANGE_BASELINE.md` | ?? | DOCUMENTATION | phase-3c | RC_INCLUDE | `0f41e4bdeba7db705ca22545c6f5926757dd07e7d4aeb6fa7416fc645a5a88da` |
| `docs/modernization/phase-3c/01_CSRF_SURFACE.md` | ?? | DOCUMENTATION | phase-3c | RC_INCLUDE | `66eaf40c99efcb7d1c801beffc1abd8308313b8f0dc0630ef71a8887ea7cedec` |
| `docs/modernization/phase-3c/02_WEBSOCKET_SECURITY_MODEL.md` | ?? | DOCUMENTATION | phase-3c | RC_INCLUDE | `d36d47c1063df0fa9084be73d89a957e27840d6f022727e976e1b5e2fdfaa905` |
| `docs/modernization/phase-3c/03_CLINICAL_MEDIA_SECURITY.md` | ?? | DOCUMENTATION | phase-3c | RC_INCLUDE | `c868535b9b8b9e5ad836dc663364ab904676e863a559bc4c03e8c14bdef1beb6` |
| `docs/modernization/phase-3c/04_GLOBAL_LISTS_AND_ROUTES.md` | ?? | DOCUMENTATION | phase-3c | RC_INCLUDE | `a6f666637dd34272eac2c162ac5cac69ba8432e7cc08520aa7e097c6314fcd22` |
| `docs/modernization/phase-3c/05_SECURITY_TEST_TRANSITIONS.md` | ?? | DOCUMENTATION | phase-3c | RC_INCLUDE | `5bd69b331396d20a9f85563d76e96943ec0f0399f75d58ec69517bc3806957f8` |
| `docs/modernization/phase-3c/06_SECURITY_ACCESS_MATRIX.md` | ?? | DOCUMENTATION | phase-3c | RC_INCLUDE | `04c721b6789b15f1c6818372a34aac8d684da761efc305adbce318e116f8924e` |
| `docs/modernization/phase-3c/07_REGRESSION_RESULTS.md` | ?? | DOCUMENTATION | phase-3c | RC_INCLUDE | `9e61274fc45e724531807990da2140f55f94a98d2b189d13a17020064c6eb330` |
| `docs/modernization/phase-3c/08_NEXT_PHASE_HANDOFF.md` | ?? | DOCUMENTATION | phase-3c | RC_INCLUDE | `0425e53ba8cd57e677b7bc71a1d4495d8e59c17c5b0e19aaa147de677e577f88` |
| `docs/modernization/phase-3d/00_PRE_CHANGE_BASELINE.md` | ?? | DOCUMENTATION | phase-3d | RC_INCLUDE | `0d96a45ced4b67e9f50780c8e1a70d9e69c8986c648091c1075998e3e11d3ec6` |
| `docs/modernization/phase-3d/01_SETTINGS_SECURITY_MODEL.md` | ?? | DOCUMENTATION | phase-3d | RC_INCLUDE | `e6c621978d9b0c8f85679c37445fdcd563324a1be6926b9fdd60b749581df3c3` |
| `docs/modernization/phase-3d/02_CSP_READINESS.md` | ?? | DOCUMENTATION | phase-3d | RC_INCLUDE | `336345f0a3c6279b70bd5e30fdeee5b3d3ed4943f9edfb95fa5f892533faa41c` |
| `docs/modernization/phase-3d/03_DJANGO_DEPLOY_CHECK.md` | ?? | DOCUMENTATION | phase-3d | RC_INCLUDE | `5a94f9027228f5e1049af75dcc6139f1962d90a77f7d48348138d89809bd0fe7` |
| `docs/modernization/phase-3d/04_SESSION_SECURITY.md` | ?? | DOCUMENTATION | phase-3d | RC_INCLUDE | `5b845e09eb16826c66c43b363b0d29847f9560488430321aa4fa5887b4c1f209` |
| `docs/modernization/phase-3d/05_DEPENDENCY_SECURITY_AUDIT.md` | ?? | DOCUMENTATION | phase-3d | RC_INCLUDE | `c431f97c8aa0e9a349d2b5cd3e37408db649704c7ae3fe01d9e2006e0d51f4bf` |
| `docs/modernization/phase-3d/06_GIT_SECRET_HISTORY_PLAN.md` | ?? | DOCUMENTATION | phase-3d | RC_INCLUDE | `99259d3d82250c498dc4354864f6b1a7adda7a6275a3494c7e93b18a48f66c21` |
| `docs/modernization/phase-3d/07_RATE_LIMITING_PLAN.md` | ?? | DOCUMENTATION | phase-3d | RC_INCLUDE | `375d7ed2f0e960566280579024df052fe5672c020fa15b1d7014e7690b36ebbf` |
| `docs/modernization/phase-3d/08_AUDIT_TRAIL_PLAN.md` | ?? | DOCUMENTATION | phase-3d | RC_INCLUDE | `bfc1670fb7aeee23c41793cf9b5c01c066aa1e7677fa574cfd56853822bee5e2` |
| `docs/modernization/phase-3d/09_PRODUCTION_SECURITY_CONFIGURATION.md` | ?? | DOCUMENTATION | phase-3d | RC_INCLUDE | `adb90b92f6a2b4df41347dc2478b7b2face13721b46b9a854a351579cbf40f2b` |
| `docs/modernization/phase-3d/10_SECURITY_GATE_RESULTS.md` | ?? | DOCUMENTATION | phase-3d | RC_INCLUDE | `e2f046afd490c6fd0cb6f992d989026e221e0c7d12869e29f8e0afa91f8cb212` |
| `docs/modernization/phase-3d/11_PHASE_4_HANDOFF.md` | ?? | DOCUMENTATION | phase-3d | RC_INCLUDE | `33db96ed5ded07737927db64bb1eeaf8c9485f626ea8a4624bebbc65b23ca185` |
| `docs/modernization/phase-4/00_PRE_CHANGE_BASELINE.md` | ?? | DOCUMENTATION | phase-4 | RC_INCLUDE | `5199329b4d0aa2bf9854a9a7fe5f32da770fffb9282b5afb831c3e6a170af1b5` |
| `docs/modernization/phase-4/01_REPOSITORY_CHANGE_PROVENANCE.md` | ?? | DOCUMENTATION | phase-4 | RC_INCLUDE | `d6fb8a6571d90285e1cbc4e13cc71c22a563ff0639dac89a1a96de49e227659c` |
| `docs/modernization/phase-4/02_PROTECTED_MIGRATION_VERSIONING.md` | ?? | DOCUMENTATION | phase-4 | RC_INCLUDE | `c374f9cb0f2a509aaf47dc658d6496a6577841391ac659ae597d56b743d9bb03` |
| `docs/modernization/phase-4/03_DEPENDENCY_INVENTORY.md` | ?? | DOCUMENTATION | phase-4 | RC_INCLUDE | `ad80203b4d671e8f7a9f3c50d8a4d43f083f965ccf6b60a2546e29786e733c70` |
| `docs/modernization/phase-4/04_CELERY_FINAL_AUDIT.md` | ?? | DOCUMENTATION | phase-4 | RC_INCLUDE | `addc80c2417622afaeef63c4f95c25b9ace02a0ed421ae8257bfcb46cd6a2473` |
| `docs/modernization/phase-4/05_DEPENDENCY_SECURITY_DELTA.md` | ?? | DOCUMENTATION | phase-4 | RC_INCLUDE | `b6668b18b35963d8b456e9d8951a735f30ef2e27b141c60277f6a82b7006371a` |
| `docs/modernization/phase-4/06_SETTINGS_CONSOLIDATION.md` | ?? | DOCUMENTATION | phase-4 | RC_INCLUDE | `4fa8bce21287e6ecc5533b2193d7e16e22f8c05532cfe7fa8d9b44c1b82d8fa3` |
| `docs/modernization/phase-4/07_CHECKPOINT_MANIFEST.md` | ?? | DOCUMENTATION | phase-4 | RC_INCLUDE | `2cebd2057ae23318293f88bd7a6f9eb763b02e83f53f6bc0177b355d936715d5` |
| `docs/modernization/phase-4/08_REPRODUCIBLE_PHASE4_BASELINE.md` | ?? | DOCUMENTATION | phase-4 | RC_INCLUDE | `db6c21405b78593917c6b9a380b77b9799d77c34873980ce77c42b27d21503d3` |
| `docs/modernization/phase-4/09_PHASE_5_READINESS.md` | ?? | DOCUMENTATION | phase-4 | RC_INCLUDE | `988cc6df1a5177a45262aae977723e9d40f80e2c9267971a1502b24ce0706997` |
| `docs/modernization/phase-5/00_PRE_UPGRADE_BASELINE.md` | ?? | DOCUMENTATION | phase-5 | RC_INCLUDE | `57d89cecf43875e3eb28d79956ad309d3f5db6d74860b5d4debacf053257a40e` |
| `docs/modernization/phase-5/01_COMPATIBILITY_MATRIX.md` | ?? | DOCUMENTATION | phase-5 | RC_INCLUDE | `8b23ba60b2673a4a2354ad0bdad6c8bf71583cd76ce1b37e813af7eada524848` |
| `docs/modernization/phase-5/02_DEPRECATION_BASELINE.md` | ?? | DOCUMENTATION | phase-5 | RC_INCLUDE | `fed66a86cf3956e91c48ae5ebc908ad8e07f5687cf417a3b1414cba14542148c` |
| `docs/modernization/phase-5/03_CHANNELS_DAPHNE_UPGRADE.md` | ?? | DOCUMENTATION | phase-5 | RC_INCLUDE | `acf25ab4f3307561c00333492f7771a84d97b49c473a15def9afc902a76c00f7` |
| `docs/modernization/phase-5/04_PDF_RUNTIME_UPGRADE.md` | ?? | DOCUMENTATION | phase-5 | RC_INCLUDE | `271182527163e7e291b0d51d228c6bdad157a276bfc673101b98984e39c8d761` |
| `docs/modernization/phase-5/05_DJANGO_52_UPGRADE.md` | ?? | DOCUMENTATION | phase-5 | RC_INCLUDE | `00bf5d3f24df38ebcb9804639bc8ad50e091511ac41954ecb63f59c19045967d` |
| `docs/modernization/phase-5/06_DEPENDENCY_SECURITY_DELTA.md` | ?? | DOCUMENTATION | phase-5 | RC_INCLUDE | `777e5cdb57c6792d645d3cded01866513fc871b5dd5bd79b5f27992ad0f83363` |
| `docs/modernization/phase-5/07_RUNTIME_VERSION_DIFF.md` | ?? | DOCUMENTATION | phase-5 | RC_INCLUDE | `909a27bcaeafb45db71fc7c507ee322fd540b621d9249577991499d189cbe947` |
| `docs/modernization/phase-5/08_COMPATIBILITY_CHANGES.md` | ?? | DOCUMENTATION | phase-5 | RC_INCLUDE | `1c9299e7ff54c868402b16796ce8ddb8337156a316d92fa96e7c248679d3d7ed` |
| `docs/modernization/phase-5/09_PYTHON_313_UPGRADE.md` | ?? | DOCUMENTATION | phase-5 | RC_INCLUDE | `45f0d07d5ddf4c736fc9652ce0a3210834b478b16f64510fc5584545eafec0c7` |
| `docs/modernization/phase-5/10_FINAL_REPRODUCIBLE_ENVIRONMENT.md` | ?? | DOCUMENTATION | phase-5 | RC_INCLUDE | `8f85b3e939962ccf404b2de9e7ad897a8bf16be0c9f6d0b2928e9abbc9ac121c` |
| `docs/modernization/phase-5/11_REGRESSION_RESULTS.md` | ?? | DOCUMENTATION | phase-5 | RC_INCLUDE | `103124a03890c79e420a6afb22f79261118603acef5f162d2c137854331a920d` |
| `docs/modernization/phase-5/12_PHASE_6_HANDOFF.md` | ?? | DOCUMENTATION | phase-5 | RC_INCLUDE | `4788722876aa98c1322d947c0b9e6266bcda797067356b41027b05c7b07b81f3` |
| `docs/modernization/phase-5/13_CHECKPOINT_MANIFEST.md` | ?? | DOCUMENTATION | phase-5 | RC_INCLUDE | `7ed385e223c349234b3e5f9a2769812fe7e082d6578590d826dd0ed41f245815` |
| `docs/modernization/phase-6/00_PRE_CHANGE_BASELINE.md` | ?? | DOCUMENTATION | phase-6 | RC_INCLUDE | `979023def02377493d971a8213d1525fcdcf55fe6abdc740a0abc83a932915aa` |
| `docs/modernization/phase-6/01_DOMAIN_BOUNDARIES.md` | ?? | DOCUMENTATION | phase-6 | RC_INCLUDE | `011fef9871715efb72978119620e465914ad7b4a7e294bcc96ae1415fa80868a` |
| `docs/modernization/phase-6/02_LOGIC_EXTRACTION_MAP.md` | ?? | DOCUMENTATION | phase-6 | RC_INCLUDE | `038ca446b3edb9ec5edccc0838ef196edb193ef4e4bee601fe86e6011cdcbf11` |
| `docs/modernization/phase-6/03_MODULAR_CONVENTIONS.md` | ?? | DOCUMENTATION | phase-6 | RC_INCLUDE | `eeee7d896dc143bc12ba30ad1702d66c04c06108134dfd6e36c1e1a0a2f3f7f0` |
| `docs/modernization/phase-6/04_APPLICATION_USE_CASE_CATALOG.md` | ?? | DOCUMENTATION | phase-6 | RC_INCLUDE | `f0cc2b7abc33a9de39e08aa21d3525041102aff9f2d44a15b30abc7328a1fd23` |
| `docs/modernization/phase-6/05_SELECTOR_CATALOG.md` | ?? | DOCUMENTATION | phase-6 | RC_INCLUDE | `0c8d600c4cd06b50cfa0381510630b2cc11d9c568a61396a3857f5b25daa5be1` |
| `docs/modernization/phase-6/06_TRANSACTION_BOUNDARIES.md` | ?? | DOCUMENTATION | phase-6 | RC_INCLUDE | `7d2bde401fb18f1c43d58996513e9b1a277c3faf795abaf6b76fa6d2309100a8` |
| `docs/modernization/phase-6/07_FINAL_MODULE_DEPENDENCY_GRAPH.md` | ?? | DOCUMENTATION | phase-6 | RC_INCLUDE | `abfd3b1b7ea0fac302c5bcb2ccabc1e9ed1ea658251c820ec3a3f8132fad98a4` |
| `docs/modernization/phase-6/08_VIEW_RESPONSIBILITY_DELTA.md` | ?? | DOCUMENTATION | phase-6 | RC_INCLUDE | `c92a316d2bc45953d35b37db9c1b58216d763c3d46ebd53dd7e41019cbf19bdc` |
| `docs/modernization/phase-6/09_API_READINESS.md` | ?? | DOCUMENTATION | phase-6 | RC_INCLUDE | `1f062f5a7b824a6a280d7e5465cc8c6243321beb1358c7024f060f4bfe45d2dc` |
| `docs/modernization/phase-6/10_BUSINESS_RULE_CATALOG.md` | ?? | DOCUMENTATION | phase-6 | RC_INCLUDE | `37dfbf820e6ec4ab80e230b04cda83c30f3e4c9d06f3db9dff07b08dd75ad6a9` |
| `docs/modernization/phase-6/11_REMAINING_ARCHITECTURAL_DEBT.md` | ?? | DOCUMENTATION | phase-6 | RC_INCLUDE | `b791b3f9a9b7c7fcf8cad02615c4099b910b924ffb7484c7c388cdb5cb9dfe75` |
| `docs/modernization/phase-6/12_CHECKPOINT_MANIFEST.md` | ?? | DOCUMENTATION | phase-6 | RC_INCLUDE | `7b1ffcdf67f86638e7cd8e3591279caaffa127aef90a7a90d8fd4ecb6659aa4e` |
| `docs/modernization/phase-7/00_PRE_CHANGE_BASELINE.md` | ?? | DOCUMENTATION | phase-7 | RC_INCLUDE | `037e5459cd4353c9a4704afc4597514b489d889be337df34e0f54c4328ae9632` |
| `docs/modernization/phase-7/01_DRF_BASELINE.md` | ?? | DOCUMENTATION | phase-7 | RC_INCLUDE | `b251eab2890a5636e6a1d05bcb7cc6bab1a8a485ba8084b24dff5349aec1e449` |
| `docs/modernization/phase-7/02_API_V1_CONTRACT.md` | ?? | DOCUMENTATION | phase-7 | RC_INCLUDE | `4d6b8b8e29d3183013d8cc52ae058f02986de724a0096af2dc210baea5ede96f` |
| `docs/modernization/phase-7/03_API_AUTHENTICATION_DECISION.md` | ?? | DOCUMENTATION | phase-7 | RC_INCLUDE | `420129913e40768cc639b879448ca2bb399749b0b91756fe6ef35fdf782e290a` |
| `docs/modernization/phase-7/04_API_DATA_EXPOSURE_MATRIX.md` | ?? | DOCUMENTATION | phase-7 | RC_INCLUDE | `4410d062c5eba27dce48a9485ca6321031f701d676cac69f0350a0eac9aac8a4` |
| `docs/modernization/phase-7/05_PATIENT_API_GAP.md` | ?? | DOCUMENTATION | phase-7 | RC_INCLUDE | `bc7a1e07eeea80226435eef97c630c0440d8c80ca79698f80f17dd5ebe65cec1` |
| `docs/modernization/phase-7/06_API_SECURITY_MATRIX.md` | ?? | DOCUMENTATION | phase-7 | RC_INCLUDE | `cc953a939aa9c713a65795e22c351fefc889ae6abc1944ef2f942165a089717e` |
| `docs/modernization/phase-7/07_FRONTEND_API_READINESS.md` | ?? | DOCUMENTATION | phase-7 | RC_INCLUDE | `f601f73f0ae00f16ad9cfed6055d62b72155f7cb935459bbd34268b6fb7f83ea` |
| `docs/modernization/phase-7/08_MOBILE_API_EVOLUTION.md` | ?? | DOCUMENTATION | phase-7 | RC_INCLUDE | `d6b2ee7da8eec24307388ca2781f5be4958bc3e81fa426638650f1032f5aea22` |
| `docs/modernization/phase-7/09_API_SERVICE_REUSE_AUDIT.md` | ?? | DOCUMENTATION | phase-7 | RC_INCLUDE | `805e9abc0dcc0470a2df78f41915a9b3d7f5b3936006f946a6617cab2a153203` |
| `docs/modernization/phase-7/10_API_TEST_RESULTS.md` | ?? | DOCUMENTATION | phase-7 | RC_INCLUDE | `f84840c9fe16992d67bccc9a3827f2f1b4bfecd8e8303f4af5425b870f1d5f50` |
| `docs/modernization/phase-7/11_API_ENDPOINT_CATALOG.md` | ?? | DOCUMENTATION | phase-7 | RC_INCLUDE | `642a255e634d665704dd3999b16e9255e50108375906979d41249272dfcda90f` |
| `docs/modernization/phase-7/12_PHASE_8_HANDOFF.md` | ?? | DOCUMENTATION | phase-7 | RC_INCLUDE | `b8d7bd889483c92ab86c7500cc874719d6144e181f6b8484acd0817194bb9797` |
| `docs/modernization/phase-7/13_CHECKPOINT_MANIFEST.md` | ?? | DOCUMENTATION | phase-7 | RC_INCLUDE | `053d3c75790d9e1e981fba3a5b48661ccca265320bb48540e6d944eda9a48497` |
| `docs/modernization/phase-8/00_PRE_CHANGE_BASELINE.md` | ?? | DOCUMENTATION | phase-8 | RC_INCLUDE | `db68f83bdbab2047820f422e6b0b0264c21449c906b44d1d1f5e1a41fd7b8c67` |
| `docs/modernization/phase-8/01_FRONTEND_COMPATIBILITY_MATRIX.md` | ?? | DOCUMENTATION | phase-8 | RC_INCLUDE | `75470a25ede252fb0b4065310ea6957d4a9db447021467cacbcce54c5c87ea25` |
| `docs/modernization/phase-8/02_FRONTEND_DEPENDENCY_INVENTORY.md` | ?? | DOCUMENTATION | phase-8 | RC_INCLUDE | `432238f6d8bf9b8fc3bfe15ccce4b7b6321c79ff01ad4b47828902a6d401e0cf` |
| `docs/modernization/phase-8/03_FRONTEND_SECURITY_MODEL.md` | ?? | DOCUMENTATION | phase-8 | RC_INCLUDE | `6c3231155ba2d1d07cae98b843f354e893e9699f4baa493e4b61a97d22270a61` |
| `docs/modernization/phase-8/04_FRONTEND_STRANGLER_MAP.md` | ?? | DOCUMENTATION | phase-8 | RC_INCLUDE | `f00fc26e63ed6857b43f98d1ad044c0e001d8d8725a01f71ab08acfce956ca3b` |
| `docs/modernization/phase-8/05_FRONTEND_ARCHITECTURE.md` | ?? | DOCUMENTATION | phase-8 | RC_INCLUDE | `f387f4fec0b218bab06ebe678c7a34743f6091fdec4655801e3e78f2ddd84233` |
| `docs/modernization/phase-8/06_API_CLIENT_CONTRACT.md` | ?? | DOCUMENTATION | phase-8 | RC_INCLUDE | `a38a78750c927aa96c993d89eaec82fd1c57bb7bec8582330f1274718ca3e6ab` |
| `docs/modernization/phase-8/07_SESSION_CSRF_INTEGRATION.md` | ?? | DOCUMENTATION | phase-8 | RC_INCLUDE | `170e698ae8d1c35613c3eb7d547f4397fdeb0f630d3b31590572b2b9eba8d9af` |
| `docs/modernization/phase-8/08_PATIENT_BROWSER_MIGRATION.md` | ?? | DOCUMENTATION | phase-8 | RC_INCLUDE | `f1966b5c54e5cc8e1a945fabe0fcc889b9450c30aae1ca317ecbcdfc5da7b65f` |
| `docs/modernization/phase-8/09_FRONTEND_TEST_RESULTS.md` | ?? | DOCUMENTATION | phase-8 | RC_INCLUDE | `6a605762dceb978f232a995082f5eede1929bb6dd53fd3ca1602acf0d894838d` |
| `docs/modernization/phase-8/10_BUILD_AND_SECURITY_RESULTS.md` | ?? | DOCUMENTATION | phase-8 | RC_INCLUDE | `d6c53a4d70228bb54cb269d687ee702fff7ad8ae0d9b27ef45b4edeb2e784afc` |
| `docs/modernization/phase-8/11_LEGACY_COEXISTENCE.md` | ?? | DOCUMENTATION | phase-8 | RC_INCLUDE | `72cdb507b9b7251357f5df4f94457210412125231117467d231cf970a35a5e71` |
| `docs/modernization/phase-8/12_PHASE_8B_HANDOFF.md` | ?? | DOCUMENTATION | phase-8 | RC_INCLUDE | `9632c89f50a26fccfb2ee81fee79b8b0b2f92c4eb73336f02ec6763996b30b33` |
| `docs/modernization/phase-8/13_CHECKPOINT_MANIFEST.md` | ?? | DOCUMENTATION | phase-8 | RC_INCLUDE | `518527321a6df3fb6d7c59b499b46797e7a9f09fe5fb372c1dda9809bebf16b0` |
| `docs/modernization/phase-8b/00_PRE_CHANGE_BASELINE.md` | ?? | DOCUMENTATION | phase-8b | RC_INCLUDE | `c2e0f3557d9ad10f99992a4f7fd00d15755b78cd8109d63bbd58eb0cee028c0e` |
| `docs/modernization/phase-8b/01_EXAM_API_CONTRACT.md` | ?? | DOCUMENTATION | phase-8b | RC_INCLUDE | `d7540b24469f2f521f39fb6e70290182a0f47b66061f9da2d0ae8c99eb1eee92` |
| `docs/modernization/phase-8b/02_EXAM_BROWSER_ARCHITECTURE.md` | ?? | DOCUMENTATION | phase-8b | RC_INCLUDE | `66a5a4d3be95a6321e1e5c6e669bf90ebe3d2604d2114fb73caf7260e311d285` |
| `docs/modernization/phase-8b/03_EXAM_LIST_MIGRATION.md` | ?? | DOCUMENTATION | phase-8b | RC_INCLUDE | `4b0a9fa39bd04af97146d26bf8396d3ae726a9e35298dd3095cab3f5a3812156` |
| `docs/modernization/phase-8b/04_EXAM_DETAIL_MIGRATION.md` | ?? | DOCUMENTATION | phase-8b | RC_INCLUDE | `c0b2d71e9042087e24f95088bfa4b79e98ac2cdf741eb75ae12aa52fa40b0647` |
| `docs/modernization/phase-8b/05_PATIENT_EXAM_INTEROP.md` | ?? | DOCUMENTATION | phase-8b | RC_INCLUDE | `b4f49788b02813691cdf2969a1f5ef04c038ef3b5e3f1c7f840c2b2d02f14aef` |
| `docs/modernization/phase-8b/06_FRONTEND_SECURITY_REVIEW.md` | ?? | DOCUMENTATION | phase-8b | RC_INCLUDE | `3721c84928d5c430848f3086d6a2e2bfb42fa48a9efb3be6846c2a28a1eeb555` |
| `docs/modernization/phase-8b/07_FRONTEND_TEST_RESULTS.md` | ?? | DOCUMENTATION | phase-8b | RC_INCLUDE | `ed84d59f413737b8914e616535eb6bd939fee617d1d7018cd444474e5e7296d1` |
| `docs/modernization/phase-8b/08_BUILD_AND_AUDIT_RESULTS.md` | ?? | DOCUMENTATION | phase-8b | RC_INCLUDE | `d47a9f8f3bf966150a04d425d675ff32bb139817f53cf2201caf90492e03591d` |
| `docs/modernization/phase-8b/09_STRANGLER_STATUS.md` | ?? | DOCUMENTATION | phase-8b | RC_INCLUDE | `844506f4dec637347278960291a90d25ca24bea198dd375811bb71f2ea9c286d` |
| `docs/modernization/phase-8b/10_PHASE_8C_HANDOFF.md` | ?? | DOCUMENTATION | phase-8b | RC_INCLUDE | `9abd91d6ea6479209820d71c57863d6475ed22bf625c6efe1877377e379d3e75` |
| `docs/modernization/phase-8b/11_CHECKPOINT_MANIFEST.md` | ?? | DOCUMENTATION | phase-8b | RC_INCLUDE | `23746386ee02585c3ce2d31b5fc3c15e1dbd4f36acc4afcdc40acbc3de49c486` |
| `docs/modernization/phase-8c/00_PRE_CHANGE_BASELINE.md` | ?? | DOCUMENTATION | phase-8c | RC_INCLUDE | `4abbfc3ec2c7c26dfbdbdb4ce55ee2e499f273ed7ce4418ab9de86c836d115dd` |
| `docs/modernization/phase-8c/01_PATIENT_CREATE_API_CONTRACT.md` | ?? | DOCUMENTATION | phase-8c | RC_INCLUDE | `2ae93833ac3c5c64726466da589bcce45f655bf5214d7f8be83a223a0f6bbb11` |
| `docs/modernization/phase-8c/02_LEGACY_PATIENT_CREATE_PARITY.md` | ?? | DOCUMENTATION | phase-8c | RC_INCLUDE | `fdb6dbaa1d4e7247765f8db62b228ae8bb48da92bc9a7ac51ab30825338e8f75` |
| `docs/modernization/phase-8c/03_CLINICAL_WRITE_FAILURE_MODEL.md` | ?? | DOCUMENTATION | phase-8c | RC_INCLUDE | `e270557c32a3cb89b513ebe361d9cc35fa349bd52d992cc2cbec0653d436247d` |
| `docs/modernization/phase-8c/04_AUDIT_EVENT_REQUIREMENT.md` | ?? | DOCUMENTATION | phase-8c | RC_INCLUDE | `66471bb8575fc2edd72df18fe1dc7343455c12ba46c6011cf4a27539682c8ffb` |
| `docs/modernization/phase-8c/05_PATIENT_CREATE_ARCHITECTURE.md` | ?? | DOCUMENTATION | phase-8c | RC_INCLUDE | `cdde3aee5562b4530def5ffda93aa2044d1d38815504f9f625ddee46dc892a9b` |
| `docs/modernization/phase-8c/06_PATIENT_CREATE_MIGRATION.md` | ?? | DOCUMENTATION | phase-8c | RC_INCLUDE | `69901e8db96dc1f776642d16b56369424a9bbc9eed436e9f73df29720871d608` |
| `docs/modernization/phase-8c/07_CSRF_WRITE_VALIDATION.md` | ?? | DOCUMENTATION | phase-8c | RC_INCLUDE | `18c23a974b2ad82ee54a7ae7f509dacf8d3e6b44ac5c21993002e07e37db2837` |
| `docs/modernization/phase-8c/08_DUPLICATE_SUBMISSION_STRATEGY.md` | ?? | DOCUMENTATION | phase-8c | RC_INCLUDE | `e1e716b4e86d4ab9981ae45710e7dc11b46ec471158f826d5da798d61b8abf27` |
| `docs/modernization/phase-8c/09_FRONTEND_TEST_RESULTS.md` | ?? | DOCUMENTATION | phase-8c | RC_INCLUDE | `58bc209e8f8cc2df47487e74df64187c8903729634bd11b56c8aa11a7451de0d` |
| `docs/modernization/phase-8c/10_BUILD_AND_SECURITY_RESULTS.md` | ?? | DOCUMENTATION | phase-8c | RC_INCLUDE | `1275c197b4ca81ffffc0b21dfa5574f7468214f162a5c854ff4e0c33c1ee77ef` |
| `docs/modernization/phase-8c/11_STRANGLER_STATUS.md` | ?? | DOCUMENTATION | phase-8c | RC_INCLUDE | `3b123be6a536d5d71614cb42784569b255839c9c9018499012c1dc9c7f18cf97` |
| `docs/modernization/phase-8c/12_PHASE_8D_HANDOFF.md` | ?? | DOCUMENTATION | phase-8c | RC_INCLUDE | `dd250ecd7cfffc726ce6d86fe12e98c463eb5a3402f6b246bc4644a82acd228f` |
| `docs/modernization/phase-8c/13_CHECKPOINT_MANIFEST.md` | ?? | DOCUMENTATION | phase-8c | RC_INCLUDE | `201eebcd4b0b2830a6cede8b2e44c5d77cb8d5370f5da478f594e9b7aa8eda52` |
| `docs/modernization/phase-8d/00_PRE_CHANGE_BASELINE.md` | ?? | DOCUMENTATION | phase-8d | RC_INCLUDE | `152797abe436d64c43277d4eef61f0a9affcd209342953a3a06b29df2882ca0e` |
| `docs/modernization/phase-8d/01_CLINICAL_MEDIA_API_CONTRACT.md` | ?? | DOCUMENTATION | phase-8d | RC_INCLUDE | `16c0cfacea922d8312dc177d7b362a7b6c9160d5d5975d907bcc681673c5718c` |
| `docs/modernization/phase-8d/02_CLINICAL_MEDIA_FRONTEND_ARCHITECTURE.md` | ?? | DOCUMENTATION | phase-8d | RC_INCLUDE | `d0677c150e1c55d6605af276b871e0ffc5f1227c738cabbfb5f52bd6ca6165cf` |
| `docs/modernization/phase-8d/03_CLINICAL_MEDIA_AUDIT_REQUIREMENT.md` | ?? | DOCUMENTATION | phase-8d | RC_INCLUDE | `c0c89d44bf172c585fb6bd6ab919aae86b9297e3ce888a9ec906f70c689b4383` |
| `docs/modernization/phase-8d/04_CLINICAL_MEDIA_CSP_REQUIREMENTS.md` | ?? | DOCUMENTATION | phase-8d | RC_INCLUDE | `a7d03a79c0aea9d2bf7ef21037484bb1e1a65725217903a8ab6377499fd2c0ba` |
| `docs/modernization/phase-8d/05_CACHE_AND_PRIVACY_POLICY.md` | ?? | DOCUMENTATION | phase-8d | RC_INCLUDE | `5a86d3a3a0796fa32749253f09178cfa5623d24df27f6d987a23e9b327c044e8` |
| `docs/modernization/phase-8d/06_CLINICAL_MEDIA_VIEW_MIGRATION.md` | ?? | DOCUMENTATION | phase-8d | RC_INCLUDE | `23337964e871a998dbb872dbcc8bfb0b1e80df300f5b89a8b8562b36d7403c82` |
| `docs/modernization/phase-8d/07_FRONTEND_SECURITY_REVIEW.md` | ?? | DOCUMENTATION | phase-8d | RC_INCLUDE | `a6830b463d00fa0fd51e38d7e40398985fcc5ff58c5862f8cc11073bfac2270a` |
| `docs/modernization/phase-8d/08_FRONTEND_TEST_RESULTS.md` | ?? | DOCUMENTATION | phase-8d | RC_INCLUDE | `d8044446444fe11c5bc3e2009c7f792acd7cc261305074498419d164754761f9` |
| `docs/modernization/phase-8d/09_BACKEND_SECURITY_VALIDATION.md` | ?? | DOCUMENTATION | phase-8d | RC_INCLUDE | `badc3d25c2a725615d005d8943b9cfc029c152e83bab22be9dfb6c709ad0bad2` |
| `docs/modernization/phase-8d/10_BUILD_AND_AUDIT_RESULTS.md` | ?? | DOCUMENTATION | phase-8d | RC_INCLUDE | `339977cbe4a6bd5fd5c771764463e8d67f6fc2ed305eaef6a726603b8b78efda` |
| `docs/modernization/phase-8d/11_STRANGLER_STATUS.md` | ?? | DOCUMENTATION | phase-8d | RC_INCLUDE | `a912fc0abe5b69ed32296c5e86540873c79072e42f5f6aa266fac15c6228293e` |
| `docs/modernization/phase-8d/12_PHASE_8E_HANDOFF.md` | ?? | DOCUMENTATION | phase-8d | RC_INCLUDE | `e488290c3679b086f895078b582d1393c7db555e3b8854355022d81ac26b0598` |
| `docs/modernization/phase-8d/13_CHECKPOINT_MANIFEST.md` | ?? | DOCUMENTATION | phase-8d | RC_INCLUDE | `79e4f41e7b4925fcf23b3ea206069ccb8d73e136dd664a6ae9e12eac5012ec1c` |
| `docs/modernization/phase-8e/00_PRE_CHANGE_BASELINE.md` | ?? | DOCUMENTATION | phase-8e | RC_INCLUDE | `ca5fb20c9edb74c1d89d86d73abf45c46fd72dd845d873100db220d84d13dc33` |
| `docs/modernization/phase-8e/01_REPORT_FILE_API_CONTRACT.md` | ?? | DOCUMENTATION | phase-8e | RC_INCLUDE | `b4275c1b930bf363357ebf5fa0ea5fbc57fdcd9ca0e90c21345041e99a5feaaf` |
| `docs/modernization/phase-8e/02_REPORT_PDF_CSP_REQUIREMENTS.md` | ?? | DOCUMENTATION | phase-8e | RC_INCLUDE | `77afbf264839d4f11f76c7219bb0309ee4ed52d4f250bf4dd67a23d0e3f35b42` |
| `docs/modernization/phase-8e/03_REPORT_ACCESS_AUDIT_REQUIREMENT.md` | ?? | DOCUMENTATION | phase-8e | RC_INCLUDE | `9744ac5d5c9a439278f1b4b5c54a620847f2bb8aa0ab4b36aadccb8ce5d0aa4b` |
| `docs/modernization/phase-8e/04_REPORT_PRIVACY_AND_CACHE_POLICY.md` | ?? | DOCUMENTATION | phase-8e | RC_INCLUDE | `a162373ae147801c98254b27ab2150c145162613482f5876b13fe60ea0599a63` |
| `docs/modernization/phase-8e/05_REPORT_VIEW_FRONTEND_ARCHITECTURE.md` | ?? | DOCUMENTATION | phase-8e | RC_INCLUDE | `e7cff06373ae6bfc756b6584845ce5387dc6065b7c083d475dbd00e03d7d9c35` |
| `docs/modernization/phase-8e/06_REPORT_VIEW_MIGRATION.md` | ?? | DOCUMENTATION | phase-8e | RC_INCLUDE | `d0473359c854b6d415ab2a647fae651182a707e613cd6efca34ac1d08a6488bb` |
| `docs/modernization/phase-8e/07_FRONTEND_SECURITY_REVIEW.md` | ?? | DOCUMENTATION | phase-8e | RC_INCLUDE | `433655a719ce91b1b3cf81d7d3c1b07959ff2929cb956acb3b9def6a44a6ab85` |
| `docs/modernization/phase-8e/08_FRONTEND_TEST_RESULTS.md` | ?? | DOCUMENTATION | phase-8e | RC_INCLUDE | `577d6448a05340f50e6563bd1825dc5d79764f6f74ecc59cfecf2e3eae03acfe` |
| `docs/modernization/phase-8e/09_BACKEND_SECURITY_VALIDATION.md` | ?? | DOCUMENTATION | phase-8e | RC_INCLUDE | `76b619bf6d799ad7b6038a9a9e5bc705aa61c899a2bf4f9825a7700e7d70b117` |
| `docs/modernization/phase-8e/10_BUILD_AND_AUDIT_RESULTS.md` | ?? | DOCUMENTATION | phase-8e | RC_INCLUDE | `dbc6c7b1f0af7c007dda305f189809edba941c2b72429a7480d63177ee379e83` |
| `docs/modernization/phase-8e/11_STRANGLER_STATUS.md` | ?? | DOCUMENTATION | phase-8e | RC_INCLUDE | `c32379d822fe3f6500731a454ffc96ce980a0773d8c17f7475dcabdeff7aff36` |
| `docs/modernization/phase-8e/12_NEXT_PHASE_DECISION.md` | ?? | DOCUMENTATION | phase-8e | RC_INCLUDE | `c0896f544f3e8c8ae961d3811468da5b726e347a35e2442aa10af48ed342395d` |
| `docs/modernization/phase-8e/13_CHECKPOINT_MANIFEST.md` | ?? | DOCUMENTATION | phase-8e | RC_INCLUDE | `c9e37eb62ab55ea645c91baf9ec13995b8e262d02ed05337ccfe75850c417554` |
| `docs/modernization/phase-9/00_PRE_CHANGE_BASELINE.md` | ?? | DOCUMENTATION | phase-9 | RC_INCLUDE | `f032057084f5e0e8652e2d507f051879b8434f50ad06240b2876c3b5b6e2fcec` |
| `docs/modernization/phase-9/01_AUDIT_ARCHITECTURE.md` | ?? | DOCUMENTATION | phase-9 | RC_INCLUDE | `a65504a464c19b53083fae759db0c8608b90df9478e2fc8cb71b5e7f4627a7f5` |
| `docs/modernization/phase-9/02_AUDIT_FAILURE_POLICY.md` | ?? | DOCUMENTATION | phase-9 | RC_INCLUDE | `4c12972b3ae0b9983a39f42cdaf1a1bf82e0b6b2a954788d55faffd49b4f062b` |
| `docs/modernization/phase-9/03_WRITE_IDEMPOTENCY_POLICY.md` | ?? | DOCUMENTATION | phase-9 | RC_INCLUDE | `1d1358c84c576d5185ac463ed33d69161af24b12d6b52efe0444ed39fde4c8a6` |
| `docs/modernization/phase-9/04_PRODUCTION_PROXY_ARCHITECTURE.md` | ?? | DOCUMENTATION | phase-9 | RC_INCLUDE | `b1f4f09fc713fc7956885c97f47850602489d601f2a0535bb274ddc5487d3d41` |
| `docs/modernization/phase-9/05_EXTERNAL_SECRET_ROTATION_RUNBOOK.md` | ?? | DOCUMENTATION | phase-9 | RC_INCLUDE | `bd4b7783298952817473440501a6a745f2594c8b840912febdd6a789de8b6b17` |
| `docs/modernization/phase-9/06_GIT_HISTORY_REMEDIATION_RUNBOOK.md` | ?? | DOCUMENTATION | phase-9 | RC_INCLUDE | `b9b3f10f335c1ec862c0ddaf90443ed76a16087686eee7d869e0407ef41ba7b0` |
| `docs/modernization/phase-9/07_SECURITY_SCHEMA_CHANGES.md` | ?? | DOCUMENTATION | phase-9 | RC_INCLUDE | `fc81d89e2f7fcdfd45586b059d0291c60c713baad0266d596c161add0210fe9c` |
| `docs/modernization/phase-9/08_RATE_LIMITING_IMPLEMENTATION.md` | ?? | DOCUMENTATION | phase-9 | RC_INCLUDE | `518706969010b895039214847d4f86435a7c2b3ad5b92b8524868fcc2f356bad` |
| `docs/modernization/phase-9/09_REQUEST_CORRELATION_MODEL.md` | ?? | DOCUMENTATION | phase-9 | RC_INCLUDE | `34d21cd8f7082b9fecf3dc3f463766a80a76b6f5d481f4e1d16691afb59a30ae` |
| `docs/modernization/phase-9/10_REACT_CSP_POLICY.md` | ?? | DOCUMENTATION | phase-9 | RC_INCLUDE | `1c2f4c8d032ce18a1f689b711dd70e5a9bb6aa6ef89eb83540bed794587303f3` |
| `docs/modernization/phase-9/11_PRODUCTION_SECURITY_CONTRACT.md` | ?? | DOCUMENTATION | phase-9 | RC_INCLUDE | `1fc30888efc78eafed6f30efd05f242b6b6a40fcb83477e5f483c589f9b9fb3c` |
| `docs/modernization/phase-9/12_PREPRODUCTION_GATE_RESULTS.md` | ?? | DOCUMENTATION | phase-9 | RC_INCLUDE | `95f15d7b5084f9d74ae7c341d3c0d025e75392aaa5bf28afd389de20f2258dce` |
| `docs/modernization/phase-9/13_CHECKPOINT_MANIFEST.md` | ?? | DOCUMENTATION | phase-9 | RC_INCLUDE | `432e752575ee4f72a5fa1673f9728d078384eee70794d2825a60a93d628c199f` |
| `docs/modernization/phase-9/14_PHASE_10_HANDOFF.md` | ?? | DOCUMENTATION | phase-9 | RC_INCLUDE | `5f1b125b576fe16d197626ed8a5d1343c52ca5cb1656317fcfcdd425ed08b799` |
| `exam_core/__pycache__/asgi.cpython-311.pyc` | M | LOCAL_ONLY + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | `43690ba6efde9ddd963f5bbbc26c0b9de44ff9760b25f28b27cfd06de3ba64c9` |
| `exam_core/__pycache__/settings.cpython-311.pyc` | M | LOCAL_ONLY + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | `0e991128e30111531f29e4e81718380c2df1624b470cbd57341a0e5fa12ceb3c` |
| `exam_core/__pycache__/urls.cpython-311.pyc` | M | LOCAL_ONLY + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | `ed1804713c284458c260ddc201662ed38f60cc6cc2de2131abb17932c3c74464` |
| `exam_core/asgi.py` | M | PRODUCT_CODE | phase-11, phase-4 | RC_INCLUDE | `f0dc47197898815ddb225ae46c063e344234f4dc4fae04e3555fe19d00e676fb` |
| `exam_core/celery.py` | D | PRODUCT_CODE | phase-4 | RC_INCLUDE | — |
| `exam_core/health.py` | ?? | PRODUCT_CODE | phase-11 | RC_INCLUDE | `a1678b6ed00d2823707c304a77a5e9d4acc1da016e10bc3343f0a5aac540e2be` |
| `exam_core/production_contract.py` | ?? | DEPLOYMENT | phase-11 | RC_INCLUDE | `d2c4512727747fb40a6110b64602b807ed45990c3a5171d94a9f74a828c1fee1` |
| `exam_core/safe_logging.py` | ?? | SECURITY | phase-11 | RC_INCLUDE | `a569b8b147aab676aa9fb862da1403890792a4243dbb0a9e4ab5429397a51095` |
| `exam_core/settings_baseline.py` | ?? | DEPLOYMENT | phase-4 | RC_INCLUDE | `ececf6e0a8b94174aeb8ac185ff338a29f7ec94dddee3960f869370f775862da` |
| `exam_core/settings_production.py` | ?? | DEPLOYMENT | phase-11, phase-4 | RC_INCLUDE | `c9c1797194f15ad3fceec56b03d76b6fdd83eb6ce9272abfc7cb0d903e3ab729` |
| `exam_core/settings_test.py` | ?? | DEPLOYMENT | phase-4 | RC_INCLUDE | `f7599ca83b653add980c4e559a4aff3e9560a2b9e6c00ce601968e9b062924b1` |
| `exam_core/settings.py` | M | MIXED_PROVENANCE | P4/P6: pre-Phase1; ver revisión de hunks | RC_INCLUDE_OWNER_APPROVED | `313bd2600254054cb0cd46dc8a2ebbf0f8b444af2bf6df7ce971c23284c850bd` |
| `exam_core/urls.py` | M | MIXED_PROVENANCE | P4/P6: pre-Phase1; ver revisión de hunks | RC_INCLUDE_OWNER_APPROVED | `0b4cfa691c9ba7b7a921c096367d6b4c2ca03582a95989f83258534d0aa8a1f8` |
| `exam/__pycache__/consumers.cpython-311.pyc` | M | LOCAL_ONLY + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | `fd958d9f2b3a7e3a21faeb0a1990e0fba8a136c1b55e4068fd292c51776d23a0` |
| `exam/__pycache__/forms.cpython-311.pyc` | M | LOCAL_ONLY + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | `0ae0b49de11e44331f8c9ef764c789ebd005bea6fe8ff0b00c1680ffbbe030a4` |
| `exam/__pycache__/models.cpython-311.pyc` | M | LOCAL_ONLY + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | `b59d59cbb7f9a574255f6a900ee31a86f14db0a597b3c9f7e2753cec3470f3b6` |
| `exam/__pycache__/urls.cpython-311.pyc` | M | LOCAL_ONLY + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | `4daed9e2825c96abc52bf0e4d83791f141e06fe9bc74eb8dc06da16b76a1f79b` |
| `exam/__pycache__/views.cpython-311.pyc` | M | LOCAL_ONLY + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | `798a4ff54bc5f999779a8034bfb2fc544b4872d5c4cc077a6a2b5e9243eada5d` |
| `exam/.DS_Store` | M | LOCAL_ONLY + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | `2f96d309a8921c7d598179e10b2f3b661be8bf386117917d73078351bf2f6059` |
| `exam/api/__init__.py` | ?? | PRODUCT_CODE | phase-7 | RC_INCLUDE | `9afc1000949894fe549f00c18e9af884198ab95d4e1c186177e7f947f91bec90` |
| `exam/api/serializers.py` | ?? | PRODUCT_CODE | phase-7 | RC_INCLUDE | `8d0ccdb4bb5b6543a8a93f09a4df018c3817f95f9525f2eb1de801bbff3955ad` |
| `exam/api/urls.py` | ?? | PRODUCT_CODE | phase-7 | RC_INCLUDE | `68e2d95cbe7cae3e4d7e745db3f5f1ba56d0006950a9dd9334aa93c7803ed0dd` |
| `exam/api/views.py` | ?? | PRODUCT_CODE | phase-7, phase-8d, phase-8e, phase-9 | RC_INCLUDE | `c9102854f882a2ccab1a62564746aff0ba8392de8d325516d15c7bac91257f4b` |
| `exam/consumers.py` | M | MIXED_PROVENANCE | P4/P6: pre-Phase1; ver revisión de hunks | RC_INCLUDE_OWNER_APPROVED | `6d3be74144e3b16ab1d1c0dd17c0295828cd9b7fec512a464e2880813c78f284` |
| `exam/media_views.py` | ?? | SECURITY | phase-4 | RC_INCLUDE | `61df789a83af24195e41947edbe415f66b1f04ea76b8224cf053ab4b3ffb0e5d` |
| `exam/migrations/0003_typeexam_type_exam_url.py` | ?? | MIGRATION | phase-4, phase-5 | RC_INCLUDE | `c645a3fb426a08fb120d0647f1ca8dfb87e5ddcda6248f45a77207895d717534` |
| `exam/migrations/0004_alter_typeexam_type_exam_url.py` | ?? | MIGRATION | phase-4, phase-5 | RC_INCLUDE | `5a3b861e9805beef7f556b2ed78c3cf3c1d9589f4b212cbdda93e74127200627` |
| `exam/reporting.py` | ?? | PRODUCT_CODE | phase-6 | RC_INCLUDE | `f5bc24eee708e94aa42215c316570d1926fec47dc638f03e485c61e8cb270279` |
| `exam/selectors.py` | ?? | PRODUCT_CODE | phase-6 | RC_INCLUDE | `d112735f6c74bb800ccfe9cf05f5332d86de034a3ad7ed5a702f81f0f03dc24a` |
| `exam/services/__init__.py` | ?? | PRODUCT_CODE | phase-6 | RC_INCLUDE | `206db653c850759a0f1431ad483dbca1fe2fa6822c4cb0d00f3b11155eb769cf` |
| `exam/services/capture.py` | ?? | PRODUCT_CODE | phase-6 | RC_INCLUDE | `b7f02b512b9065ad26d8d5c1742b8ea09a23d64bb56c5b027e6e88e57fe5195e` |
| `exam/services/exams.py` | ?? | PRODUCT_CODE | phase-6 | RC_INCLUDE | `d899030dd95f195a2c5b2d7a05bffa71f27d8f99e795a616bccea8a6f2b96722` |
| `exam/services/reports.py` | ?? | PRODUCT_CODE | phase-6 | RC_INCLUDE | `270f074ad1d705ab19709e39c83a7593decf81b536a3cfc0cc5c53fabf8f9ed9` |
| `exam/services/samples.py` | ?? | PRODUCT_CODE | phase-6 | RC_INCLUDE | `3ddd273ca81aaa881135f851aa6821267443a6fd1fd5eba261b2b23a4b5656be` |
| `exam/templates/.DS_Store` | M | LOCAL_ONLY + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | `1f7a22ff573e46ca7fb2addde2c2f0a504af219a56861e116302abba0f13d4c0` |
| `exam/templates/reports/reportExam01.html` | M | MIXED_PROVENANCE | P4/P6: pre-Phase1; ver revisión de hunks | RC_INCLUDE_OWNER_APPROVED | `eef4e20533eab7d6d36895e56c485dbcfaaa77b4c4eda8efe720e7a38130c728` |
| `exam/templates/stream/listExams.html` | M | MIXED_PROVENANCE | P4/P6: pre-Phase1; ver revisión de hunks | RC_INCLUDE_OWNER_APPROVED | `0514ea975be7ef97b0918d240666aabae80a5fee6f1c01becb87fc0471581687` |
| `exam/templates/stream/streamExam.html` | M | MIXED_PROVENANCE | P4/P6: pre-Phase1; ver revisión de hunks | RC_INCLUDE_OWNER_APPROVED | `4f5577a788b5e2edd35a67f8c164dd1cefc575d933cc71ce5070cb883a6ccc01` |
| `exam/urls.py` | M | PRODUCT_CODE | phase-4 | RC_INCLUDE | `a492765535476c6636a7d8700a1d17025773160ca3c7f06c68772452b6177092` |
| `exam/views.py` | M | MIXED_PROVENANCE | P4/P6: pre-Phase1; ver revisión de hunks | RC_INCLUDE_OWNER_APPROVED | `c6e741295a9efc655b171380830ba53cf3e65a7816fb41441789599a10c86a25` |
| `frontend/.nvmrc` | ?? | FRONTEND | phase-8 | RC_INCLUDE | `5b9d0e73029969ae9000117cb877f17bb9841c1279bfe8024e294acfcf017800` |
| `frontend/eslint.config.js` | ?? | FRONTEND | phase-8 | RC_INCLUDE | `9cb0f57a79d61c1265f7ad3db92f076719410da3778996f1b3594dd817350244` |
| `frontend/index.html` | ?? | FRONTEND | phase-8 | RC_INCLUDE | `c74081d2cd8fd2fe0d8e9f3d7d25742da54bd3a9c1c34bd8992217b0593ee389` |
| `frontend/package-lock.json` | ?? | FRONTEND | phase-8 | RC_INCLUDE | `8e32b36e582c4294cd27e2fb0d4f629cc1ccddbc988c693062b5f1d627c9100e` |
| `frontend/package.json` | ?? | FRONTEND | phase-8 | RC_INCLUDE | `57813b71b1410adadf97e0ea63a3caf0ad6e2c3737a876e15a2deeba850a2733` |
| `frontend/README.md` | ?? | FRONTEND | phase-8 | RC_INCLUDE | `337eb7e2516195d5c0e3c052beddb96108b2bdfed3785edfe66896878d187afc` |
| `frontend/src/api/client.test.ts` | ?? | FRONTEND + TEST | phase-8, phase-8d | RC_INCLUDE | `c0b5f3c8a64293e492496cf7480e140ea5485feed3ebeead0a39b9a71e085e3e` |
| `frontend/src/api/client.ts` | ?? | FRONTEND | phase-10, phase-8, phase-8c, phase-8d | RC_INCLUDE | `d3bb28b4f37dfb7d79b951280906eb4142dc84d305092ffef4c2ba0ab6de4f1d` |
| `frontend/src/api/csrf.test.ts` | ?? | FRONTEND + TEST | phase-8 | RC_INCLUDE | `53ed729d6d1439674387a223e43fb7cc8f3aa78ce3651a1bfd9350a78d9d8d41` |
| `frontend/src/api/csrf.ts` | ?? | FRONTEND | phase-10, phase-8, phase-8c | RC_INCLUDE | `8f9aa932cf7f57114c0818c298cf3c1c338b8120877c2b781180637bfe4b2056` |
| `frontend/src/api/retryAfter.test.ts` | ?? | FRONTEND + TEST | P10 | RC_INCLUDE | `b6072b19d796a2e9f6c151307d0d866c1b61bc84ca6cb1480d738eef87d977f3` |
| `frontend/src/app/AppShell.tsx` | ?? | FRONTEND | phase-10, phase-8, phase-8b | RC_INCLUDE | `4e79b97a93fd6e88ab6cfc92bda9c6808a52c3b5234ee6f4178064d47ec2019b` |
| `frontend/src/app/ErrorBoundary.tsx` | ?? | FRONTEND | phase-8 | RC_INCLUDE | `7936adb4d88823837ab2145bcc98a231866d6a68adabc2323e3ed4d6d264c48c` |
| `frontend/src/app/HomePage.tsx` | ?? | FRONTEND | phase-8 | RC_INCLUDE | `e840efc82a15fa499ccb1960a1951f20d6946110ce18161e71facd4039b1268e` |
| `frontend/src/app/queryClient.test.ts` | ?? | FRONTEND + TEST | phase-8 | RC_INCLUDE | `058fbe0ac016836d572fc517be9d196a41b19e53191c6b455f47d78a2fe50be6` |
| `frontend/src/app/queryClient.ts` | ?? | FRONTEND | phase-10, phase-8, phase-8c | RC_INCLUDE | `0242047b69077fa98a67788e2214bb216056f2f84259829753955b76f6776627` |
| `frontend/src/app/RouteErrorPage.tsx` | ?? | FRONTEND | phase-8 | RC_INCLUDE | `533ea605cf9555d175fd8d1ef21c4cb4e9168936d8ba2b87ac6961cfb1035357` |
| `frontend/src/app/router.test.tsx` | ?? | FRONTEND + TEST | phase-10, phase-8, phase-8b, phase-8c | RC_INCLUDE | `895493701410e0f477d45d34cfe16eba4f5b265718f8d7c0b498e3d4b800fa29` |
| `frontend/src/app/router.tsx` | ?? | FRONTEND | phase-10, phase-8, phase-8b, phase-8c | RC_INCLUDE | `744de844ce7cd6912c0d5760fb8ba995e6e9b683e087db38f318aa482137e069` |
| `frontend/src/features/company/api.ts` | ?? | FRONTEND | phase-10, phase-8 | RC_INCLUDE | `c50c038d63aef9ddf7bb57c8627bd6eb0519925a3afee84f106707ad2e7599d1` |
| `frontend/src/features/company/CompanyGate.test.tsx` | ?? | FRONTEND + TEST | phase-8 | RC_INCLUDE | `b4b2ede93bdcab52379933c9a5b5822a16e71b495035a830b8f0b9421842d9a6` |
| `frontend/src/features/company/CompanyGate.tsx` | ?? | FRONTEND | phase-8 | RC_INCLUDE | `d8be83e4453d30f0fc77dbf1659e3681d2446cb7b20397b3a9886fe53a9d354a` |
| `frontend/src/features/company/context.ts` | ?? | FRONTEND | phase-8 | RC_INCLUDE | `51e31abfa41c5c919c77539da1d4f3d8b594f259be6ccff772e859e7c98ed615` |
| `frontend/src/features/company/hooks.ts` | ?? | FRONTEND | phase-10, phase-8 | RC_INCLUDE | `f3ff56e858dde388eb927476a1503731337e0262db11ccf20306e0bf034f9892` |
| `frontend/src/features/company/types.ts` | ?? | FRONTEND | phase-8 | RC_INCLUDE | `17634d7f73e178381b9e0e2abb0dcb40f6509d107c96dc80f5216da8a2efb1cd` |
| `frontend/src/features/exams/api.test.ts` | ?? | FRONTEND + TEST | phase-8b, phase-8d, phase-8e | RC_INCLUDE | `f621401515e2dfe75d2d6e1e86b91bc65096006f3b2a1f55bccc73aad6da60a2` |
| `frontend/src/features/exams/api.ts` | ?? | FRONTEND | phase-8b, phase-8d, phase-8e | RC_INCLUDE | `609313ca1926ca144f3c9c01aad445e664cf904d4cd6c5e660c5928cfc346343` |
| `frontend/src/features/exams/ExamDetailPage.test.tsx` | ?? | FRONTEND + TEST | phase-8b, phase-8d, phase-8e | RC_INCLUDE | `a05277678079884e7fe4cfeee8e70cc10d03044f78c3f2e4c0d2876be6691884` |
| `frontend/src/features/exams/ExamDetailPage.tsx` | ?? | FRONTEND | phase-8b, phase-8d, phase-8e | RC_INCLUDE | `a97200b4734d59e993cda95d51cd84d7f3b4af2429a2a8d0d3a11f744071222b` |
| `frontend/src/features/exams/ExamListPage.test.tsx` | ?? | FRONTEND + TEST | phase-8b | RC_INCLUDE | `57eefb73f10a9187bc8505740f708b8cfe855933db716dac8fdd2a6161ed0a48` |
| `frontend/src/features/exams/ExamListPage.tsx` | ?? | FRONTEND | phase-8b | RC_INCLUDE | `bf53cb73ceadb0ad450ba0a7309406820306d69f9cebfb38cb1fc3a22aab8a76` |
| `frontend/src/features/exams/ExamReportIntegration.test.tsx` | ?? | FRONTEND + TEST | phase-8e | RC_INCLUDE | `db1c778dca7539f13153a3e74d71a8ca33a79fb7c33821c2c4c60c5ad1f93e92` |
| `frontend/src/features/exams/ExamReportViewer.tsx` | ?? | FRONTEND | phase-10, phase-8e | RC_INCLUDE | `68ffc8bfab5d82ba9141b4f35745e993e4dacb6f158827b1ba8836182afb8405` |
| `frontend/src/features/exams/hooks.ts` | ?? | FRONTEND | phase-8b, phase-8d, phase-8e | RC_INCLUDE | `b70ae3833e27382ac63c285f0d4599114b073f7a030360a613d6068f515c7222` |
| `frontend/src/features/exams/SampleImageViewer.tsx` | ?? | FRONTEND | phase-10, phase-8d | RC_INCLUDE | `70b99dd88dc9fd483b3c45a496cb5f8904745ac1449b7875f4c856507a4f4cb9` |
| `frontend/src/features/exams/types.ts` | ?? | FRONTEND | phase-8b | RC_INCLUDE | `cc578a000e6630b56dd14baf1f0f6a3c1f13fe93c5959789cac851bed39fa23e` |
| `frontend/src/features/patients/api.test.ts` | ?? | FRONTEND + TEST | phase-8c | RC_INCLUDE | `53b6375262c7596a3d4dbbdeb6db9ff50cef8b3e0d99421dac593cc9f2af93be` |
| `frontend/src/features/patients/api.ts` | ?? | FRONTEND | phase-8, phase-8c | RC_INCLUDE | `0798805b29494b1d437d68b9549b0c3b7e955f7667f9b19dac1bcd8a3a45e807` |
| `frontend/src/features/patients/hooks.test.tsx` | ?? | FRONTEND + TEST | phase-8c | RC_INCLUDE | `63f850096b9c024a4932f16bd10a269d383c8128ef2d2760c4296a2baa7dce5c` |
| `frontend/src/features/patients/hooks.ts` | ?? | FRONTEND | phase-8, phase-8c | RC_INCLUDE | `fabc0fadb09ab9242f95e866103ca3e59bde711555f34fea4a767ee6d0c81576` |
| `frontend/src/features/patients/PatientCreatePage.test.tsx` | ?? | FRONTEND + TEST | phase-8c | RC_INCLUDE | `277281f6839ba5f30aa9dbdef3a92c62b8cd2abdefdf84b70a38a87216c042e0` |
| `frontend/src/features/patients/PatientCreatePage.tsx` | ?? | FRONTEND | phase-8c | RC_INCLUDE | `069e85ec2d8659732689ba15e9d0c3c47071164acade51767f5b3760abc27168` |
| `frontend/src/features/patients/PatientDetailPage.test.tsx` | ?? | FRONTEND + TEST | phase-8 | RC_INCLUDE | `4c12a5602cd57a55b40f68629abce2380d57c2fd291e54af50f464528bbe94df` |
| `frontend/src/features/patients/PatientDetailPage.tsx` | ?? | FRONTEND | phase-8, phase-8b | RC_INCLUDE | `db0555de307adbc85be0d1b7aa051db39685f3f86028b50ea26e1b1781b6020d` |
| `frontend/src/features/patients/PatientListPage.test.tsx` | ?? | FRONTEND + TEST | phase-8, phase-8c | RC_INCLUDE | `c6dc41ec047bd2a2cb2ea05223c041d6fcf80a29f5a86b41ea0b76ee9ec2693a` |
| `frontend/src/features/patients/PatientListPage.tsx` | ?? | FRONTEND | phase-8, phase-8b, phase-8c | RC_INCLUDE | `9e2942f19424d2ed7d2514f40bcd22f9527095216b3756e5cdad6ce3c0576b6a` |
| `frontend/src/features/patients/types.ts` | ?? | FRONTEND | phase-8, phase-8c | RC_INCLUDE | `20eaac68c6da4248662cc5113eb4ccf3ff67f537c3eea64c081ded13ace45dbf` |
| `frontend/src/features/session/api.test.ts` | ?? | FRONTEND + TEST | P10 (paths abreviados expandidos) | RC_INCLUDE | `df4ce9fef615e962814c1d95dfc4d21b9d8e741b6d9a3a5bf3e41364233505fc` |
| `frontend/src/features/session/api.ts` | ?? | FRONTEND | phase-10, phase-8 | RC_INCLUDE | `986582a92efbd3be6b01008d8df6d439f5f3ebb7e3c2d3f340ceaed28c098d63` |
| `frontend/src/features/session/context.ts` | ?? | FRONTEND | phase-8 | RC_INCLUDE | `757d5aebfea60e8f7997d1e918a6c6a8fbacc06574a739c50646c996731abd9a` |
| `frontend/src/features/session/hooks.ts` | ?? | FRONTEND | phase-10, phase-8 | RC_INCLUDE | `e655d2206b6791a34b5faf9787f32ca19568f8343b3979b44a0a2a81b332726a` |
| `frontend/src/features/session/lifecycle.test.ts` | ?? | FRONTEND + TEST | P10 (paths abreviados expandidos) | RC_INCLUDE | `4703fa969672348b3ae952cf1ed5caf397aa9a2c7af2f484f6c71564142c0c3e` |
| `frontend/src/features/session/lifecycle.ts` | ?? | FRONTEND | P10 (paths abreviados expandidos) | RC_INCLUDE | `61a5c9fecd73aa227a4bbecb7c1f43fd2a3b5e9cf37fcd418cd3ec04378b561d` |
| `frontend/src/features/session/LoginPage.test.tsx` | ?? | FRONTEND + TEST | P10 (paths abreviados expandidos) | RC_INCLUDE | `659ee7627f71bb2c5092409fb329c0057293904332c0d9775e2e1f91334739b3` |
| `frontend/src/features/session/LoginPage.tsx` | ?? | FRONTEND | P10 (paths abreviados expandidos) | RC_INCLUDE | `e1698c0eca71acc5ef4901d9392c8ba8e1d66ade4cb77f3179e2d105a876dd0a` |
| `frontend/src/features/session/LogoutButton.tsx` | ?? | FRONTEND | P10 (paths abreviados expandidos) | RC_INCLUDE | `c32f4e0f0a30ce6934daa92bff4285230e57b7a1d256c74a1eb11939a9e63493` |
| `frontend/src/features/session/returnPath.test.ts` | ?? | FRONTEND + TEST | P10 (paths abreviados expandidos) | RC_INCLUDE | `2d7a5932323c32a214b162f3f606e243580a25910bbd074a78d628a19c2d419b` |
| `frontend/src/features/session/SessionGate.test.tsx` | ?? | FRONTEND + TEST | phase-8 | RC_INCLUDE | `920121cf3dfde0301e44cb675dace2923db74306de1e8c1c0500311de9689660` |
| `frontend/src/features/session/SessionGate.tsx` | ?? | FRONTEND | phase-10, phase-8 | RC_INCLUDE | `f1aa904b89fe0e959f6346bb6725e4e39c67b173536bf4603c1f0382efbd34d1` |
| `frontend/src/features/session/types.ts` | ?? | FRONTEND | phase-10, phase-8 | RC_INCLUDE | `1cf3f5179fb2e65745a3866ffc478b76047543161ab3230c689be1cd0651b4d6` |
| `frontend/src/main.tsx` | ?? | FRONTEND | phase-8 | RC_INCLUDE | `8b7faea215b9bf293cc28161235c8497d968845f07576d5e9684451192475857` |
| `frontend/src/shared/components/Pagination.tsx` | ?? | FRONTEND | phase-8b | RC_INCLUDE | `d5ded3f637c573d372e4ad84ae1322d72dd740689327abf6b038e8517a24bacb` |
| `frontend/src/shared/config/routes.ts` | ?? | FRONTEND | phase-10, phase-8 | RC_INCLUDE | `b13620713654d42fd0ef055775793f3ca514b2474c97f61ed83bc2a01b059aeb` |
| `frontend/src/shared/format/date.ts` | ?? | FRONTEND | phase-8b | RC_INCLUDE | `5d3738751d936924bb3f9b1b8a9b2b444c5a21961f1ee3f9beb977693b6ceddf` |
| `frontend/src/shared/observability/clientErrorReporter.ts` | ?? | FRONTEND | phase-8 | RC_INCLUDE | `dfdf9312ef93661b10057f2c926742df830623e04f77d3df6f62ea7fbc303402` |
| `frontend/src/styles/global.css` | ?? | FRONTEND | phase-10, phase-8, phase-8b, phase-8c, phase-8d, phase-8e | RC_INCLUDE | `b1cdcf63137930dcb4ed36ceaa146d2b6e24024b468961068f5aba73f3ef2133` |
| `frontend/src/test/architecture.test.ts` | ?? | FRONTEND + TEST | phase-10, phase-8, phase-8b, phase-8c, phase-8d, phase-8e | RC_INCLUDE | `213c22eceff50185c5ce1eb39a48a014009ddf83cdded91864257afac0cfd46c` |
| `frontend/src/test/fixtures.ts` | ?? | FRONTEND + TEST | phase-8, phase-8b | RC_INCLUDE | `6521cea3dc515d7aed194b46d1e3d7d3816f76257c18173cd0f8852e5a0a9d05` |
| `frontend/src/test/render.tsx` | ?? | FRONTEND + TEST | phase-8 | RC_INCLUDE | `93a03a227210fe49d6a46382b45cc38e4a500f6259210fea39a9829cc401795f` |
| `frontend/src/test/setup.ts` | ?? | FRONTEND + TEST | phase-8 | RC_INCLUDE | `8c139572375e0d5c91f2be41081ebb5d1a7850bc9d36c8c2f1bf3980ccea4f5b` |
| `frontend/tsconfig.app.json` | ?? | FRONTEND | phase-8 | RC_INCLUDE | `edf7d9ac519fe830f68f41badb3c75b098a8ca6ff748010b7ce023cf8ae4a938` |
| `frontend/tsconfig.json` | ?? | FRONTEND | phase-8 | RC_INCLUDE | `770b4140bbb581e2dfd9ea9946ffc9c75a1d86ba7d2db5f77c83e37cbdf9d808` |
| `frontend/tsconfig.node.json` | ?? | FRONTEND | phase-8 | RC_INCLUDE | `ba6e10e8b77e103705cb0d492f4ca5b4cd2a70f499b55f034b1ebc64558d6034` |
| `frontend/vite.config.ts` | ?? | FRONTEND | phase-8 | RC_INCLUDE | `bd0e9492fed65eba22ad95241ebb209ef504dc5c08712f9caa610f73c9d86880` |
| `media/[REDACTED_TRACKED_0001]` | M | SECRET_OR_SENSITIVE + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | — |
| `media/[REDACTED_TRACKED_0002]` | M | SECRET_OR_SENSITIVE + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | — |
| `media/[REDACTED_TRACKED_0003]` | M | SECRET_OR_SENSITIVE + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | — |
| `media/[REDACTED_TRACKED_0004]` | M | SECRET_OR_SENSITIVE + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | — |
| `media/[REDACTED_TRACKED_0005]` | D | SECRET_OR_SENSITIVE + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | — |
| `media/[REDACTED_TRACKED_0006]` | D | SECRET_OR_SENSITIVE + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | — |
| `media/[REDACTED_TRACKED_0007]` | D | SECRET_OR_SENSITIVE + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | — |
| `media/[REDACTED_TRACKED_0008]` | D | SECRET_OR_SENSITIVE + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | — |
| `media/[REDACTED_TRACKED_0009]` | D | SECRET_OR_SENSITIVE + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | — |
| `media/[REDACTED_TRACKED_0010]` | D | SECRET_OR_SENSITIVE + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | — |
| `media/[REDACTED_TRACKED_0011]` | D | SECRET_OR_SENSITIVE + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | — |
| `media/[REDACTED_TRACKED_0012]` | D | SECRET_OR_SENSITIVE + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | — |
| `media/[REDACTED_TRACKED_0013]` | D | SECRET_OR_SENSITIVE + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | — |
| `media/[REDACTED_TRACKED_0014]` | D | SECRET_OR_SENSITIVE + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | — |
| `media/[REDACTED_TRACKED_0015]` | D | SECRET_OR_SENSITIVE + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | — |
| `media/[REDACTED_TRACKED_0016]` | D | SECRET_OR_SENSITIVE + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | — |
| `media/[REDACTED_TRACKED_0017]` | D | SECRET_OR_SENSITIVE + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | — |
| `media/[REDACTED_TRACKED_0018]` | D | SECRET_OR_SENSITIVE + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | — |
| `media/[REDACTED_TRACKED_0019]` | D | SECRET_OR_SENSITIVE + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | — |
| `media/[REDACTED_TRACKED_0020]` | D | SECRET_OR_SENSITIVE + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | — |
| `patient/__pycache__/models.cpython-311.pyc` | M | LOCAL_ONLY + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | `a52265319b730557c60de2cf66ec94b89435a6c37253b52e0124849f9e430356` |
| `patient/__pycache__/urls.cpython-311.pyc` | M | LOCAL_ONLY + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | `e656a820f92a9b134224cf0c6705c750b2549d7fd0c15ae53e0d7b34be1a6462` |
| `patient/__pycache__/views.cpython-311.pyc` | M | LOCAL_ONLY + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | `fc0676488da367186f6953b64ce38b16f9850e19ca210b23c93d4b46795f0300` |
| `patient/api/__init__.py` | ?? | PRODUCT_CODE | phase-7 | RC_INCLUDE | `527593ef6b184005b96da8e0bdc8757e6f288d9d640c06e35e24964035158885` |
| `patient/api/serializers.py` | ?? | PRODUCT_CODE | phase-7 | RC_INCLUDE | `6307cab2df13450ab406e742028f49dc6445c6c320676521a369816883bedd37` |
| `patient/api/urls.py` | ?? | PRODUCT_CODE | phase-7 | RC_INCLUDE | `22859f82943e9e936683feae1598480341f0806cf2d042d3c69bb9c2961f829b` |
| `patient/api/views.py` | ?? | PRODUCT_CODE | phase-7, phase-9 | RC_INCLUDE | `915e65be62ab11aa192ac1b60e28fc66f7f601f5a931fab4425a21e96fb0eae3` |
| `patient/authorization.py` | ?? | SECURITY | phase-4 | RC_INCLUDE | `70a0dc9fca7b56ec5dc5fb3822573efc48288ba8187e1dc772b069e77ad61b58` |
| `patient/migrations/0016_alter_patient_full_name_alter_patientexam_exam_url.py` | ?? | MIGRATION | phase-4, phase-5 | RC_INCLUDE | `5f70d6be34a9ea3a66a581c7d990af94e1cac506c80eec3ba3efe9defb53de67` |
| `patient/migrations/0017_alter_examsample_diagnostic_alter_examsample_name_and_more.py` | ?? | MIGRATION | phase-4, phase-5 | RC_INCLUDE | `3d1f29604083bb8cf2018bf10c556962ed7e439d12b3e661b2dd369cb2bc9154` |
| `patient/migrations/0018_alter_examsample_url_folder_sample.py` | ?? | MIGRATION | phase-4, phase-5 | RC_INCLUDE | `faeec60ea9215233d878a926b562a833d183a10a7dcb6dc8d822feb917a2847d` |
| `patient/migrations/0019_alter_examsample_diagnostic_alter_examsample_name_and_more.py` | ?? | MIGRATION | phase-4, phase-5 | RC_INCLUDE | `1b25a6a7d77365950bdbfc54cbaf268bfd7826ba46932b81efa36951fa2b2cb1` |
| `patient/migrations/0020_alter_examsample_sample_url_and_more.py` | ?? | MIGRATION | phase-4, phase-5 | RC_INCLUDE | `fb15e1b95ed621338cd2f0ea56ff196882a5ea4986edf6fd8e8d1f86def67704` |
| `patient/migrations/0021_patientexam_additional_procedures_and_more.py` | ?? | MIGRATION | phase-4, phase-5 | RC_INCLUDE | `9c071cf98c9d5e3b1f24071230e1116752efe4500e85befce9ca898c720860ad` |
| `patient/selectors.py` | ?? | PRODUCT_CODE | phase-6, phase-7 | RC_INCLUDE | `7548f74edae12b8ea620abf60cdf14d2330aaa8b039671e4827c18bd8dd3d5b3` |
| `patient/services.py` | ?? | PRODUCT_CODE | phase-6, phase-9 | RC_INCLUDE | `b4af6d92897d7b72611734fe23769ea53d37ef15e01e302da5a5b40fd6c8d7f7` |
| `patient/templates/list_patient.html` | D | LEGACY_PRESERVED | P4/P6: pre-Phase1; aprobación propietario | RC_INCLUDE_OWNER_APPROVED_DELETION | — |
| `patient/urls.py` | M | MIXED_PROVENANCE | P4/P6: pre-Phase1; ver revisión de hunks | RC_INCLUDE_OWNER_APPROVED | `a014115484ac394e8cb27f48a163fe66e95563c4598ab69299047858b9d2d755` |
| `patient/views.py` | M | MIXED_PROVENANCE | P4/P6: pre-Phase1; ver revisión de hunks | RC_INCLUDE_OWNER_APPROVED | `699fe83e9923dda88afafcec730682800f2ad7a6062016c426aaa36dec3d7682` |
| `pytest.ini` | ?? | TEST | phase-4 | RC_INCLUDE | `1bd904f46d0cdbd1c903fa0c09999e55c1c3f7092069bd8b78211c83ec359e61` |
| `requirements.txt` | M | MIXED_PROVENANCE + DEPLOYMENT | P4/P6: pre-Phase1; ver revisión de hunks | RC_INCLUDE | `7f0ede8f86de273980eb9064381dde9d2d9fd5f73b818b02325d1f017a4cbce3` |
| `requirements/baseline.lock.txt` | ?? | DEPLOYMENT + LEGACY_PRESERVED | phase-4, phase-5 | RC_INCLUDE | `239f2830ecf317f8dc902c08d8c4c21a140f1ddaabe74dc32891036b146394a0` |
| `requirements/phase4.lock.txt` | ?? | DEPLOYMENT + LEGACY_PRESERVED | phase-4, phase-5 | RC_INCLUDE | `4c8f7a660ca56365b566da3b03e2766de0b56b2f348e8b055b769679a07bbee1` |
| `requirements/phase5.lock.txt` | ?? | DEPLOYMENT | phase-5 | RC_INCLUDE | `894f8e5a3b75ff757b89230484132a85430f5ab7b2dcf6c2e444ea6df64fdd29` |
| `requirements/runtime.txt` | ?? | DEPLOYMENT | phase-4, phase-5 | RC_INCLUDE | `5168ad6009a793e1e05cf2df8ce925db0c9c12153e9379a74a4281b8338b7de1` |
| `requirements/test.txt` | ?? | DEPLOYMENT | phase-4, phase-5 | RC_INCLUDE | `71e14cd63b7c85ee6b28f1b4ad9abe27cb420b5b8b61592a27a7daead82ec28e` |
| `scripts/preproduction_gate.sh` | ?? | DEPLOYMENT | phase-11, phase-9 | RC_INCLUDE | `0a7fe3cebcc7f31e033abde6a1a4ce621d9161fb6c95cdb7c835e708985d4d10` |
| `scripts/production_smoke.py` | ?? | DEPLOYMENT | phase-11 | RC_INCLUDE | `55413c6052750eb52d9ae5a4388590ef88bc8847469f9f0fe0c59c60aad3bb9f` |
| `scripts/render_nginx.py` | ?? | DEPLOYMENT | phase-11 | RC_INCLUDE | `aec77a77f0d37971868aad6c5423c30ed68ce2f6111e877ed48016267b19e10f` |
| `scripts/run_production.sh` | ?? | DEPLOYMENT | phase-11 | RC_INCLUDE | `791d66fc74c2f9340f1b08bbe3a77d596b3b919e9303c85149f33d77784c76ac` |
| `scripts/security_gate.sh` | ?? | DEPLOYMENT | phase-11, phase-4, phase-9 | RC_INCLUDE | `fc0f3595730ddeb7345e82015540173c886258ef6a3f55bd9b44da946759874d` |
| `scripts/validate_proxy.py` | ?? | DEPLOYMENT | phase-11 | RC_INCLUDE | `f3bc4c27d8b78f0e088a94e5c8726c91a41a8ec4f3c56d05ba97c40b45c0c75a` |
| `security_audit/__init__.py` | ?? | SECURITY | P9 (paquete explícito) | RC_INCLUDE | `864a83ec5046d1840b4386ea1900e5cfa3305e28257c864cca3aac8b01088289` |
| `security_audit/apps.py` | ?? | SECURITY | P9 (paquete explícito) | RC_INCLUDE | `07690046f9c5750ab08d3d26ceed71556785eb36d92bea8428c68ac990db7570` |
| `security_audit/catalog.py` | ?? | SECURITY | P9 (paquete explícito) | RC_INCLUDE | `82d7e961ea7794f130e94a99817d5654e9769beafb858f7a8de8ac7b1c429e09` |
| `security_audit/context.py` | ?? | SECURITY | P9 (paquete explícito) | RC_INCLUDE | `ae9ba85d50491ceb2b93bbc7ea93191e955deb5cb098b0a32fe412105d31b97d` |
| `security_audit/management/__init__.py` | ?? | SECURITY | P9 (paquete explícito) | RC_INCLUDE | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `security_audit/management/commands/__init__.py` | ?? | SECURITY | P9 (paquete explícito) | RC_INCLUDE | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `security_audit/management/commands/cleanup_rate_limits.py` | ?? | SECURITY | P9 (paquete explícito) | RC_INCLUDE | `a6a50e69f68eb9779d97bbac71e871c37c75e0802b37374ef2bd4bd9b1723539` |
| `security_audit/middleware.py` | ?? | SECURITY | P9 (paquete explícito) | RC_INCLUDE | `dd4fe8a6bd75bc1f519d916cca7e8c1b134965e92e9b0b32707a18820a751d9a` |
| `security_audit/migrations/__init__.py` | ?? | MIGRATION | P9 (paquete explícito) | RC_INCLUDE | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `security_audit/migrations/0001_initial.py` | ?? | MIGRATION | P9 (paquete explícito) | RC_INCLUDE | `9e0f1924f4857a4f9e22e0874bcbf934a39aee9a0437e8f269d223772f771800` |
| `security_audit/models.py` | ?? | SECURITY | P9 (paquete explícito) | RC_INCLUDE | `65928184dfc92e058929a650182688e7ccd1a3bf06e6a8073ae7b5c93a4d1089` |
| `security_audit/rate_limits.py` | ?? | SECURITY | P9 (paquete explícito) | RC_INCLUDE | `c80d26e8356679599865522c25d9baea6fd19bb16aa17397efc46fb8a50f19f0` |
| `security_audit/services.py` | ?? | SECURITY | P9 (paquete explícito) | RC_INCLUDE | `d6521913e5164ca3d410990f183440df4995bddbe23d18314798e19579e7daa2` |
| `static/favicon.ico` | M | LEGACY_PRESERVED | P4/P6: pre-Phase1; aprobación propietario | RC_INCLUDE_OWNER_APPROVED_BINARY | `71c6e9b371e9e52c443208d398db2472569b34a2a6397eac01d405219c7889e8` |
| `tests/api/__init__.py` | ?? | TEST | phase-7 | RC_INCLUDE | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `tests/api/helpers.py` | ?? | TEST | phase-7 | RC_INCLUDE | `90b6eb0e5a31b42603b3c7e4a028386e6bf1d391c7d5d825d1673ed739ff59ff` |
| `tests/api/test_api_authentication.py` | ?? | TEST | phase-7 | RC_INCLUDE | `3bfba4bd46d11c47f77f20e35e41ab924616baed28426e4adaff54efaaf02a1a` |
| `tests/api/test_api_foundation.py` | ?? | TEST | phase-7 | RC_INCLUDE | `e8b588448b7ecab8b6759c8dbb55834e229c885d670ba96d521e64b2b8907437` |
| `tests/api/test_api_pagination_errors.py` | ?? | TEST | phase-7 | RC_INCLUDE | `f708fc279658a025296721707bd80faa5bf4539454d26e324647d2b9eaf6b519` |
| `tests/api/test_auth_session_lifecycle.py` | ?? | TEST | phase-10 | RC_INCLUDE | `95ff5ec5bc8491ba485324142e662ad1eda37942834827a9567ae8113241275e` |
| `tests/api/test_capture_api.py` | ?? | TEST | phase-7 | RC_INCLUDE | `054bb716c3a602ea7d695075e52e0cc2c0a7083deaddf667524b27f78e722848` |
| `tests/api/test_clinical_media_api.py` | ?? | TEST | phase-8d | RC_INCLUDE | `138d48e19b24720fd6affd30f40eceab3da05f4ab425389aa894ee84495c405f` |
| `tests/api/test_company_api.py` | ?? | TEST | phase-7 | RC_INCLUDE | `0dfbd8918739fc02fc25f0a25b131aaa3b52e40e7d134a90b9e557f184393c28` |
| `tests/api/test_exam_api.py` | ?? | TEST | phase-7 | RC_INCLUDE | `fb4a09ca5dbfec136eb32d80703894e43357a3a507d391fecb101a1f7f159648` |
| `tests/api/test_patient_api.py` | ?? | TEST | phase-7 | RC_INCLUDE | `fd796d7630be4521be1a674713250f7b24062b10ba7a97aa3db096be33f5440b` |
| `tests/api/test_report_file_api.py` | ?? | TEST | phase-8e | RC_INCLUDE | `b8b3d0c2675e3f03c747a8c7c6856952b4baff461d9e99141d9ca10ce4e2b871` |
| `tests/api/test_reporting_api.py` | ?? | TEST | phase-7 | RC_INCLUDE | `040c910a2075c838356bce480d3a179c453b1bdd47f0704ae201572ccd9f396e` |
| `tests/architecture/__init__.py` | ?? | TEST | phase-6 | RC_INCLUDE | `e839119090787f2fdaa935039a202fa3c0e88d3cd89706094ab3d1be8c0f8541` |
| `tests/architecture/test_module_boundaries.py` | ?? | TEST | phase-6, phase-7 | RC_INCLUDE | `9a79fb2efa16810a4398ff8bfefec61cb4432b34d7af8bb620073b8dd44e703f` |
| `tests/audit/__init__.py` | ?? | TEST | P9 (paquete explícito) | RC_INCLUDE | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `tests/audit/test_access_control.py` | ?? | TEST | P9 (paquete explícito) | RC_INCLUDE | `293d820032bc8e681766fc69200cd17a02650f869a2e990ad5ca85adca12d1ed` |
| `tests/audit/test_append_only.py` | ?? | TEST | P9 (paquete explícito) | RC_INCLUDE | `21a5df642a5b2b28139e62ff7ede3c1c82a535c85141a39cbffc8e66f9c9cfdc` |
| `tests/audit/test_integrations.py` | ?? | TEST | P9 (paquete explícito) | RC_INCLUDE | `b983c95eabf8e1872999165fd2ef668558afb1f3bd40918186bdd4e0ec6eba11` |
| `tests/audit/test_request_id.py` | ?? | TEST | P9 (paquete explícito) | RC_INCLUDE | `d97e317c277b71b0b42f70b51dbef9abc109d02e0bc8cfece1353939763bea9b` |
| `tests/characterization/test_auth.py` | ?? | TEST | phase-4 | RC_INCLUDE | `83a30857319f666934e8bceefff75ae6a75e459a1e3e8fd98daf1b8e0a4400c6` |
| `tests/characterization/test_capture.py` | ?? | TEST | phase-4 | RC_INCLUDE | `5b3d0b01a957723b700e2010f7b1211648eeaa9e635ed454347a6065378538f8` |
| `tests/characterization/test_company.py` | ?? | TEST | phase-4 | RC_INCLUDE | `8b53f30517bcc4c1b64060b3bab99cc26f23d638abd5d95b828ee97012994a06` |
| `tests/characterization/test_exam.py` | ?? | TEST | phase-4 | RC_INCLUDE | `9d8cde7c66fd66bb04068b64167d2d2c3e42475df924932919deead0b731720b` |
| `tests/characterization/test_patient.py` | ?? | TEST | phase-4 | RC_INCLUDE | `12ecd731611935a4a351a60fccaa9f4ba02e619fd1b5b1b895fcd838dbeccddc` |
| `tests/characterization/test_pdf.py` | ?? | TEST | phase-4, phase-5 | RC_INCLUDE | `bc49c559778bf2e8b812bae83161a19d1337e9427b8bd56b48b49f756e833b67` |
| `tests/characterization/test_startup.py` | ?? | TEST | phase-4 | RC_INCLUDE | `1e505e77f9471ee13cdfbddba20c9cab2cdfaf1c8f4055fa85a8e610736c51c2` |
| `tests/characterization/test_websocket.py` | ?? | TEST | phase-4 | RC_INCLUDE | `26ae2c60e7eb776f18b8ea9008709b5e1a732aa3eacef1b59494645436caefec` |
| `tests/conftest.py` | ?? | TEST | phase-4 | RC_INCLUDE | `2e7602bf0e74beba7c6dd136a34e23d0f8ca6f2de374997ccd819382dca93214` |
| `tests/deployment/__init__.py` | ?? | TEST | P9 (paquete explícito) | RC_INCLUDE | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `tests/deployment/test_health.py` | ?? | TEST | P11 | RC_INCLUDE | `deb325a58328bb3454521f9c0cad17be396b87e4b615ad3be2f2bd671c95ecf4` |
| `tests/deployment/test_operational_settings.py` | ?? | TEST | P11 | RC_INCLUDE | `6cc28c5ad9c7b6f696dad0f7756892d60210ff5f4d55eccef09dde858dfca8ca` |
| `tests/deployment/test_proxy_and_csp.py` | ?? | TEST | P9 + P11 | RC_INCLUDE | `c2185290d15fa00cccbb6bfcd5edc5c70f59a7103281f826ea5f3002ef7320fb` |
| `tests/deployment/test_safe_logging.py` | ?? | TEST | P11 | RC_INCLUDE | `3653634851609239e8df32dd4732092e0a83e87431b648453e9e27e1a59a481e` |
| `tests/deployment/test_smoke_and_renderer.py` | ?? | TEST | P11 | RC_INCLUDE | `f1d473d2f60172da646478dab8fec3cc711d435a5f696aface4922d47296885a` |
| `tests/rate_limit/__init__.py` | ?? | TEST | P9 (paquete explícito) | RC_INCLUDE | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `tests/rate_limit/conftest.py` | ?? | TEST | P9 + P11A | RC_INCLUDE | `805733e7aad212b5f6994152fd90a359595c80248b5d33e63c97b4324ba8ec2a` |
| `tests/rate_limit/test_clock_boundaries.py` | ?? | TEST | P9 + P11A | RC_INCLUDE | `8fac56728d69c3e7de8185782e718a70932021e39927793410af165b48e845cf` |
| `tests/rate_limit/test_endpoint_limits.py` | ?? | TEST | P9 + P11A | RC_INCLUDE | `be15783c22cdd85e4b379380e6e5aa8ae5a12c7a311a2e7520844f6790b6bff0` |
| `tests/rate_limit/test_rate_limit.py` | ?? | TEST | P9 + P11A | RC_INCLUDE | `4a5bbe8c6190ca61d86c88a30ef9b773f35866f0a950a93de472897741f116c4` |
| `tests/security_baseline/test_authorization.py` | ?? | TEST | phase-4 | RC_INCLUDE | `7a437c31d2541adc731e8726920b98c26d4755777268053ab0d286b56c546766` |
| `tests/security_baseline/test_global_lists_and_routes.py` | ?? | TEST | phase-4 | RC_INCLUDE | `de94119317b88defcfb0a1d65dea2883a5e3adbe4d9f84b2b00c0a17fd16cd3a` |
| `tests/security_baseline/test_password_and_csrf.py` | ?? | TEST | phase-4 | RC_INCLUDE | `d045e0e69e95a2c02261c193ade0385a4efbeae9c1d3f8ea60dc7a031ba57328` |
| `tests/security_baseline/test_pdf_media.py` | ?? | TEST | phase-4 | RC_INCLUDE | `6932701a5eb63aa0310efa75af0a7a1c5c79eb0ff3c4e1a31409bcfb53066b29` |
| `tests/security_baseline/test_websocket_security.py` | ?? | TEST | phase-4 | RC_INCLUDE | `37a60b341cbb95bff6ac988e36cd2e820d90bddf45105e376e24957ccd92610e` |
| `tests/security_hardening/__init__.py` | ?? | TEST | phase-4 | RC_INCLUDE | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `tests/security_hardening/test_error_safety.py` | ?? | TEST | phase-4, phase-6 | RC_INCLUDE | `32d1893a31b25517a73aace060c60c004cf787e285cf257ef273792d28a65c0f` |
| `tests/security_hardening/test_production_settings.py` | ?? | TEST | phase-4 | RC_INCLUDE | `714a0e96e9aa330b72a42bca1c0a748f8dfc046071d1f4fff8483417a1017fdf` |
| `tests/services/__init__.py` | ?? | TEST | phase-6 | RC_INCLUDE | `fec4ce7b2dd36c47c007aafeae7cbaef35658f710523c16b163eab76042bd02a` |
| `tests/services/test_company_services.py` | ?? | TEST | phase-6 | RC_INCLUDE | `99a777995667972a1d401ac3e6d70203fa4ab32d2218ce33aa100e7388d082e6` |
| `tests/services/test_exam_services.py` | ?? | TEST | phase-6 | RC_INCLUDE | `7ec2c412271fbba7db9684e4869b2c48adc1d72fac9db4cc8ec630e4d6103184` |
| `tests/services/test_patient_services.py` | ?? | TEST | phase-6 | RC_INCLUDE | `7f38bc7ac48a739c4607d2f758002ca963746bd3d6faf3cba9f80eb22256303b` |
| `tests/services/test_selectors.py` | ?? | TEST | phase-6 | RC_INCLUDE | `23f4eadc08c61bbee9f911f24599112d99bad6b942fc9c54f451d60ddb8325db` |
| `user/__pycache__/forms.cpython-311.pyc` | M | LOCAL_ONLY + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | `be78e430674e6e694dafc15f121a536cc6a761d2047e1193235551ffeccbb765` |
| `user/__pycache__/urls.cpython-311.pyc` | M | LOCAL_ONLY + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | `c47a450ddd74f0e10b30eb6eed817ce2f61cc7aeec6803c88cff50eb279154aa` |
| `user/__pycache__/views.cpython-311.pyc` | M | LOCAL_ONLY + DO_NOT_VERSION | P4; Git actual (contenido excluido) | RC_EXCLUDE | `16c8edc570205a596a68ccf90393e7b6ff4e45ce5d31161794afcc44dc57d05a` |
| `user/api/__init__.py` | ?? | PRODUCT_CODE | phase-7 | RC_INCLUDE | `884b3887e5812c96569d33dc6acd4bc96f6eae979c1869b79519c002d7c16f29` |
| `user/api/serializers.py` | ?? | PRODUCT_CODE | phase-7 | RC_INCLUDE | `d4fb1df87ce97df8027507c8877a6dd049da8013dc95791cf8f352bccabb2798` |
| `user/api/urls.py` | ?? | PRODUCT_CODE | phase-7 | RC_INCLUDE | `30bdcf510dbf32aa2e739bb55455ddce1ba76d69a4f5e4e9b332d2186b023d14` |
| `user/api/views.py` | ?? | PRODUCT_CODE | phase-7 | RC_INCLUDE | `b7f9284582b1718fee05c99449a1933acc227605bad3c432f719d9b554761742` |
| `user/templates/base.html` | M | PRODUCT_CODE | phase-4 | RC_INCLUDE | `3937538c7380db5d3b198ff67b741a52bf523ade2a436002bbab13cb4940c705` |
| `user/templates/home.html` | M | MIXED_PROVENANCE | P4/P6: pre-Phase1; ver revisión de hunks | RC_INCLUDE_OWNER_APPROVED | `8ffe9370913d776cdba55725a421a2d734d22536e721771d63b9443536ae2e21` |
| `user/templates/register.html` | M | PRODUCT_CODE | phase-11 | RC_INCLUDE | `0b7c8d5c5ca760bed6b17c5eb8019720a9be852f35c101286581923738ce1580` |
| `user/views.py` | M | PRODUCT_CODE | phase-4, phase-6, phase-7 | RC_INCLUDE | `2b1d1862a650725e1e65af1f686b8a32223e0f433d70131c0a23c5932e2af49a` |

## Archivo histórico: revisión de los 45 hunks en Phase 12

Esta sección conserva la incertidumbre de AUTORÍA, no una decisión de release
pendiente. Las tablas son observaciones del 2026-09-05, anteriores a la aprobación
del propietario. Phase 12A acepta cada snapshot completo por hash y prohíbe dividirlo.
UNKNOWN_OWNER_DECISIONS=0. No reinterpretar las peticiones históricas de revisión
como instrucciones de staging parcial ni como nuevas condiciones de aprobación.


Convenciones: H01, H02, etc. corresponden al orden del diff actual HEAD → worktree,
con contexto 3. SAFE_HUNKS son únicamente porciones de modernización identificadas
sin ambigüedad y revisadas; no autorizan staging independiente de sus dependencias.
MODERNIZATION_HUNKS describe responsabilidad acreditada; USER_PREEXISTING_HUNKS
indica lo demostrado o un candidato explícitamente rotulado como tal. Un candidato
no confirmado queda además en UNKNOWN_HUNKS. Las categorías pueden coexistir en
un mismo hunk; no se inventa una separación histórica por números de líneas.

### .gitignore

- SAFE_HUNKS: clasificación histórica; unidad actual aprobada = archivo completo, sin staging de hunks.
- USER_PREEXISTING_HUNKS: el diff del archivo precede Phase 1; candidatos y limitaciones indicados por hunk abajo.
- MODERNIZATION_HUNKS: porciones M indicadas abajo; no atribución de todo el archivo.
- UNKNOWN_HUNKS: incertidumbre histórica conservada; aprobación del snapshot completo recibida en Phase 12A.

| Hunk | Coordenadas HEAD → actual | Clasificación manual |
| --- | --- | --- |
| H01 | `@@ -0,0 +1,143 @@` | M: líneas 96–136 (exclusiones locales/secretos, fases 1–4), 138–143 (frontend, fase 8). U candidato: reglas iniciales 1–94; el archivo ya existía sin seguimiento. UNKNOWN: atribución exacta de 1–94; conservar todas las reglas hasta decisión. |

### company/templates/list_patient.html

- SAFE_HUNKS: clasificación histórica; unidad actual aprobada = archivo completo, sin staging de hunks.
- USER_PREEXISTING_HUNKS: el diff del archivo precede Phase 1; candidatos y limitaciones indicados por hunk abajo.
- MODERNIZATION_HUNKS: porciones M indicadas abajo; no atribución de todo el archivo.
- UNKNOWN_HUNKS: incertidumbre histórica conservada; aprobación del snapshot completo recibida en Phase 12A.

| Hunk | Coordenadas HEAD → actual | Clasificación manual |
| --- | --- | --- |
| H01 | `@@ -40,11 +40,33 @@` | M: ningún subhunk de modernización aislable en este diff; la ruta protegida ya aparece en HEAD. U candidato: botón/icono Examen, fallback y bloque comentado. UNKNOWN: autoría exacta de este único hunk; aprobar la presentación actual. |

### exam/consumers.py

- SAFE_HUNKS: clasificación histórica; unidad actual aprobada = archivo completo, sin staging de hunks.
- USER_PREEXISTING_HUNKS: el diff del archivo precede Phase 1; candidatos y limitaciones indicados por hunk abajo.
- MODERNIZATION_HUNKS: porciones M indicadas abajo; no atribución de todo el archivo.
- UNKNOWN_HUNKS: incertidumbre histórica conservada; aprobación del snapshot completo recibida en Phase 12A.

| Hunk | Coordenadas HEAD → actual | Clasificación manual |
| --- | --- | --- |
| H01 | `@@ -1,39 +1,56 @@` | M: autorización actor/tenant, database_sync_to_async, guardas de grupo y supresión de logs (3C/3D). U: se registró un diff preexistente, sin patch. UNKNOWN: separación de guardas de errores/formatos heredados respecto de 3C/3D; no dividir el hunk de autorización. |
| H02 | `@@ -43,16 +60,18 @@` | M: supresión de excepciones/logs con datos sensibles (3D); payload message preservado. U candidato: try/except de video_message. UNKNOWN: atribución del try/except y su indentación; revisar el hunk completo. |

### exam/templates/reports/reportExam01.html

- SAFE_HUNKS: clasificación histórica; unidad actual aprobada = archivo completo, sin staging de hunks.
- USER_PREEXISTING_HUNKS: el diff del archivo precede Phase 1; candidatos y limitaciones indicados por hunk abajo.
- MODERNIZATION_HUNKS: porciones M indicadas abajo; no atribución de todo el archivo.
- UNKNOWN_HUNKS: incertidumbre histórica conservada; aprobación del snapshot completo recibida en Phase 12A.

| Hunk | Coordenadas HEAD → actual | Clasificación manual |
| --- | --- | --- |
| H01 | `@@ -84,7 +84,7 @@` | M: no hay subhunk de seguridad aislable; Phase 5 no cambió esta plantilla. U candidato: retirada del rótulo Clínica/Laboratorio, sin cambio de campos. UNKNOWN: confirmar conservación del formato PDF actual. |

### exam/templates/stream/listExams.html

- SAFE_HUNKS: clasificación histórica; unidad actual aprobada = archivo completo, sin staging de hunks.
- USER_PREEXISTING_HUNKS: el diff del archivo precede Phase 1; candidatos y limitaciones indicados por hunk abajo.
- MODERNIZATION_HUNKS: porciones M indicadas abajo; no atribución de todo el archivo.
- UNKNOWN_HUNKS: incertidumbre histórica conservada; aprobación del snapshot completo recibida en Phase 12A.

| Hunk | Coordenadas HEAD → actual | Clasificación manual |
| --- | --- | --- |
| H01 | `@@ -16,32 +16,38 @@` | M: compatibilidad actual de page con el listado autorizado verificada; ningún subhunk de esta plantilla atribuible a una fase con precisión. U candidato: botones SVG, clases y paginación visual. UNKNOWN: separación exacta de paginación y presentación preexistentes. |

### exam/templates/stream/streamExam.html

- SAFE_HUNKS: clasificación histórica; unidad actual aprobada = archivo completo, sin staging de hunks.
- USER_PREEXISTING_HUNKS: el diff del archivo precede Phase 1; candidatos y limitaciones indicados por hunk abajo.
- MODERNIZATION_HUNKS: porciones M indicadas abajo; no atribución de todo el archivo.
- UNKNOWN_HUNKS: incertidumbre histórica conservada; aprobación del snapshot completo recibida en Phase 12A.

| Hunk | Coordenadas HEAD → actual | Clasificación manual |
| --- | --- | --- |
| H01 | `@@ -84,9 +84,11 @@` | M: ninguno acreditado para esta condición de interfaz. U candidato: restricción visual del botón de congelamiento por nombres de usuario. UNKNOWN: aprobar conservación o revisar en otra tarea; no es una barrera de autorización backend. |
| H02 | `@@ -133,6 +135,207 @@` | M: únicamente los mensajes neutros activos en líneas 188, 306 y 312 están atribuidos a Phase 11. SAFE_HUNKS=esas tres líneas. U candidato: algoritmo local 64×64, umbrales, temporizador, cámara, miniaturas y captura. X-CSRFToken ya existía antes de 3C según 01_CSRF_SURFACE; no es una adición atribuible a 3C. UNKNOWN: origen exacto del resto del bloque 138–341; sin patch previo no se puede separar del trabajo del usuario. |
| H03 | `@@ -301,5 +504,5 @@` | M: ningún cambio funcional de modernización acreditado. U candidato: cierre del bloque script antiguo ahora comentado. UNKNOWN: revisar junto al hunk anterior; no reactivar el script antiguo. |

### exam/views.py

- SAFE_HUNKS: clasificación histórica; unidad actual aprobada = archivo completo, sin staging de hunks.
- USER_PREEXISTING_HUNKS: el diff del archivo precede Phase 1; candidatos y limitaciones indicados por hunk abajo.
- MODERNIZATION_HUNKS: porciones M indicadas abajo; no atribución de todo el archivo.
- UNKNOWN_HUNKS: incertidumbre histórica conservada; aprobación del snapshot completo recibida en Phase 12A.

| Hunk | Coordenadas HEAD → actual | Clasificación manual |
| --- | --- | --- |
| H01 | `@@ -1,16 +1,15 @@` | M: Imports de autorización/Http404; eliminación de dependencias trasladadas a services/reporting (3B/3C/6). U: el archivo ya tenía cambios antes de Phase 1; los checkpoints no conservaron ese patch. UNKNOWN: partición exacta entre delta del usuario y refactor/seguridad en este hunk compuesto; revisar versión integrada. |
| H02 | `@@ -23,15 +22,31 @@` | M: Imports selectors/services/reporting, RateScope y control rate (6/9); SAFE_ERROR_MESSAGE (3D). U: el archivo ya tenía cambios antes de Phase 1; los checkpoints no conservaron ese patch. UNKNOWN: partición exacta entre delta del usuario y refactor/seguridad en este hunk compuesto; revisar versión integrada. |
| H03 | `@@ -70,7 +85,6 @@` | M: Eliminación de print de TypeExam (3D). U: el archivo ya tenía cambios antes de Phase 1; los checkpoints no conservaron ese patch. UNKNOWN: ninguno funcional adicional identificable en este hunk; SAFE_HUNKS=M, sin atribuir el archivo completo. |
| H04 | `@@ -94,12 +108,10 @@` | M: Eliminación de prints de búsqueda TypeExam (3D). U: el archivo ya tenía cambios antes de Phase 1; los checkpoints no conservaron ese patch. UNKNOWN: ninguno funcional adicional identificable en este hunk; SAFE_HUNKS=M, sin atribuir el archivo completo. |
| H05 | `@@ -117,7 +129,6 @@` | M: Retirada csrf_exempt de cancel (3C). U: el archivo ya tenía cambios antes de Phase 1; los checkpoints no conservaron ese patch. UNKNOWN: ninguno funcional adicional identificable en este hunk; SAFE_HUNKS=M, sin atribuir el archivo completo. |
| H06 | `@@ -125,7 +136,7 @@` | M: Uso de enabled_exam_types (6). U: el archivo ya tenía cambios antes de Phase 1; los checkpoints no conservaron ese patch. UNKNOWN: ninguno funcional adicional identificable en este hunk; SAFE_HUNKS=M, sin atribuir el archivo completo. |
| H07 | `@@ -137,47 +148,41 @@` | M: listExams/detailExams autorizados (3B), retiro csrf_exempt (3C), selectors (6). U: el archivo ya tenía cambios antes de Phase 1; los checkpoints no conservaron ese patch. UNKNOWN: partición exacta entre delta del usuario y refactor/seguridad en este hunk compuesto; revisar versión integrada. |
| H08 | `@@ -188,7 +193,7 @@` | M: Uso de enabled_exam_types al guardar catálogo (6). U: el archivo ya tenía cambios antes de Phase 1; los checkpoints no conservaron ese patch. UNKNOWN: ninguno funcional adicional identificable en este hunk; SAFE_HUNKS=M, sin atribuir el archivo completo. |
| H09 | `@@ -201,149 +206,88 @@` | M: Errores neutros (3D), protección CSRF (3C), guardar_captura delegado (6), rate de captura y creación (9), videoStream delegado (6). U: el archivo ya tenía cambios antes de Phase 1; los checkpoints no conservaron ese patch. UNKNOWN: partición exacta entre delta del usuario y refactor/seguridad en este hunk compuesto; revisar versión integrada. |
| H10 | `@@ -354,11 +298,11 @@` | M: Error neutro en videoStream (3D). U: el archivo ya tenía cambios antes de Phase 1; los checkpoints no conservaron ese patch. UNKNOWN: ninguno funcional adicional identificable en este hunk; SAFE_HUNKS=M, sin atribuir el archivo completo. |
| H11 | `@@ -391,7 +335,6 @@` | M: Retirada print en bloque antiguo PDF (3D); no reactivar código legacy. U: el archivo ya tenía cambios antes de Phase 1; los checkpoints no conservaron ese patch. UNKNOWN: ninguno funcional adicional identificable en este hunk; SAFE_HUNKS=M, sin atribuir el archivo completo. |
| H12 | `@@ -410,66 +353,46 @@` | M: streamExam: tenant/selector/service (3B/6), CSRF (3C), rate creación (9), errores/logs neutros (3D). U: el archivo ya tenía cambios antes de Phase 1; los checkpoints no conservaron ese patch. UNKNOWN: partición exacta entre delta del usuario y refactor/seguridad en este hunk compuesto; revisar versión integrada. |
| H13 | `@@ -478,11 +401,11 @@` | M: Error neutro en streamExam (3D). U: el archivo ya tenía cambios antes de Phase 1; los checkpoints no conservaron ese patch. UNKNOWN: ninguno funcional adicional identificable en este hunk; SAFE_HUNKS=M, sin atribuir el archivo completo. |
| H14 | `@@ -514,7 +437,6 @@` | M: Retirada print en bloque antiguo PDF (3D); no reactivar. U: el archivo ya tenía cambios antes de Phase 1; los checkpoints no conservaron ese patch. UNKNOWN: ninguno funcional adicional identificable en este hunk; SAFE_HUNKS=M, sin atribuir el archivo completo. |
| H15 | `@@ -533,15 +455,13 @@` | M: Supresión de prints/errores expuestos en bloque antiguo (3D). U: el archivo ya tenía cambios antes de Phase 1; los checkpoints no conservaron ese patch. UNKNOWN: ninguno funcional adicional identificable en este hunk; SAFE_HUNKS=M, sin atribuir el archivo completo. |
| H16 | `@@ -559,137 +479,44 @@` | M: Extracción render_pdf_bytes/generate_exam_report (6), autorización PDF (3B), CSRF/logging (3C/3D), company selector (6). U: el archivo ya tenía cambios antes de Phase 1; los checkpoints no conservaron ese patch. UNKNOWN: partición exacta entre delta del usuario y refactor/seguridad en este hunk compuesto; revisar versión integrada. |
| H17 | `@@ -699,104 +526,48 @@` | M: examsSelect: rate report (9), update_exam_report_state y coherencia (3B/6), preservación de report fields sin nueva regla (6). U: el archivo ya tenía cambios antes de Phase 1; los checkpoints no conservaron ese patch. UNKNOWN: partición exacta entre delta del usuario y refactor/seguridad en este hunk compuesto; revisar versión integrada. |
| H18 | `@@ -815,18 +586,17 @@` | M: examsSelect GET: autorización y selectors de examen/muestras (3B/6), eliminación de logs (3D). U: el archivo ya tenía cambios antes de Phase 1; los checkpoints no conservaron ese patch. UNKNOWN: partición exacta entre delta del usuario y refactor/seguridad en este hunk compuesto; revisar versión integrada. |
| H19 | `@@ -834,11 +604,11 @@` | M: Contexto de informe desde examen autorizado (3B/6), campos existentes preservados. U: el archivo ya tenía cambios antes de Phase 1; los checkpoints no conservaron ese patch. UNKNOWN: partición exacta entre delta del usuario y refactor/seguridad en este hunk compuesto; revisar versión integrada. |
| H20 | `@@ -847,42 +617,37 @@` | M: Propagación Http404 y errores neutros (3B/3D), eliminación csrf_exempt (3C), logs de saveExams/diagnóstico (3D). U: el archivo ya tenía cambios antes de Phase 1; los checkpoints no conservaron ese patch. UNKNOWN: ninguno funcional adicional identificable en este hunk; SAFE_HUNKS=M, sin atribuir el archivo completo. |
| H21 | `@@ -892,7 +657,6 @@` | M: Retirada print del nombre de PDF (3D). U: el archivo ya tenía cambios antes de Phase 1; los checkpoints no conservaron ese patch. UNKNOWN: ninguno funcional adicional identificable en este hunk; SAFE_HUNKS=M, sin atribuir el archivo completo. |
| H22 | `@@ -918,9 +682,12 @@` | M: abrir_pdf: login y get_exam_for_actor/404 (3B/6), eliminación de log (3D). U: el archivo ya tenía cambios antes de Phase 1; los checkpoints no conservaron ese patch. UNKNOWN: partición exacta entre delta del usuario y refactor/seguridad en este hunk compuesto; revisar versión integrada. |

### exam_core/settings.py

- SAFE_HUNKS: clasificación histórica; unidad actual aprobada = archivo completo, sin staging de hunks.
- USER_PREEXISTING_HUNKS: el diff del archivo precede Phase 1; candidatos y limitaciones indicados por hunk abajo.
- MODERNIZATION_HUNKS: porciones M indicadas abajo; no atribución de todo el archivo.
- UNKNOWN_HUNKS: incertidumbre histórica conservada; aprobación del snapshot completo recibida en Phase 12A.

| Hunk | Coordenadas HEAD → actual | Clasificación manual |
| --- | --- | --- |
| H01 | `@@ -13,20 +13,32 @@` | M: _required_env y eliminación del secreto inline (1C). U candidato: comentario DEBUG y hosts de desarrollo. UNKNOWN: atribución exacta de los valores/comentarios heredados; no usar estos hosts como valores de producción. |
| H02 | `@@ -42,16 +54,18 @@` | M: registro security_audit y RequestIdMiddleware (9). U candidato: comentario de channels en INSTALLED_APPS. UNKNOWN: procedencia exacta del comentario; Channels sigue instalado/usado por ASGI. |
| H03 | `@@ -94,8 +108,12 @@` | M: PostgreSQL-only y variables obligatorias sin valores (1/1C). U: transición local de configuración anterior a fases de seguridad. UNKNOWN: frontera de autoría del cambio de motor frente a externalización; conservar contrato PostgreSQL-only. |
| H04 | `@@ -122,9 +140,9 @@` | M: ninguna modificación de idioma/zona acreditada en los checkpoints. U candidato: LANGUAGE_CODE es y TIME_ZONE Etc/GMT-5. UNKNOWN: confirmar conservación de semántica temporal/idioma, sin modificarla aquí. |
| H05 | `@@ -154,3 +172,45 @@` | M: REST_FRAMEWORK (7), políticas rate/HMAC y proxy no confiado por defecto (9). U: ninguno identificable en este hunk. UNKNOWN: ninguno para este hunk; SAFE_HUNKS=M. |

### exam_core/urls.py

- SAFE_HUNKS: clasificación histórica; unidad actual aprobada = archivo completo, sin staging de hunks.
- USER_PREEXISTING_HUNKS: el diff del archivo precede Phase 1; candidatos y limitaciones indicados por hunk abajo.
- MODERNIZATION_HUNKS: porciones M indicadas abajo; no atribución de todo el archivo.
- UNKNOWN_HUNKS: incertidumbre histórica conservada; aprobación del snapshot completo recibida en Phase 12A.

| Hunk | Coordenadas HEAD → actual | Clasificación manual |
| --- | --- | --- |
| H01 | `@@ -15,23 +15,27 @@` | M: ruta media protegida/no static media (3C), API v1 (7), health live/ready (11). U: diff previo registrado; cambios de formato/condicional static sin snapshot previo. UNKNOWN: frontera exacta de la adaptación static/DEBUG y whitespace; no volver a publicar media. |

### patient/urls.py

- SAFE_HUNKS: clasificación histórica; unidad actual aprobada = archivo completo, sin staging de hunks.
- USER_PREEXISTING_HUNKS: el diff del archivo precede Phase 1; candidatos y limitaciones indicados por hunk abajo.
- MODERNIZATION_HUNKS: porciones M indicadas abajo; no atribución de todo el archivo.
- UNKNOWN_HUNKS: incertidumbre histórica conservada; aprobación del snapshot completo recibida en Phase 12A.

| Hunk | Coordenadas HEAD → actual | Clasificación manual |
| --- | --- | --- |
| H01 | `@@ -3,4 +3,5 @@` | M: el adaptador de búsqueda fue endurecido en su view (3B), no atribuible como nueva URL. U candidato: ruta search_patient_ajax documentada como existente antes de su endurecimiento. UNKNOWN: confirmar inclusión del único hunk preexistente; no inventar autoría de modernización. |

### patient/views.py

- SAFE_HUNKS: clasificación histórica; unidad actual aprobada = archivo completo, sin staging de hunks.
- USER_PREEXISTING_HUNKS: el diff del archivo precede Phase 1; candidatos y limitaciones indicados por hunk abajo.
- MODERNIZATION_HUNKS: porciones M indicadas abajo; no atribución de todo el archivo.
- UNKNOWN_HUNKS: incertidumbre histórica conservada; aprobación del snapshot completo recibida en Phase 12A.

| Hunk | Coordenadas HEAD → actual | Clasificación manual |
| --- | --- | --- |
| H01 | `@@ -11,6 +11,12 @@` | M: imports de selectors/services (6). U candidato: JsonResponse de la búsqueda preexistente. UNKNOWN: división exacta del bloque de imports anterior a Phase 1. |
| H02 | `@@ -31,21 +37,16 @@` | M: supresión de prints sensibles (3D). U: diff del archivo preexistente, sin delimitación guardada. UNKNOWN: atribución previa dentro de los borrados; no restaurar logs. |
| H03 | `@@ -106,28 +107,16 @@` | M: shim calculate_age, company_for_actor y patient_exams_for_actor (3B/6). U: búsqueda/paginación previa permanece en el adaptador. UNKNOWN: separación de los hunks anteriores a extracción; no separar por conjetura. |
| H04 | `@@ -135,58 +124,63 @@` | M: shims de creación/coherencia (6), búsqueda tenant-scoped (3B/6), errores neutros (3D). U candidato: estructura de search_patient_ajax y JSON birthday/full_name. UNKNOWN: delimitación de la búsqueda preexistente respecto de sus guardas y extracción. |

### requirements.txt

- SAFE_HUNKS: H01 completo, con runtime y lock asociados.
- USER_PREEXISTING_HUNKS: pins históricos sustituidos por el entrypoint aprobado en P4, no nuevos cambios de esta fase.
- MODERNIZATION_HUNKS: porciones M indicadas abajo; no atribución de todo el archivo.
- UNKNOWN_HUNKS: ninguno para el contenido actual del entrypoint.

| Hunk | Coordenadas HEAD → actual | Clasificación manual |
| --- | --- | --- |
| H01 | `@@ -1,52 +1 @@` | M: sustitución por -r requirements/runtime.txt documentada Phase 4; runtime/lock actualizado Phase 5. U: pins anteriores ya sustituidos por la modernización documentada; no reclamados como autoría Phase 12. UNKNOWN: ninguno en la composición actual; SAFE_HUNKS=todo H01, conservar runtime y lock juntos. |

### user/templates/home.html

- SAFE_HUNKS: clasificación histórica; unidad actual aprobada = archivo completo, sin staging de hunks.
- USER_PREEXISTING_HUNKS: el diff del archivo precede Phase 1; candidatos y limitaciones indicados por hunk abajo.
- MODERNIZATION_HUNKS: porciones M indicadas abajo; no atribución de todo el archivo.
- UNKNOWN_HUNKS: incertidumbre histórica conservada; aprobación del snapshot completo recibida en Phase 12A.

| Hunk | Coordenadas HEAD → actual | Clasificación manual |
| --- | --- | --- |
| H01 | `@@ -17,15 +17,16 @@` | M: no se acredita una nueva función de modernización en este hunk. U candidato: IDs de inputs identification/birthday/full_name. UNKNOWN: confirmar conservación junto al script de autocompletado. |
| H02 | `@@ -45,5 +46,55 @@` | M: la autorización se resuelve en backend, no en este script. U candidato: validación de fecha máxima y AJAX al endpoint de búsqueda. UNKNOWN: aprobar comportamiento heredado; no atribuir todo el bloque a seguridad. |


## Decisiones resueltas sobre los tres cambios exclusivamente preexistentes

| Path | Decisión de propietario | Estado comprobado |
| --- | --- | --- |
| `celery.py` | RC_INCLUDE_OWNER_APPROVED_DELETION; KEEP_DELETED=YES | Ausente; no restaurar |
| `patient/templates/list_patient.html` | RC_INCLUDE_OWNER_APPROVED_DELETION; KEEP_DELETED=YES | Ausente; no restaurar |
| `static/favicon.ico` | RC_INCLUDE_OWNER_APPROVED_BINARY; KEEP_CURRENT_BINARY=YES | SHA-256 `71c6e9b371e9e52c443208d398db2472569b34a2a6397eac01d405219c7889e8` |

## Contenido heredado sin cambios

Estos 96 paths rastreados sin diff son el conjunto de base que
permanecería, además de los cambios aceptados. No necesitan staging. Se listan
para que el futuro árbol no dependa de una inclusión implícita de todo HEAD.
No equivalen a una auditoría nueva de todo código/vendor legacy; pip/npm audit
cubren sus distribuciones/manifiestos, no automáticamente cada activo vendorizado.

```text
company/__init__.py
company/admin.py
company/apps.py
company/forms.py
company/migrations/0001_initial.py
company/migrations/0002_alter_membership_create_by_and_more.py
company/migrations/0003_alter_membership_name.py
company/migrations/0004_alter_membership_create_by_and_more.py
company/migrations/0005_alter_company_logo.py
company/migrations/0006_alter_company_logo.py
company/migrations/0007_alter_company_logo.py
company/migrations/0008_alter_company_logo.py
company/migrations/0009_alter_company_logo.py
company/migrations/0010_alter_company_logo.py
company/migrations/0011_remove_company_logo_company_url.py
company/migrations/0012_rename_url_company_logo.py
company/migrations/0013_alter_company_logo.py
company/migrations/0014_alter_company_logo.py
company/migrations/0015_alter_company_logo.py
company/migrations/0016_alter_company_logo.py
company/migrations/0017_alter_company_logo.py
company/migrations/0018_alter_company_logo.py
company/migrations/0019_country.py
company/migrations/0020_province.py
company/migrations/0021_city.py
company/migrations/0022_city_provincie.py
company/migrations/0023_city_country.py
company/migrations/0024_alter_city_country_alter_city_provincie_and_more.py
company/migrations/0025_rename_provincie_city_province_alter_country_name.py
company/migrations/0026_company_city_company_country_company_province_and_more.py
company/migrations/__init__.py
company/models.py
company/templates/company_edit.html
company/templates/exams/list_exams.html
company/templates/listUsers.html
company/tests.py
exam/__init__.py
exam/admin.py
exam/apps.py
exam/forms.py
exam/migrations/0001_initial.py
exam/migrations/0002_alter_typeexam_create_by_alter_typeexam_update_by.py
exam/migrations/__init__.py
exam/models.py
exam/routing.py
exam/static/image/cargando.gif
exam/static/image/cargandoplus.gif
exam/static/image/colornegro.jpg
exam/static/sounds/camara_5.mp3
exam/templates/reports/examsSelect.html
exam/templates/stream/detailExams.html
exam/templates/stream/videoStream.html
exam/templates/type_exam/list_type_exam.html
exam/templates/type_exam/type_exam.html
exam/templates/type_exam/type_exam_edit.html
exam/tests.py
exam_core/__init__.py
exam_core/wsgi.py
manage.py
patient/__init__.py
patient/admin.py
patient/apps.py
patient/forms.py
patient/migrations/0001_initial.py
patient/migrations/0002_patient_alter_patientexam_options_and_more.py
patient/migrations/0003_remove_patient_date_exam.py
patient/migrations/0004_patientexam_company.py
patient/migrations/0005_alter_patientexam_exam_url.py
patient/migrations/0006_remove_patientexam_date_time_exam_and_more.py
patient/migrations/0007_examsample_delete_patientexamsample.py
patient/migrations/0008_examsample_name.py
patient/migrations/0009_examsample_company.py
patient/migrations/0010_examsample_select.py
patient/migrations/0011_examsample_diagnostic.py
patient/migrations/0012_alter_examsample_sample_url.py
patient/migrations/0013_alter_examsample_diagnostic.py
patient/migrations/0014_patientexam_diagnostic_general.py
patient/migrations/0015_alter_patient_identification.py
patient/migrations/__init__.py
patient/models.py
patient/tests.py
static/image/cargandoplus.gif
static/image/colornegro.jpg
static/sounds/camara_5.mp3
user/__init__.py
user/admin.py
user/apps.py
user/forms.py
user/migrations/__init__.py
user/models.py
user/static/favicon.ico
user/static/images/colornegro.jpg
user/static/js/libs/jquery/2.1.1/jquery.min.js
user/templates/signin.html
user/tests.py
user/urls.py
```


## RELEASE_CANDIDATE_INDEX_REMOVE: allowlist exacta, no ejecutada

INDEX_REMOVE_ALLOWLIST=VALID; INDEX_ONLY_REMOVAL_APPROVED=YES (para el futuro).
Coinciden las 114 entradas con la lista Phase 12 autorizada por el propietario.
No contiene fuente .py, migraciones fuente, requirements, frontend, scripts ni docs.
91 cachés/metadata + SQLite + 22 media. No basta ignorarlas: 72 no aparecen en el
diff y permanecerían en HEAD si no se retiraran del futuro índice.

La ejecución de esta lista requiere APPROVE_RC_STAGING_AND_INDEX_CLEANUP.
No borrar ni mover archivos locales; no restaurar las 16 medias ya ausentes.
SQLite sigue siendo fuente legacy local de solo lectura, SAFE_TO_REMOVE_SQLITE=NO.
Retirar del índice NO remedia blobs históricos ni autoriza rotación/rewrite.

| Path / identificador privado | Clase | Acción futura |
| --- | --- | --- |
| `.DS_Store` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/.DS_Store` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/__pycache__/__init__.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/__pycache__/admin.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/__pycache__/apps.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/__pycache__/forms.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/__pycache__/models.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/__pycache__/urls.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/__pycache__/views.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/migrations/__pycache__/0001_initial.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/migrations/__pycache__/0002_alter_membership_create_by_and_more.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/migrations/__pycache__/0003_alter_membership_name.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/migrations/__pycache__/0004_alter_membership_create_by_and_more.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/migrations/__pycache__/0005_alter_company_logo.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/migrations/__pycache__/0006_alter_company_logo.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/migrations/__pycache__/0007_alter_company_logo.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/migrations/__pycache__/0008_alter_company_logo.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/migrations/__pycache__/0009_alter_company_logo.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/migrations/__pycache__/0010_alter_company_logo.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/migrations/__pycache__/0011_remove_company_logo_company_url.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/migrations/__pycache__/0012_rename_url_company_logo.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/migrations/__pycache__/0013_alter_company_logo.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/migrations/__pycache__/0014_alter_company_logo.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/migrations/__pycache__/0015_alter_company_logo.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/migrations/__pycache__/0016_alter_company_logo.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/migrations/__pycache__/0017_alter_company_logo.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/migrations/__pycache__/0018_alter_company_logo.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/migrations/__pycache__/0019_country.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/migrations/__pycache__/0020_province.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/migrations/__pycache__/0021_city.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/migrations/__pycache__/0022_city_provincie.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/migrations/__pycache__/0023_city_country.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/migrations/__pycache__/0024_alter_city_country_alter_city_provincie_and_more.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/migrations/__pycache__/0025_rename_provincie_city_province_alter_country_name.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/migrations/__pycache__/0026_company_city_company_country_company_province_and_more.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/migrations/__pycache__/__init__.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `company/templates/.DS_Store` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `db.sqlite3` | SQLITE_LEGACY | INDEX_ONLY_REMOVE |
| `exam/.DS_Store` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `exam/__pycache__/__init__.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `exam/__pycache__/admin.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `exam/__pycache__/apps.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `exam/__pycache__/consumers.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `exam/__pycache__/forms.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `exam/__pycache__/models.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `exam/__pycache__/routing.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `exam/__pycache__/urls.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `exam/__pycache__/views.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `exam/migrations/__pycache__/0001_initial.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `exam/migrations/__pycache__/0002_alter_typeexam_create_by_alter_typeexam_update_by.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `exam/migrations/__pycache__/__init__.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `exam/static/.DS_Store` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `exam/templates/.DS_Store` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `exam_core/__pycache__/__init__.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `exam_core/__pycache__/asgi.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `exam_core/__pycache__/settings.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `exam_core/__pycache__/urls.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `exam_core/__pycache__/wsgi.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `media/[REDACTED_TRACKED_0001]` | CLINICAL_MEDIA | INDEX_ONLY_REMOVE |
| `media/[REDACTED_TRACKED_0002]` | CLINICAL_MEDIA | INDEX_ONLY_REMOVE |
| `media/[REDACTED_TRACKED_0003]` | CLINICAL_MEDIA | INDEX_ONLY_REMOVE |
| `media/[REDACTED_TRACKED_0004]` | CLINICAL_MEDIA | INDEX_ONLY_REMOVE |
| `media/[REDACTED_TRACKED_0005]` | CLINICAL_MEDIA | INDEX_ONLY_REMOVE |
| `media/[REDACTED_TRACKED_0006]` | CLINICAL_MEDIA | INDEX_ONLY_REMOVE |
| `media/[REDACTED_TRACKED_0007]` | CLINICAL_MEDIA | INDEX_ONLY_REMOVE |
| `media/[REDACTED_TRACKED_0008]` | CLINICAL_MEDIA | INDEX_ONLY_REMOVE |
| `media/[REDACTED_TRACKED_0009]` | CLINICAL_MEDIA | INDEX_ONLY_REMOVE |
| `media/[REDACTED_TRACKED_0010]` | CLINICAL_MEDIA | INDEX_ONLY_REMOVE |
| `media/[REDACTED_TRACKED_0011]` | CLINICAL_MEDIA | INDEX_ONLY_REMOVE |
| `media/[REDACTED_TRACKED_0012]` | CLINICAL_MEDIA | INDEX_ONLY_REMOVE |
| `media/[REDACTED_TRACKED_0013]` | CLINICAL_MEDIA | INDEX_ONLY_REMOVE |
| `media/[REDACTED_TRACKED_0014]` | CLINICAL_MEDIA | INDEX_ONLY_REMOVE |
| `media/[REDACTED_TRACKED_0015]` | CLINICAL_MEDIA | INDEX_ONLY_REMOVE |
| `media/[REDACTED_TRACKED_0016]` | CLINICAL_MEDIA | INDEX_ONLY_REMOVE |
| `media/[REDACTED_TRACKED_0017]` | CLINICAL_MEDIA | INDEX_ONLY_REMOVE |
| `media/[REDACTED_TRACKED_0018]` | CLINICAL_MEDIA | INDEX_ONLY_REMOVE |
| `media/[REDACTED_TRACKED_0019]` | CLINICAL_MEDIA | INDEX_ONLY_REMOVE |
| `media/[REDACTED_TRACKED_0020]` | CLINICAL_MEDIA | INDEX_ONLY_REMOVE |
| `media/[REDACTED_TRACKED_0021]` | CLINICAL_MEDIA | INDEX_ONLY_REMOVE |
| `media/[REDACTED_TRACKED_0022]` | CLINICAL_MEDIA | INDEX_ONLY_REMOVE |
| `patient/.DS_Store` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `patient/__pycache__/__init__.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `patient/__pycache__/admin.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `patient/__pycache__/apps.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `patient/__pycache__/models.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `patient/__pycache__/urls.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `patient/__pycache__/views.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `patient/migrations/__pycache__/0001_initial.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `patient/migrations/__pycache__/0002_patient_alter_patientexam_options_and_more.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `patient/migrations/__pycache__/0003_remove_patient_date_exam.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `patient/migrations/__pycache__/0004_patientexam_company.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `patient/migrations/__pycache__/0005_alter_patientexam_exam_url.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `patient/migrations/__pycache__/0006_remove_patientexam_date_time_exam_and_more.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `patient/migrations/__pycache__/0007_examsample_delete_patientexamsample.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `patient/migrations/__pycache__/0008_examsample_name.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `patient/migrations/__pycache__/0009_examsample_company.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `patient/migrations/__pycache__/0010_examsample_select.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `patient/migrations/__pycache__/0011_examsample_diagnostic.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `patient/migrations/__pycache__/0012_alter_examsample_sample_url.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `patient/migrations/__pycache__/0013_alter_examsample_diagnostic.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `patient/migrations/__pycache__/0014_patientexam_diagnostic_general.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `patient/migrations/__pycache__/0015_alter_patient_identification.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `patient/migrations/__pycache__/__init__.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `static/.DS_Store` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `user/.DS_Store` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `user/__pycache__/__init__.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `user/__pycache__/admin.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `user/__pycache__/apps.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `user/__pycache__/forms.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `user/__pycache__/models.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `user/__pycache__/urls.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `user/__pycache__/views.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `user/migrations/__pycache__/__init__.cpython-311.pyc` | CACHE_METADATA | INDEX_ONLY_REMOVE |
| `user/static/.DS_Store` | CACHE_METADATA | INDEX_ONLY_REMOVE |

El conjunto real de media se resuelve privadamente mediante git ls-files -z -- media;
orden Unicode, UTF-8, separador NUL y NUL final. Su SHA-256 de paths es
`e45305e31ec62c323a0800a59e6c2c1df809ea6cc0bc85728828e40c1736d257` (22 entradas). El conjunto completo de
114 paths, con idéntica serialización ordenada, tiene SHA-256
`71610b0ea6a4129cae83940f9477d289418588949f44fde9af5b4e514eadf4ae`. Antes de ejecutar se exigen ambos hashes y
conteos, además de comparar la lista no clínica. No se publican los nombres reales.
Esto congela el conjunto exacto sin exponer filenames clínicos; no es hash de su contenido.

## .gitignore: revisión estática Phase 12A

LOCAL_SENSITIVE_RULES=PASS para la topología actual del proyecto.
REQUIRED_SOURCE_NOT_IGNORED=PASS: 607 archivos actuales + 13 probes de fuente,
ninguno ignorado; el nuevo documento 04 se valida también al cierre. Veinticuatro
probes de artefactos locales/sensibles se ignoran correctamente. Se usó
`git check-ignore --no-index --stdin -z`, incluyendo archivos ya rastreados;
los probes son nombres en memoria, no archivos creados.

- .env/.env.*, venv/.venv/.venv-*, pyc/__pycache__, .DS_Store, SQLite, media,
  frontend/node_modules, frontend/dist, coverage, .pytest_cache y seis formas
  de claves/certificados quedaron excluidos.
- .env.example queda explícitamente permitido; *.py fuente, requirements,
  frontend/src y package/lock, deploy, scripts, tests y docs siguen visibles.
- La regla 7 `migrations/*` está anclada a un directorio migrations en la raíz
  de esta .gitignore: NO ignora company/migrations, exam/migrations,
  patient/migrations, security_audit/migrations ni new_app/migrations.
  No existe fuente requerida de este proyecto en root migrations/. No se elimina
  ni cambia la regla aprobada; una nueva topología de fuentes requiere revisar de nuevo.
- Las reglas Node son explícitas para frontend/node_modules, no una promesa de
  protección de cualquier futuro directorio Node fuera de frontend. La denylist
  del árbol final rechaza node_modules a cualquier profundidad independientemente
  de .gitignore. No usar staging por directorios ni inclusiones implícitas.

## RELEASE_CANDIDATE_EXCLUDE: política y captura histórica de ignorados

El inventario de ignorados es suplementario al Git diff, no se suma al inventario de cambios actual.
En Phase 12 se recorrieron 120483 archivos ignorados y todos encajan en las siguientes reglas;
los conteos son de la captura local y pueden variar con cachés de las pruebas.

| Clase | Conteo observado | Exclusión |
| --- | ---: | --- |
| coverage | 1 | DO_NOT_VERSION |
| pytest cache | 6 | DO_NOT_VERSION |
| virtual environments | 109427 | DO_NOT_VERSION |
| Python bytecode | 366 | DO_NOT_VERSION |
| OS metadata | 1 | DO_NOT_VERSION |
| frontend/dist | 3 | DO_NOT_VERSION |
| node_modules | 10198 | DO_NOT_VERSION |
| private clinical media | 481 | DO_NOT_VERSION |

Exclusiones de política, presentes o futuras: .venv*/venv/env, node_modules,
frontend/dist y todo dist/build, coverage/.coverage/htmlcov, caches de Python,
pytest/Vite/herramientas, .DS_Store, temporales y evidencia en /tmp,
test_diagnosys* y dumps/backups, db.sqlite3 y todo *.sqlite/*.sqlite3/*.db,
media real/PDFs/imágenes clínicas, credenciales/passwords/tokens, claves privadas
y certificados (*.pem/*.key/*.p12/*.pfx/*.crt/*.cer), .env/.env.* locales
(excepción exacta .env.example con placeholders no secretos), mapas de reemplazo
y clones/backups externos sensibles. No introducir valores de infraestructura.


## Próxima acción

APPROVE_RC_STAGING_AND_INDEX_CLEANUP, sobre las listas exactas anteriores.
El plan 02 prueba posteriormente el árbol del índice, no solo el worktree.
Commit integrado recomendado: Freeze reviewed DiagnoSys modernization release candidate.
RELEASE_COMMIT=NOT_YET_AUTHORIZED; tags/push/rotación/rewrite/DNS/TLS/deploy no autorizados.
