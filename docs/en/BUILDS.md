[繁體中文](../BUILDS.md) · **English**　/　[Project home](README.md) · [Changelog](CHANGELOG.md)

# Build archive and source recovery

This index covers HTC M8 builds only. Each row links to the source revision used for that run. A successful build produced an artifact. See the [changelog](CHANGELOG.md) for results from the phone.

## Retrieve an older version

1. Find the version in the table and open its commit. If the version has several builds, match the run ID as well.
2. Select **Browse files** on the commit page to see the complete source at that revision. With a local Git clone, you can also create a detached worktree without changing your development branch.
3. Compare the SHA-256 against the original downloaded ZIP. Rebuilding or recompressing the package can change the hash. Actions artifacts expire. The commit links remain available for runs without a downloadable artifact.

This example creates a separate local directory for the V2.5 source as it stood before the project homepage redesign.

```bash
git clone https://github.com/AsungLee/HTC-M8-UEFi.git M8-history &&
git -C M8-history worktree add --detach ../M8-v250 76b9bdee48ad2fc5bca9caa1535a8a8bb81c5713
```

## What the backup covers

The [backup branch](https://github.com/AsungLee/HTC-M8-UEFi/tree/backup/v0.0.1-through-v2.5.0-dev) stays at V2.5. That snapshot covers 48 project changes and 40 M8 build runs. Of those runs, 33 succeeded, 6 failed, and 1 was canceled. V0.2.1 shipped with V0.2.2. V0.3.0 had no successful build. V1.7.0 had two successful builds.

Maintainers can run [M8 source backup](https://github.com/AsungLee/HTC-M8-UEFi/actions/workflows/m8-source-backup.yml) to archive the Git history. The workflow restores the archive in a clean directory, checks the commit, and runs `git fsck --full` before making it available. Keep build artifacts and external operating system images separately.

## Build results

Runs for the same version appear newest first. A dash means there is no ZIP checksum for that run.

| Version | Commit | Run ID | Result | Original ZIP SHA-256 |
|---|---|---:|---|---|
| V3.8.0-dev | [590e9340](https://github.com/AsungLee/HTC-M8-UEFi/commit/590e9340447a3a3e8afd0dfa9dfec09a7f0e3925) | 53243809505 | Success | <details><summary>Show hash</summary><code>79d24243d49ab312c621403560160ab1a8416d7a1a01d4b60430ba069af622b2</code></details> |
| V3.7.0-dev | [3332c5a4](https://github.com/AsungLee/HTC-M8-UEFi/commit/3332c5a4de406a1d7dfadbf77520f03a0231149b) | 53241825478 | Success | <details><summary>Show hash</summary><code>70ef1f9990aabd5000907a930f0b717740bac90b516cc0b5a3f8d931edc938ee</code></details> |
| V3.6.0-dev | [d96cebf8](https://github.com/AsungLee/HTC-M8-UEFi/commit/d96cebf800b32e081f4073e82c6796965f3fe520) | 53168443089 | Success | <details><summary>Show hash</summary><code>89b24b21460d640af78bea84baa214c033bd1bdf4f6cd77e2d695105321fbfef</code></details> |
| V3.5.0-dev | [08246d35](https://github.com/AsungLee/HTC-M8-UEFi/commit/08246d357ba3154855c2ab254aa1cc5d870d3e8b) | 53167150415 | Success | <details><summary>Show hash</summary><code>b738f042198c44797beec73209e0cf93d05fff779b653fecc8c1dc5a3a8e373f</code></details> |
| V3.4.0-dev | [ef668146](https://github.com/AsungLee/HTC-M8-UEFi/commit/ef6681465b34007528c1e55c00cd07e594965baf) | 53166371695 | Success | <details><summary>Show hash</summary><code>c6d1d58b32dcb0208cb6a5f0da7f7cb832e7e31ac36fa038080132a501ebfe25</code></details> |
| V3.3.0-dev | [deaa8996](https://github.com/AsungLee/HTC-M8-UEFi/commit/deaa8996ce6818bedc638cfa4fda5a1378b2fcf0) | 53165098316 | Success | <details><summary>Show hash</summary><code>3917f6102a6abc480d27ca194189d28d6521e39b22da9d563c85396c9e2ea8ba</code></details> |
| V3.2.0-dev | [66f274b6](https://github.com/AsungLee/HTC-M8-UEFi/commit/66f274b60a86d10eacfeaa0a572eb02d42010e56) | 53164384193 | Success | <details><summary>Show hash</summary><code>f4ae0373dfbd8a425a260ad23b0baa6dae036970658ed3914ee7c0277630922c</code></details> |
| V3.1.0-dev | [47491369](https://github.com/AsungLee/HTC-M8-UEFi/commit/474913690d8413138d723673663decb6e876d173) | 53162925117 | Success | <details><summary>Show hash</summary><code>ddf4937287959aef8c67156f74a270fdbc58e8a0c34b45c84517b7c6ebc3fe96</code></details> |
| V3.0.0-dev | [cc00ee97](https://github.com/AsungLee/HTC-M8-UEFi/commit/cc00ee97ac08ff005546e4e392c69999f36f65ba) | 53152444867 | Success | <details><summary>Show hash</summary><code>bf0628e89a97e9a642ad66f7e9f173e9e9c1642060e97adc8076a29e5a4b7e2b</code></details> |
| V2.9.0-dev | [7f47d848](https://github.com/AsungLee/HTC-M8-UEFi/commit/7f47d84895c9e90c171585ea02c468ee534e966e) | 53150756007 | Success | <details><summary>Show hash</summary><code>07d321409eca63f711d62253887c31ac573fe0d8ff98a048bf4f26b9a3d4e5a4</code></details> |
| V2.8.0-dev | [d78bf2fb](https://github.com/AsungLee/HTC-M8-UEFi/commit/d78bf2fbd4d0aa204ea23e601408cd2bb2899362) | 53150084264 | Success | <details><summary>Show hash</summary><code>afcdab7ee6c6db91fee220035032d6e994226f151b83ec3503cb8d5359af2377</code></details> |
| V2.7.0-dev | [07940751](https://github.com/AsungLee/HTC-M8-UEFi/commit/07940751ef668e160925596b73f080e11bf3ed70) | 53148782937 | Success | <details><summary>Show hash</summary><code>a7ecd0da6a26889371dc5aecc2b48f3af536fb39b3136bb67fc0a57d4ed631e3</code></details> |
| V2.7.0-dev | [07940751](https://github.com/AsungLee/HTC-M8-UEFi/commit/07940751ef668e160925596b73f080e11bf3ed70) | 53148477923 | Success | <details><summary>Show hash</summary><code>9ec1f1afd66fcdb9871b3355768c1f14ecbce9f4464dc6313036cdb53e63e6b9</code></details> |
| V2.6.0-dev | [79af35c2](https://github.com/AsungLee/HTC-M8-UEFi/commit/79af35c2997a746ecd5cef4ce0f6afe95d43d5ef) | 52961669989 | Success | <details><summary>Show hash</summary><code>1492c87f7d758841f64a77e3061735dca20f24473d6b4b7c2557f35b8554dde3</code></details> |
| V2.6.0-dev | [398b028c](https://github.com/AsungLee/HTC-M8-UEFi/commit/398b028c357450c1794df739896ee76685e8a6e2) | 52961376825 | Failed | — |
| V2.6.0-dev | [86b77102](https://github.com/AsungLee/HTC-M8-UEFi/commit/86b77102a8f965634b17996116c6123521934e8f) | 52920701843 | Success | <details><summary>Show hash</summary><code>2a84ed9e6adf902d5167ba2e34f9d997e7d3d2a9166de4f3ae5008faeac74e47</code></details> |
| V2.5.0-dev | [76b9bdee](https://github.com/AsungLee/HTC-M8-UEFi/commit/76b9bdee48ad2fc5bca9caa1535a8a8bb81c5713) | 52791974233 | Success | <details><summary>Show hash</summary><code>0e07609049b721059ae65adec4c469781cb1d079f6c044584d357367d79eb212</code></details> |
| V2.4.0-dev | [6398e966](https://github.com/AsungLee/HTC-M8-UEFi/commit/6398e96627efa0882dfcdd3abbbc000744ab9868) | 52773742436 | Success | <details><summary>Show hash</summary><code>64cee5d4fcc6f7359060c996f973b665a5950af34cee0fe970470d7232a11758</code></details> |
| V2.3.0-dev | [3046566c](https://github.com/AsungLee/HTC-M8-UEFi/commit/3046566c501907c1527281ff7c3e822d68be00b4) | 52772952784 | Success | <details><summary>Show hash</summary><code>f6d2218eb5c31f70b56fd1ec039ad705eb074c7b33ce0f01f6a8eaf771f7d8ed</code></details> |
| V2.2.0-dev | [5f7038d1](https://github.com/AsungLee/HTC-M8-UEFi/commit/5f7038d1112293eeb12e5dbeaa0b9fd2c1914af1) | 52771616250 | Success | <details><summary>Show hash</summary><code>38dbf0681f6610a8b7ecf613a2f1986d45173336ae14f6e7e88e370219350375</code></details> |
| V2.1.0-dev | [540f62e1](https://github.com/AsungLee/HTC-M8-UEFi/commit/540f62e10cb6ca8ca0674735802acf1c45ae5b39) | 52770744507 | Success | <details><summary>Show hash</summary><code>14dca792db9f7106d690ecc77ff44962274f014717b1fb7bc7aadbf201e7fccf</code></details> |
| V2.0.0-dev | [011a02f5](https://github.com/AsungLee/HTC-M8-UEFi/commit/011a02f5b9ede7463a2ea935376d143a3cb64485) | 52769419725 | Success | <details><summary>Show hash</summary><code>db142305d314db3fd81b78c147df374d92d86e8ee34c591a0e0f684dbe9d68ae</code></details> |
| V1.9.0-dev | [aeded1a3](https://github.com/AsungLee/HTC-M8-UEFi/commit/aeded1a3e8ee8c8630f93f8602febbbc5467c97b) | 52743675145 | Success | <details><summary>Show hash</summary><code>a8f9444af45e562fa8e8050dcadc559086200e85d213a3ed7fa7dd112ff88c33</code></details> |
| V1.8.0-dev | [6a76757d](https://github.com/AsungLee/HTC-M8-UEFi/commit/6a76757dacf9899a334b73325c2406368fe340b2) | 52740825278 | Success | <details><summary>Show hash</summary><code>0a2cfc1361e9d30ce413054a2909f4a16429ed65c64705e4442b17941799d789</code></details> |
| V1.7.0-dev | [54b5778d](https://github.com/AsungLee/HTC-M8-UEFi/commit/54b5778de19cc75cf001778c4f26790591e58e26) | 52738395925 | Success | <details><summary>Show hash</summary><code>a9e3e41378394f2e93a8970579627a6899f719d255638a93833adf964e5423dc</code></details> |
| V1.7.0-dev | [6ac24d3e](https://github.com/AsungLee/HTC-M8-UEFi/commit/6ac24d3e731b942e6f40b97424c62a2d8b29e5f0) | 52738239064 | Success | <details><summary>Show hash</summary><code>b19e3342c6699a74f571fa112750bbb1b7859b8414c7f0693ef1f5e58b8d120b</code></details> |
| V1.6.0-dev | [4907feb0](https://github.com/AsungLee/HTC-M8-UEFi/commit/4907feb0375ee80e33a16aeb0d1b047f79d9e0c0) | 52674593717 | Success | <details><summary>Show hash</summary><code>9df1fa315772565d70eb57a485769f5f4891a5e610f613c527aae128a43a795a</code></details> |
| V1.5.2-dev | [65ba6c34](https://github.com/AsungLee/HTC-M8-UEFi/commit/65ba6c346d86524e6502488e22b34764c81353f4) | 52673744184 | Success | <details><summary>Show hash</summary><code>491fb1d447d79d14855e40fac48e3baa8fd6e953c4f10bacb12cfe550ba49176</code></details> |
| V1.5.1-dev | [eb2a28a7](https://github.com/AsungLee/HTC-M8-UEFi/commit/eb2a28a702d1dc27e4f3b97def3d4716083b0994) | 52672971177 | Success | <details><summary>Show hash</summary><code>b36666ce0e8dfb5e70d425dbb79ae9b656afdbd5dc10ebb1fa5a73c27cf13161</code></details> |
| V1.5.0-dev | [80dd24ce](https://github.com/AsungLee/HTC-M8-UEFi/commit/80dd24ce9a56764423cee664a3b7a040b5af2041) | 52672117203 | Success | <details><summary>Show hash</summary><code>d1d54f2cf5458ad6689af001e58f1b09ebcf70ffd5c6f5f1db56dc8288a21d22</code></details> |
| V1.4.0-dev | [e8efb623](https://github.com/AsungLee/HTC-M8-UEFi/commit/e8efb6236044a25abc44da6d4e441158c3206f01) | 52671151697 | Success | <details><summary>Show hash</summary><code>26a8aadca795b4a1b6a1320c9974bb834e6a1517b455a5a12d4fa39d9119de18</code></details> |
| V1.4.0-dev | [333ab50f](https://github.com/AsungLee/HTC-M8-UEFi/commit/333ab50f5f948d4bc6098f12c134f59477624c0e) | 52670911403 | Failed | — |
| V1.3.0-dev | [f8501e9c](https://github.com/AsungLee/HTC-M8-UEFi/commit/f8501e9cf09a115c9ff4de5fb7e0d6e3b6ae4762) | 52669797091 | Success | <details><summary>Show hash</summary><code>c93db6b7696077588726f5b16b3eff2ad04e7d57a413120e0fd3b6ff1414c540</code></details> |
| V1.2.0-dev | [f9f84748](https://github.com/AsungLee/HTC-M8-UEFi/commit/f9f84748f2c8e9cfd4a51bf6556d6c874c32cadf) | 52668543609 | Success | <details><summary>Show hash</summary><code>857d7af1a96badc1f286dad7ecfb68e22aa455a89b86aea008270741abe9b19d</code></details> |
| V1.2.0-dev | [9a9807c3](https://github.com/AsungLee/HTC-M8-UEFi/commit/9a9807c35dda6999f24f131428574d6e4bb3dfd3) | 52668278826 | Failed | — |
| V1.1.1-dev | [2c85ef1d](https://github.com/AsungLee/HTC-M8-UEFi/commit/2c85ef1d12a499f1da7c2135d38a9bb13a1085bf) | 52581685936 | Success | <details><summary>Show hash</summary><code>686048f080ee9aa6c6432ccc6867dfb0b61ef912fb086b159cff592b5988631b</code></details> |
| V1.1.0-dev | [0428aaa5](https://github.com/AsungLee/HTC-M8-UEFi/commit/0428aaa5d144f5a785c7eb2d1ea08a6f53d55e38) | 52580650157 | Success | <details><summary>Show hash</summary><code>924e9759098c6af50f4cc3e8a25f14a9c1a829be9c67876eb2cfe9f4ecb08545</code></details> |
| V1.0.1-dev | [abf7ba66](https://github.com/AsungLee/HTC-M8-UEFi/commit/abf7ba664b67b54f49885ba440cc20854f8c3eaa) | 52579390647 | Success | <details><summary>Show hash</summary><code>b4849f9cca1f16adac698dcf23309edf0305ca06e8d46395a343d69336295dcb</code></details> |
| V1.0.0-dev | [c684f6af](https://github.com/AsungLee/HTC-M8-UEFi/commit/c684f6af4788ef45453fb227705c93e61d028425) | 52578234764 | Success | <details><summary>Show hash</summary><code>208d1f4282513396d2ce5d478cac1ed99782e21e63d5af0be75c00ab138548e7</code></details> |
| V0.3.5 | [e98ae3dd](https://github.com/AsungLee/HTC-M8-UEFi/commit/e98ae3dd0b3f4cfd21db0ecb5c3e194c16b6a0e7) | 52573965868 | Success | <details><summary>Show hash</summary><code>f32d5847a6eaad37746d4f638820a2b28309b15eeb150e52c207a1cb3cddbc92</code></details> |
| V0.3.5 | [be2ea00d](https://github.com/AsungLee/HTC-M8-UEFi/commit/be2ea00d3d8bd2e33d3430f52502dc50fb24ffe7) | 52573361141 | Failed | — |
| V0.3.1 | [40ac9fa4](https://github.com/AsungLee/HTC-M8-UEFi/commit/40ac9fa48029a9e4d63c8610f1ae839292e2ed0a) | 52564092239 | Success | <details><summary>Show hash</summary><code>7f29c91f3720490fcc6ef851300e0dd0b19851f730f620506fa98ccc291d1cf5</code></details> |
| V0.3.0 | [93c90e9c](https://github.com/AsungLee/HTC-M8-UEFi/commit/93c90e9c1a73774f47d162ef00a3a84de9414859) | 52563661247 | Canceled | — |
| V0.3.0 | [93c90e9c](https://github.com/AsungLee/HTC-M8-UEFi/commit/93c90e9c1a73774f47d162ef00a3a84de9414859) | 52563642977 | Failed | — |
| V0.2.2 | [2310a6da](https://github.com/AsungLee/HTC-M8-UEFi/commit/2310a6da1d6b96f88b2439edeb90f541d8088d2e) | 52562626657 | Success | <details><summary>Show hash</summary><code>d1647bfe532430ce27b68b00fdd4b926800a745737a68c3ec2282817b0c1c9ee</code></details> |
| V0.2.0 | [deefd95f](https://github.com/AsungLee/HTC-M8-UEFi/commit/deefd95f76c3d2ddea0682becec208167b6f1b14) | 52561942941 | Success | <details><summary>Show hash</summary><code>adbf8145a36a179822413153c1d97323d6574be07f3900c4208a8970543c98e0</code></details> |
| V0.1.2 | [0408e963](https://github.com/AsungLee/HTC-M8-UEFi/commit/0408e963ec638594b5095bda112a531ce7a63aae) | 52561187662 | Success | <details><summary>Show hash</summary><code>f1a123843986d783c6178d325bf164bf71bba1008531ea6a9e8f511b983d17cf</code></details> |
| V0.1.1 | [9151d59e](https://github.com/AsungLee/HTC-M8-UEFi/commit/9151d59e6a7a72b0555be3be882adddf8aeadacf) | 52560387709 | Success | <details><summary>Show hash</summary><code>d4592c956ada702a635a97f9151fb7997e7059066d7842594046aefd0bdea32f</code></details> |
| V0.1.0 | [d0624740](https://github.com/AsungLee/HTC-M8-UEFi/commit/d0624740b391ad89c892709a628f56877fd3e43b) | 52559509158 | Success | <details><summary>Show hash</summary><code>6e075a701252b58baf9b9a8f15b36f293a7cc875ba795b66051c75e8bc8dbf5f</code></details> |
| V0.0.5 | [37fb275e](https://github.com/AsungLee/HTC-M8-UEFi/commit/37fb275e92767b197133922c68c3e86e803ead7f) | 52556344432 | Success | <details><summary>Show hash</summary><code>445c0b2d4d1785074b436cc8684670ae72925626780422ee7adcd8d8f154587f</code></details> |
| V0.0.4 | [2fd49aba](https://github.com/AsungLee/HTC-M8-UEFi/commit/2fd49aba31400311c4dcb59a9a1f8109a110f966) | 52552787895 | Success | <details><summary>Show hash</summary><code>0f9d220baedce731d58bb65b5885cb98d11e2e9cfa17aa46a942b149bee9dbdb</code></details> |
| V0.0.3 | [8ea2dcfd](https://github.com/AsungLee/HTC-M8-UEFi/commit/8ea2dcfd239df632fffdbd4a35d04b8a718d157e) | 52551491391 | Success | <details><summary>Show hash</summary><code>6d85514a03dcc7ac037dd94d918c1067f14bcfb5d7bdf1d49eceaf40e6086f98</code></details> |
| V0.0.2 | [14a09b06](https://github.com/AsungLee/HTC-M8-UEFi/commit/14a09b06638413dcb97a433e3489bd0b13b393b6) | 52549595869 | Success | <details><summary>Show hash</summary><code>ff06a1540d369fcf09e02d7d26ae571c1463f6cf4294a26cfc7460dde9c54e64</code></details> |
| V0.0.1 | [266b8fed](https://github.com/AsungLee/HTC-M8-UEFi/commit/266b8fed92b8cc1115fc72ebf50ba6ce4cc9c624) | 52546613156 | Success | <details><summary>Show hash</summary><code>9cfbdd727f8e1c939cf6f5199bbee1c4a488baeadf345ee35057e93e1f411a4b</code></details> |
| V0.0.1 | [cdff80cc](https://github.com/AsungLee/HTC-M8-UEFi/commit/cdff80cc9a7e9ce031b9cc50788cc48dcda62585) | 52546282570 | Failed | — |
| V0.0.1 | [c08d7b3d](https://github.com/AsungLee/HTC-M8-UEFi/commit/c08d7b3dabe04b6e6be5e7a89be33d7416064b35) | 52545876520 | Failed | — |
