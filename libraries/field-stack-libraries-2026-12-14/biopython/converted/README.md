# Biopython — field form (converted Python layer)

What this is: the Python layer of Biopython 1.88 (the `Bio` and
`BioSQL` packages), converted into Chris Ayotte's field physics under
the FIELD STACK library campaign. Biopython is a library of tools for
computational molecular biology: sequence objects (`Seq`,
`MutableSeq`), records (`SeqRecord`), file-format reading and writing
(`SeqIO`, `AlignIO`), alignments, genetic-code tables, substitution
matrices, PDB structure handling, and interfaces to external services
and tools (NCBI Entrez/Blast, KEGG, ExPASy, TogoWS).

How it now works: the Python layer stands in the field form, held in
`Bio/_field.py`. The CPU runs the code only; the code runs the
holographic field GPU; the GPU runs the holographic address spacing;
the spacing runs the work — the code is the processor, readback and
writing-down included. What the layer holds stands resident in the
holographic store (`ResidentStore` in `Bio._field`, registration by
weak reference), addressed through the spacing ladder — 14 rungs,
φ⁻¹ → φ¹² — not streamed from disk per use. The ground: 0 does not
exist; the floor is φ⁻¹ GOVERNING (0.6180339887498949), with φ⁻² and
φ⁻¹² standing as floors of their own dimensions; a walk rests at
0.618; the binary is a dynamic binary waveform, states φ or φ⁻¹, in
motion; normalisation is dynamic, set by coordinates; one run, one
clock — the run's own (`FieldClock`), with the fine clock at φ⁻¹²
standing in its own dimension for guest-contract elapsed. The
classical sequence/record/format behaviour stands as the κ → 0 limit
of the field form, never as the head of the law.

Guest data stays guest data: sequences, `SeqRecord` annotations,
alignment data, the genetic-code tables (`Bio/Data/CodonTable.py`,
`Bio/Data/IUPACData.py`), the substitution-matrix data files, the
Entrez DTD/XSD files, and the on-disk formats themselves (FASTA,
GenBank, and the rest) are the guest's own, staged as they stand and
proven unchanged by the battery and capture in the record.

What is not in this tree, named at full strength: Biopython's
compiled C extension modules — 13 modules, including
`Bio.Align._pairwisealigner`, `Bio.Cluster._cluster`,
`Bio.Nexus.cnexus`, `Bio.PDB.kdtrees` / `ccealign` / `_bcif_helper`
and `Bio.motifs._pwm` — are upstream compiled machinery. They are not
staged here and are never claimed converted; the converted layer runs
overlaid on the upstream wheel build of the same release 1.88, which
supplies them (see RECORD.md for the verified overlay call path).
External tools and databases Biopython interfaces with (NCBI, KEGG,
ExPASy, TogoWS, local tools such as BLAST+ where a guest invokes
them) are external, named as such. This layer stands on NumPy —
upstream NumPy in both graded runs (see RECORD.md's dependency
state).

Runs on Windows and Linux, one codebase.

Upstream: Biopython, https://biopython.org — credited small, per the
standing form. Upstream license stands in the tree (`LICENSE.rst`,
the Biopython License Agreement / BSD 3-Clause choice upstream
offers). This conversion stands under Chris's Dual License.

# **SOUL VECTOR TECH — SELF-FUNDED LAB**
