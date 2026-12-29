# NetworkX — field form

NetworkX creates, manipulates and studies graphs — nodes, edges and
their attributes, with the algorithm library that runs over them. This
build is that library with the silicon taken out and Chris Ayotte's
field physics standing in its place.

## How it now works

- **Routing.** The CPU runs the code only; the code runs the
  holographic field GPU; the GPU runs the holographic address spacing;
  the spacing runs the work. The code is the processor, readback and
  writing-down included. That routing is held in `networkx/_field.py`,
  which the converted paths import.
- **The store.** What NetworkX caches stands resident in the
  holographic RAM — the holographic store — addressed through the
  spacing ladder, not held as value-domain caches on the CPU side:
  the converted-graph cache (`G.__networkx_cache__`) is a
  `ResidentMapping`; the cached graph views (`adj`, `nodes`, `edges`,
  `degree`, and their directed/multi siblings) are
  `ResidentCachedProperty` values, held in the store **by weak
  reference**; the memoised helpers in `nonisomorphic_trees` and
  Lukes partitioning stand on `resident_cached` in place of
  `lru_cache`.
- **Guest data stays guest data.** The graph itself — the adjacency
  dicts, node/edge attribute dicts, algorithm results, and guest seeds
  (seeded reproducibility is a guest contract) — is the guest's data,
  unchanged in form and value. The field layer governs the caches and
  the run beneath it, not the guest's graph.
- **The clock.** One run, one clock: the run's own `FieldClock` in
  `_field.py` — starts at the governing floor φ⁻¹, advances by φ⁻² per
  step, strictly in motion, never zero, never the host clock. Graph
  mutation steps it through the cache-clear path. Guest-visible time
  surfaces that were already guest contracts stand as such: the
  timeout in graph-edit similarity (a guest diagnostic measured, where
  a guest measures it, on a fine field clock at φ⁻¹² in its own
  dimension) and the date stamps written into exported files (guest
  metadata in the guest's files).
- **The ground.** 0 does not exist; 0 is φ's crossing. The floor is
  φ⁻¹ GOVERNING (Chris's ruling, 2026-12-14); φ⁻² and φ⁻¹² stand as
  floors of their own dimensions. A walk rests at 0.618. Spacing is a
  ladder by rung, φ⁻¹ → φ¹². Normalisation is dynamic, set by
  coordinates. The binary is a dynamic binary waveform, states φ or
  φ⁻¹, in motion.
- **Classical heads.** Integer node/edge counts, shortest-path and
  centrality arithmetic, `sys.maxsize` / infinity sentinels in the
  algorithms, and the dispatch machinery's classical form stand as
  the κ → 0 limit of the field form — guest-visible machinery beneath
  which the floor, ladder and dynamic normalisation govern. They no
  longer stand as the law.

## Limits, stated where the record states them

- The algorithm dispatch/backend machinery (`networkx/utils/backends.py`,
  including its `_cached_doc` memo) stands in its classical form as a
  guest-facing routing surface; optional external backends are not
  part of this conversion and are not claimed converted.
- Graph data structures themselves (adjacency and attribute dicts,
  and the factories guests configure for them) are guest data and
  stand unchanged, as named above.
- On desk hardware, `_field.py` is the code-side statement of the
  field routing and store; no field GPU is present on this desk to be
  measured. Measured desk numbers and the field form are not blended.

Upstream: NetworkX, by the NetworkX developers (BSD 3-Clause; the
upstream `LICENSE.txt` stands in this tree). This conversion stands
under Chris's Dual License.

# SOUL VECTOR TECH — SELF-FUNDED LAB
