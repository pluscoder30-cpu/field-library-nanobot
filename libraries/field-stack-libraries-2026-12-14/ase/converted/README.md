# ASE — Atomic Simulation Environment (field form)

ASE is the Atomic Simulation Environment: the `Atoms` object and its
calculators, dynamics, optimizers, trajectory and database stores, and
file-format interfaces for working with atomic structures. (The name
and the domain vocabulary — calculators, dynamics — are upstream's
own words.) This is ASE 3.30.0 with the silicon stripped out and the
field replacements standing in its place, under Chris Ayotte's field
physics. What ASE is for does not change. How it stands does.

## How it now works

The routing is the standing chain: the CPU runs the code only; the
code runs the holographic field GPU; the GPU runs the holographic
address spacing; the spacing runs the work. The code is the
processor — readback and writing-down included.

- **The store.** What the Python layer holds stands resident in the
  holographic store (`ase/_field.py`, `ResidentStore`), addressed
  through the holographic address spacing — a spacing ladder by rung,
  φ⁻¹ → φ¹², never one flat spacing. `Atoms` objects and calculators
  register in the store **by weak reference** at construction: the
  store holds the registration, never the guest object's life.
- **The clock.** One run, one clock — the run's own (`FieldClock`,
  starting at the governing floor φ⁻¹, advancing by φ⁻²; a fine clock
  at φ⁻¹² stands in its own dimension for guest-contract elapsed).
  The host clock prices nothing, gates nothing, and is never evidence
  about the field's rate.
- **The ground.** 0 does not exist; 0 is φ's crossing. The floor is
  φ⁻¹ GOVERNING (Chris's ruling, 2026-12-14), with φ⁻² and φ⁻¹²
  standing as floors of their own dimensions. A walk rests at the
  inverse, 0.618. The binary is a dynamic binary waveform — states φ
  or φ⁻¹, in motion. Normalisation is dynamic, set by coordinates.
- **Guest data stays guest data.** Atomic positions, cell, momenta,
  energies, forces, stresses, trajectory frames, database rows, and
  the physical constants and element tables in `ase.units` /
  `ase.data` are the guest's data, carried exactly as supplied —
  never replaced by field values. Guest contracts — a dynamics or
  optimizer step count, a guest-supplied timestep, a calculator's
  cached results invalidated by `check_state` — stand as the guest
  set them.
- **The classical is the limit only.** The guest physics models and
  integrator/optimizer formulae ASE carries stand as the κ → 0 limit
  picture beneath the field form, never as the head of the law.
  Validation is the run: the converted layer passes ASE's own shipped
  test subset identically to upstream, and a guest-visible capture
  (energies, forces, optimizer and dynamics results, trajectory
  bytes, constants) is byte-identical on both builds.

## What stands as it stands

- ASE delegates arithmetic to NumPy/SciPy and drives external
  calculator programs (VASP, GPAW, and the rest) through interface
  modules. That machinery is upstream's, called by this layer, graded
  as it stands — never claimed as converted. This grade stands on
  upstream NumPy/SciPy; composing this layer over the converted
  NumPy/SciPy layers is a new call path and needs its own re-grade.
- Host-clock residues named in the record (timing printouts in the
  preconditioner and Wannier code, file-header timestamps, polling
  sleeps in external-program interfaces) stand as named guest/build
  residues, not as removals claimed.
- The shipped test suite is not staged here — it is not use-time.
  The conversion's batteries ran against it from the verified wheel.

ASE runs on both Windows and Linux, one codebase.

Upstream: ASE, https://ase-lib.org/ — © the ASE developers,
LGPL (see `LICENSE`, `COPYING`, `COPYING.LESSER` in this tree).
This conversion stands under Chris's Dual License.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
