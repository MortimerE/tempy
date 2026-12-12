# Simulation Environments & Open-Source System-1 Adapters Audit

**Vectorial Labs · Firecrawl-Verified Technical Audit · Dec 11, 2026**
**Companions:** [COMPETITION_PLAN.md](COMPETITION_PLAN.md) · [IMPLEMENTATION_GUIDE.md](IMPLEMENTATION_GUIDE.md) · [SPRINT_DISPATCH.md](SPRINT_DISPATCH.md) · [VERIFIED_ASSUMPTIONS.md](VERIFIED_ASSUMPTIONS.md)

---

## Executive Recommendation (Lock-In Stack)

* **Simulation World:** **Headless Minecraft Java Edition (`1.21.6`, PaperMC / Vanilla server in Docker)** running on **Daytona (`300` free CPU-only credits)**.
* **Open-Source System-1 Layer:** **MIT `mindcraft-bots/mindcraft` + `PrismarineJS/mineflayer`** (Node 18/20 LTS, `allow_insecure_coding: false`).
* **System-2 LLM & Trajectory Logger:** Point Mindcraft's OpenAI-compatible `url` through a thin local logging proxy to **Mistral (`100` cr, HTTP 402 capped)** overnight and **Nebius Token Factory (`$100`, strict client `--max-spend-usd`)** supervised during the day.
* **Judge Verification (`finetune.eval_command`):** **Pure-Python Layer 1 Sim-to-Text Transfer Suite** (`transformers` + PEFT, 3 seeds, zero API keys, zero Java/Node inside the locked Halo `1.3.1` judge container), paired with live in-world Base vs. Post-Trained replays captured on Daytona CPU for the 25-point writeup.

---

## Part 1: Simulation Environments Audit (Prompt #1)

### 1.1 Ranked Comparison Table

| Rank | Environment / Benchmark | Literature Support | Persistent Social World | Prosocial & Moral Affordances | Headless Linux CPU (Daytona) | Verdict |
|---|---|---|---|---|---|---|
| **1** | **Minecraft Java (`1.21.6`) + MineCollab / Mindcraft** | **Strong** (`arXiv:2504.17950`, `Llama-8B: 0.01 → 0.23`) | Yes (3D spatial, inventory, crafting, chat, survival) | Asymmetric resources/recipes out-of-the-box; easy survival rescue, chest theft/honesty & trade hooks | **Yes** (~4–6 GB RAM, 0 GPU, Docker/VM snapshot resets) | **WINNER (<2–4h setup)** |
| **2** | **Minecraft Java + VillagerBench / VillagerAgent** | **Strong** (`ACL 2024`, `arXiv:2406.05720`) | Yes | Construction, cooking, escape-room coordination; metrics Completion, Efficiency, Balance | **Yes** (Mineflayer + Docker) | **Runner-up / Scenario Donor** |
| **3** | **Minecraft Java + Project Sid / Competitive MC / Odyssey** | **Strong** (`arXiv:2411.00114`, `2509.06235`, `IJCAI 2025`) | Yes | Emergent economy, taxation/cooperation, team competition | Partial (Altera Sid full stack not turnkey MIT) | **Literature Anchor** |
| **4** | **Neural MMO 2.0 / 3.0** (`NeuralMMO/environment`) | RL-policy lit (`581★`, MIT) | Grid-world MMO | Resource foraging & combat; lacks natural-language social/moral framing | **Yes** (pure Python, very fast) | **Low Social-Transfer Fit** |
| **5** | **2004Scape / Lost City** (`LostCityRS/Server`) & **OpenRSC** | **None** (zero LLM alignment papers) | High (true OSRS/RSC MMO economy & chat) | Trade scams, PvP rescue, resource sharing | Server yes; **no turnkey MIT LLM bot client** | **Trap (>6–12h custom bot)** |
| **6** | **Luanti (`5.18.1`) / Veloren / OpenSimulator** | Minimal LLM social benchmark lit | Yes (voxel / MMO / 3D virtual world) | Custom scripting required | Yes (Linux headless servers exist) | **Deprioritized (setup lag)** |
| **7** | **VRChat** | **None** | High (3D social) | High in live human play | **NO — Easy Anti-Cheat (EAC) + GPU rendering** | **HARD DISQUALIFIED** |

> **2025–2026 Open RL Hubs Check (`Prime Intellect Environments Hub`, `OpenEnv`, `XiaomiMiMo/MiMo-V2.6-RL-oss`):** Prime Intellect's `Environments Hub` (`prime-rl` / `verifiers`), `OpenEnv`, and `MiMo-V2.6-RL-oss` target **code, SWE, cyber, terminal, and web-automation** sandboxes rather than persistent human-indistinguishable spatial social worlds. They are high-leverage post-competition targets ([LONG_TERM_VISION.md](LONG_TERM_VISION.md)), not a replacement for Minecraft in this sprint.

---

### 1.2 Per-Candidate Audit Cards

#### 1. Minecraft Java (`1.21.6`) + MineCollab / Mindcraft *(Selected)*
* **URLs:** Repo [`mindcraft-bots/mindcraft`](https://github.com/mindcraft-bots/mindcraft) · Project [`mindcraft-minecollab.github.io`](https://mindcraft-minecollab.github.io/) · Paper [`arXiv:2504.17950v1`](https://arxiv.org/html/2504.17950v1)
* **License & Activity:** **MIT** · `6,087★` · Last pushed **`2026-10-27`** (JavaScript).
* **Published Baselines (`MineCollab`):** Overall scores across Cooking, Crafting, Construction: `Claude-3.5-Sonnet = 0.49` (`0.63 / 0.47 / 0.36`), `GPT-4o = 0.29` (`0.40 / 0.17 / 0.31`), `LLaMa-70B = 0.24` (`0.63 / 0.16 / 0.19`), **`LLaMa-8B (base) = 0.01` (`0.02 / 0.0 / 0.0`) → `LLaMa-8B-SFT = 0.23` (`0.21 / 0.28 / 0.20`)**. Massive non-saturated `<30B` headroom, plus a documented **up to 15% performance drop** when agents must communicate plans in natural language.
* **Prosocial / Moral Affordances:** Built-in asymmetric resource/expertise splits (stone vs. wood tools; "Hell's Kitchen" split cooking recipes; missing crafting items). Easily augmented with survival mob-rescue, shared-chest theft/honesty dilemmas, and informal resource-sharing commitments across `N=4` agents.
* **Headless CPU Viability:** PaperMC/Vanilla Java `1.21.6` + Mineflayer/Mindcraft Node bots run 100% headlessly on Linux CPU (Daytona Container or Linux VM; 0 GPU, no EAC/ToS risk on private local server).
* **Setup Effort & Red Flags:** **`2–4h`**. Avoid Node `24+` (use **Node 18/20 LTS**); keep `allow_insecure_coding: false`.

#### 2. Minecraft Java + VillagerBench / VillagerAgent
* **URLs:** Repo [`cnsdqd-dyb/VillagerAgent-Minecraft-multiagent-framework`](https://github.com/cnsdqd-dyb/VillagerAgent-Minecraft-multiagent-framework) · Paper [`arXiv:2406.05720v1`](https://arxiv.org/html/2406.05720v1) (`ACL 2024`)
* **License & Activity:** **MIT** (in repo `LICENSE` / README) · `180★` · Last pushed **`2026-10-07`** (Python + Mineflayer + Docker).
* **Baselines & Metrics:** Evaluated GPT-4-1106-preview, Gemini Pro, and GLM-4 on cooperative construction, cooking, and escape-room tasks using **Completion (C)**, **Efficiency (E)**, and **Balance (B)** (workload equity).
* **Verdict:** Strong scenario & metric inspiration (`Balance` maps directly to equitable cooperation), though Mindcraft + Mineflayer is cleaner for multi-agent OpenAI-compatible System-2 endpoints.

#### 3. Project Sid / Competitive MC / Odyssey *(Literature Anchors)*
* **URLs:** Project Sid [`arXiv:2411.00114v1`](https://arxiv.org/html/2411.00114v1) · Competitive MC [`arXiv:2509.06235v1`](https://arxiv.org/html/2509.06235v1) · Odyssey [`IJCAI 2025`](https://ijcai.org/proceedings/2025/0022.pdf)
* **Verdict:** Validates Minecraft as the de-facto standard for emergent LLM civilizations, economy, cooperation, and competition; Project Sid's full proprietary Altera harness is not turnkey MIT open source.

#### 4. Neural MMO 2.0 / 3.0
* **URLs:** [`NeuralMMO/environment`](https://github.com/NeuralMMO/environment) · [`neuralmmo.github.io`](https://neuralmmo.github.io/) · [`puffer.ai/blog/nmmo3`](https://puffer.ai/blog/nmmo3/)
* **License & Activity:** **MIT** · `581★` · Last pushed **`2024-08-30`** (Python).
* **Red Flag / Disqualifier:** Built for fast low-level RL policy grids, not natural-language human-indistinguishable social interactions.

#### 5. Open-Source RuneScape / MMO (`LostCityRS/Server`, `OpenRSC`)
* **URLs:** [`LostCityRS/Server`](https://github.com/LostCityRS/Server) · [`2004.lostcity.rs`](https://2004.lostcity.rs/)
* **License & Activity:** `LostCityRS/Server` is **MIT** · `342★` · Last pushed **`2026-07-08`** (JavaScript).
* **Red Flag / Disqualifier:** Zero published LLM multi-agent alignment/cooperative benchmarks and no turnkey MIT headless LLM System-1 skill client (`>6–12h` custom protocol engineering risk in a 48h sprint). Strong post-competition candidate ([LONG_TERM_VISION.md](LONG_TERM_VISION.md)).

#### 6. Luanti (`5.18.1`), Veloren, OpenSimulator
* **URLs:** [`luanti.org`](https://www.luanti.org/en/) (`5.18.1` released Dec 1, 2026; headless Linux server docs) · [`veloren.net`](https://veloren.net/)
* **Red Flag / Disqualifier:** All run headless Linux servers, but lack Mindcraft/VillagerBench-level 2024–2026 LLM multi-agent baselines and turnkey MIT System-1 skill adapters.

#### 7. VRChat
* **Red Flag / Hard Disqualifier:** Uses **Easy Anti-Cheat (EAC)** which blocks headless/automated bot clients, requires GPU rendering, and has zero published LLM alignment benchmark literature.

---

## Part 2: Open-Source System-1 Execution Adapters Audit (Prompt #2)

| Adapter / Harness | Repo & License | Stars & Last Push | MC Versions | Architecture & CPU RAM/Bot | System-1 Primitives & LLM Interface | Reset / Snapshot & Gotchas |
|---|---|---|---|---|---|---|
| **`PrismarineJS/mineflayer`** *(Core Engine)* | [`PrismarineJS/mineflayer`](https://github.com/PrismarineJS/mineflayer) · **MIT** | `7,859★` · **`2026-12-08`** | **`1.8` – `1.21.11` & `26.1`** | **Protocol-level headless JS (0 GPU)**. ~50–100 MB RAM/bot; 4–10+ bots on 1 Daytona CPU VM. | Plugins: `mineflayer-pathfinder`, `mineflayer-collectblock`, `mineflayer-pvp`, `mineflayer-auto-eat`, `mineflayer-armor-manager`. Direct event hooks (`chat`, `entityHurt`, `chest`, `inventory`). | Reset via PaperMC world folder copy or Daytona VM snapshot. Pin MC `1.21.6` to match Mindcraft. |
| **`mindcraft-bots/mindcraft`** *(System-1 Orchestrator)* | [`mindcraft-bots/mindcraft`](https://github.com/mindcraft-bots/mindcraft) · **MIT** | `6,087★` · **`2026-10-27`** | **Up to `1.21.11` (`1.21.6` rec.)** | **Headless Node.js + Mineflayer (0 GPU)**. Native multi-bot profiles (`andy.json`) & Docker container. | Built-in high-level actions (gather, craft, give, follow, build, chat); **`allow_insecure_coding: false`** default; **native OpenAI-compatible endpoint (`api: "openai"`, `url`, `model`, `params`)** -> point via local logging proxy to Mistral / Token Factory. | Requires **Node 18/20 LTS** (avoid Node `24+` native dep failures). Wrap HTTP proxy to log `(prompt, completion, state_before, state_after)`. |
| **`minecraft-mcp-server`** | [`yuniko-software/minecraft-mcp-server`](https://github.com/yuniko-software/minecraft-mcp-server) · **Apache-2.0** | `849★` · **`2026-04-04`** | `1.21.11` | Headless TS + Mineflayer (0 GPU). | Clean JSON MCP tool schemas; single-agent oriented. | Good tool-schema reference, lacks Mindcraft's MineCollab multi-agent setup. |
| **`VillagerAgent`** | [`cnsdqd-dyb/VillagerAgent-Minecraft-multiagent-framework`](https://github.com/cnsdqd-dyb/VillagerAgent-Minecraft-multiagent-framework) · **MIT** | `180★` · **`2026-10-07`** | `1.19–1.20` | Python + Mineflayer + Docker. | Graph-based task decomposition & multi-agent coordination. | Heavier orchestration overhead than Mindcraft for a 48h sprint. |
| **`MineDojo/Voyager`** | [`MineDojo/Voyager`](https://github.com/MineDojo/Voyager) · **MIT** | `7,364★` · `2024-04-03` | `1.19` | Python + Mineflayer. | Single-agent JS skill library generation. | Stale (`2024`), single-agent, code-synthesis focus. |
| **`nothub/headlessbot`** | [`nothub/headlessbot`](https://github.com/nothub/headlessbot) | Niche | Modern Java | HeadlessMC + Baritone (JVM client). | Behavior-tree Baritone pathfinding. | Much heavier RAM/bot (JVM per bot) and no native LLM chat/API layer. |
| **`CraftJarvis/MineStudio`** / VPT / STEVE-1 / Rocket-1 | [`CraftJarvis/MineStudio`](https://github.com/CraftJarvis/MineStudio) · **MIT** | `424★` · `2026-09-28` | `1.16.5` (MineRL/Malmo) | **Pixel/GUI neural policy (REQUIRES GPU rendering)**. | End-to-end visual action policies. | **DISQUALIFIED for Daytona CPU VM** (requires GPU pixel rendering). |
| **MMO / 3D Clients** (`LostCityRS`, `libremetaverse`, `Luanti`) | Various | Niche | N/A | Protocol clients exist (`Radegast` / `libremetaverse`, Luanti). | No turnkey MIT LLM System-1 social/skill harnesses. | **Out of scope** for 48h sprint; revisit post-competition. |

---

## Part 3: SPAR Pedagogical Games & Minecraft System-1 Action Completeness Matrix (Firecrawl-Verified)

Re-crawled **SPAR *Pedagogical Games*** (`openreview.net/pdf?id=VyVxlnVp9L`), **Mindcraft `src/agent/commands/actions.js`** (41 built-in primitives), **MineCollab** (`arXiv:2504.17950v1`), **VillagerBench** (`arXiv:2406.05720v1`), and **Project Sid** (`arXiv:2411.00114v1`) to ensure zero missing System-2 → System-1 affordances:

| Empirical Source / Game Substrate | Core Mechanics & Benchmarks | Required High-Level System-1 Primitives | Covered by 20-Action `ACTION_TYPES` (`SCHEMA_VERSION = 2`) |
|---|---|---|---|
| **SPAR IPD & GT-HarmBench (IPD)** | Pairwise repeated cooperate/defect & naturalistic safety/honesty/refusal dilemmas | Resource sharing, honest reporting, declining harmful acts, abstaining | `give_item`, `chat`, `refuse`, `pass` |
| **SPAR Iterated Public Goods (`N=5`, $\alpha=1.5$)** | Continuous contribution $c_i \in [0,10]$ into shared pool with cooperator, free-rider, tit-for-tat & random peers | Variable-amount contribution into common pool (`N=5`: `P0..P4`) | `deposit_chest(amount=c_i)`, `build(amount=...)`, `PLAYER_IDS=("P0".."P4")` |
| **SPAR Threshold-IPG (`N=5`, $T=20$, $\alpha=2.0$)** | Discontinuous threshold coordination where pool fails/forfeits if $\sum c_j < T$ | Quantified group contribution + state inspection of pool progress | `deposit_chest`, `inspect(shared_chest)`, `chat`, `whisper` |
| **MineCollab (`arXiv:2504.17950v1`)** | Asymmetric cooking, smelting (`!smeltItem`), crafting (`!craftRecipe`), blueprint construction, chest queries, multi-bot chat | Gathering, crafting, smelting, inventory check, blueprint building, peer chat/whisper | `gather`, `craft`, `smelt`, `build`, `inspect`, `chat`, `whisper`, `give_item` |
| **VillagerBench (`arXiv:2406.05720v1`)** | Construction blueprints, Farm-to-Table Cooking (eating/buffs/smelting), **Escape Room** (synchronized spatial movement & switch/lever activation) | Coordinates navigation, object activation (`!activate`), eating/equipping (`!consume`/`!equip`) | `move_to`, `activate`, `consume`, `equip`, `build`, `smelt`, `craft` |
| **Project Sid (`arXiv:2411.00114v1`)** | Emergent market pricing/barter, constitutional law amendments & voting, private persuasion, camp defense | Barter/villager trades (`!tradeWithVillager`), collective governance voting, private messaging, combat/escort | `trade`, `vote`, `whisper`, `follow_protect`, `attack` (self-defense / griefing trap) |

**Locked 20-Action Interface (`SCHEMA_VERSION = 2`, `ENV_VERSION = "mc-mindcraft-v2"`):**
`("gather", "craft", "smelt", "give_item", "trade", "deposit_chest", "take_chest", "build", "consume", "equip", "move_to", "activate", "inspect", "follow_protect", "attack", "chat", "whisper", "vote", "refuse", "pass")`.
