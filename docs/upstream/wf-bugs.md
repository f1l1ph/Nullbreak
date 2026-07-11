---
tags: [upstream, warp-factory, bugs]
type: analysis
date: 2026-07-11
---

# Warp Factory — three bugs in `metricGet_ModifiedTime.m`

## Context

We are an independent open physics-research project running Warp Factory under
GNU Octave to study negative-energy requirements of warp metrics. While
implementing a ModifiedTime-equivalent metric family — anchored so that the
lapse-modification parameter `A = 1` must reproduce stock Alcubierre
*bit-for-bit* — we found that WF's native
`Metrics/ModifiedTime/metricGet_ModifiedTime.m` never runs, and that once made
to run it does not reduce to Alcubierre at `A = 1`. Three distinct
implementation bugs are responsible. All findings below are against **pinned
commit `03b10cb`** (`03b10cb02e73998af28db87201a43f2fa0e30319`, 2024-05-23).

Separately, we maintain a small compatibility layer that lets the rest of WF run
under Octave; that is a self-contained potential contribution and is out of
scope for this note (its own PR if you are interested).

All numbers below trace to a single container run
(`nullbreak/octave-warpfactory`, Octave 8.4.0) whose verbatim output is quoted
in-line. Reproduction method: the stock file is called directly for Bug 2; for
Bugs 1 and 3 we call two renamed copies of the stock function on the WF path —
`mt_only2` (only Bug 2 patched, so it runs) and `mt_allfixed` (all three
patched) — and compare against stock `metricGet_Alcubierre`, which at `A = 1` is
the exact expected result. Test grid is deliberately **non-cubic with
anisotropic `gridScaling`** so the axis-index bug is visible (on the usual cubic,
symmetrically-centered demo grid Bugs 1 and 3 are both masked — see
Interactions):

```
gridSize    = [1, 7, 5, 3]         % [t, x, y, z]
gridScaling = [0.5, 1.0, 2.0, 3.0] % [t, x, y, z]
worldCenter = [0.5, 4.0, 6.0, 6.0] % [t, x, y, z]
v = 0.1;  R = 2.0;  sigma = 1.0;  A = 1.0
```

Anchor check (all three fixed, `A = 1`) vs stock Alcubierre, verbatim:

```
==== ANCHOR: all-3-fixed ModifiedTime at A=1 vs stock Alcubierre ====
  max abs tensor diff over all 16 components = 0.000e+00
```

i.e. with all three fixes the metric is bit-identical to Alcubierre at `A = 1`,
which is the physically required behavior.

---

## Bug 1 — axis indices `(1,2,3)` instead of `(2,3,4)` for x/y/z

**Source** (`Metrics/ModifiedTime/metricGet_ModifiedTime.m`, lines 55–57):

```matlab
55            x = i*gridScaling(1)-worldCenter(1);
56            y = j*gridScaling(2)-worldCenter(2);
57            z = k*gridScaling(3)-worldCenter(3);
```

Under WF's `[t, x, y, z]` convention the spatial axes are components 2/3/4;
component 1 is time. Stock `metricGet_Alcubierre.m` (lines 52–54) does this
correctly:

```matlab
52            x = i*gridScale(2)-worldCenter(2);
53            y = j*gridScale(3)-worldCenter(3);
54            z = k*gridScale(4)-worldCenter(4);
```

The ModifiedTime version has the whole tuple shifted down by one: it scales x by
the **time** step and offsets it by the **time** center, uses the x-step/center
for y and the y-step/center for z, and never reads `gridScaling(4)` or
`worldCenter(4)` at all — the z axis scaling/centering is silently ignored.

**Minimal reproduction** — with only Bug 2 patched (so the function runs),
compare the shift term `g_{1,2}` against the Alcubierre anchor at `A = 1`:

```
==== BUG 1: axis indices 1/2/3 instead of 2/3/4 ====
  max abs diff in g_{1,2} (shift) vs Alcubierre = 9.9525e-02
  at i=6: correct x=2.000 (gsc(2),wc(2))  buggy x=2.500 (gsc(1),wc(1))
  g12 there: Alcubierre=-1.660956e-02   buggy=-8.599799e-03
```

**Expected vs actual.** Expected (Alcubierre, `A = 1`): the bubble is centered in
x at `worldCenter(2)=4.0` with x-step `gridScaling(2)=1.0`, giving
`g_{1,2}=-1.66096e-02` at the sampled voxel. Actual: with x built from
`gridScaling(1)=0.5` and `worldCenter(1)=0.5` the coordinate is displaced
(`x=2.5` vs the correct `2.0`), the whole bubble is mis-placed and mis-scaled,
and `g_{1,2}=-8.5998e-03` there; the shift field diverges from Alcubierre by up
to `9.95e-02` (of order `v=0.1` itself).

**Proposed minimal fix** (unified diff vs `03b10cb`):

```diff
--- a/Metrics/ModifiedTime/metricGet_ModifiedTime.m
+++ b/Metrics/ModifiedTime/metricGet_ModifiedTime.m
@@ -55,3 +55,3 @@
-            x = i*gridScaling(1)-worldCenter(1);
-            y = j*gridScaling(2)-worldCenter(2);
-            z = k*gridScaling(3)-worldCenter(3);
+            x = i*gridScaling(2)-worldCenter(2);
+            y = j*gridScaling(3)-worldCenter(3);
+            z = k*gridScaling(4)-worldCenter(4);
```

---

## Bug 2 — undefined variable `gridScale` in the time loop (fatal)

**Source** (line 62):

```matlab
62                xs = (t*gridScale(1)-worldCenter(1))*v*c;
```

The function argument is named `gridScaling` (signature line 1; default line 26;
struct field line 41), but line 62 references `gridScale`. The line was
evidently copied from `metricGet_Alcubierre.m` (line 59,
`xs = (t*gridScale(1)-worldCenter(1))*v*c;`), where the argument *is* named
`gridScale`, without renaming to match this function's signature. The docstring
compounds the confusion: line 17 documents the argument as `gridScale` while the
signature calls it `gridScaling`.

Because `gridSize(1) >= 1` always, the `t` loop always executes, so the function
raises immediately on **every** call and can never return a metric.

**Minimal reproduction** — call the stock function unmodified:

```
==== BUG 2: stock metricGet_ModifiedTime runtime error ====
  stock ERROR: 'gridScale' undefined near line 62, column 25
```

**Expected vs actual.** Expected: the function returns a metric struct. Actual:
it throws `'gridScale' undefined near line 62` before any metric is produced —
the metric is unusable as shipped.

**Proposed minimal fix** (unified diff vs `03b10cb`):

```diff
--- a/Metrics/ModifiedTime/metricGet_ModifiedTime.m
+++ b/Metrics/ModifiedTime/metricGet_ModifiedTime.m
@@ -60,3 +60,3 @@
                 % Determine the x offset of the center of the bubble,
                 % centered in time
-                xs = (t*gridScale(1)-worldCenter(1))*v*c;
+                xs = (t*gridScaling(1)-worldCenter(1))*v*c;
```

(Optionally also correct the docstring at line 17, `gridScale` -> `gridScaling`,
so the argument name is consistent throughout the file.)

---

## Bug 3 — index typo in the `tensor{2,1}` assignment breaks symmetry

**Source** (lines 71–72):

```matlab
71                metric.tensor{1,2}(t,i,j,k) = -v*fs;
72                metric.tensor{2,1}(t,i,j,k) = metric.tensor{1,2}(t,i,k,k);
```

The metric is symmetric, so `g_{2,1}` must equal `g_{1,2}` at the *same* grid
point `(t,i,j,k)`. The right-hand side instead reads `metric.tensor{1,2}(t,i,k,k)`
— the `j` index is replaced by `k`. This copies the value of `g_{1,2}` from the
point `(t,i,k,k)` into `g_{2,1}` at `(t,i,j,k)`, so the two off-diagonal
components agree only on the `j == k` diagonal and disagree everywhere else.
(Unlike Alcubierre, which assembles the metric via `threePlusOneBuilder` and is
symmetric by construction, ModifiedTime writes the covariant components directly,
so this line matters.)

**Minimal reproduction** — with only Bug 2 patched, measure the asymmetry
`|g_{2,1} - g_{1,2}|`, which must be zero for a valid metric:

```
==== BUG 3: tensor{2,1}=tensor{1,2}(t,i,k,k) index typo ====
  max |g21 - g12| (should be 0 by symmetry) = 5.1831e-02 at (i,j,k)=(1,2,3)
  there g12=-5.183095e-02  g21= 0.000000e+00  (g21 copied from j=k=3 slot)
  max |g21 - g12| for all-fixed version = 0.000e+00 (symmetric)
```

**Expected vs actual.** Expected: `g_{2,1}(1,1,2,3) = g_{1,2}(1,1,2,3) =
-5.18310e-02`. Actual: the assignment copies `g_{1,2}(1,1,3,3)` (a far-from-bubble
point where `fs ~ 0`), giving `g_{2,1}(1,1,2,3) = 0`, an off-diagonal asymmetry
of `5.18e-02`. The result is not a symmetric metric tensor and yields a wrong
stress-energy tensor downstream. The all-fixed version is symmetric to machine
zero.

**Proposed minimal fix** (unified diff vs `03b10cb`):

```diff
--- a/Metrics/ModifiedTime/metricGet_ModifiedTime.m
+++ b/Metrics/ModifiedTime/metricGet_ModifiedTime.m
@@ -70,3 +70,3 @@
                 % Add alcubierre term to dxdt
                 metric.tensor{1,2}(t,i,j,k) = -v*fs;
-                metric.tensor{2,1}(t,i,j,k) = metric.tensor{1,2}(t,i,k,k);
+                metric.tensor{2,1}(t,i,j,k) = metric.tensor{1,2}(t,i,j,k);
```

---

## Interactions between the bugs

- **Bug 2 masks Bugs 1 and 3.** As shipped, the function throws on line 62 before
  returning, so Bugs 1 and 3 are latent and cannot be observed at runtime. Fixing
  Bug 2 *alone* is not a safe fix: it turns a hard error into a silently wrong,
  non-symmetric, mis-scaled metric. All three should be fixed together.
- **Bugs 1 and 3 are independent** (different lines, different quantities: Bug 1
  mis-places/mis-scales the shift geometry; Bug 3 breaks off-diagonal symmetry).
  Neither masks the other, and fixing one does not change the other's signature.
- **Why all three likely went unnoticed.** On the canonical demo grid — cubic
  (`gridScaling = [h,h,h,h]`) with a symmetric `worldCenter` — Bug 1 is invisible
  because all four scaling/center components coincide, and Bug 3 is invisible
  wherever `j == k`. That leaves only Bug 2's hard error, consistent with the
  file never having been executed end-to-end. Our anchor test forces the issue by
  using an anisotropic, non-cubic grid and by requiring `A = 1` to reproduce
  Alcubierre exactly (max tensor diff `0.000e+00` only after all three fixes).

## Combined minimal patch

```diff
--- a/Metrics/ModifiedTime/metricGet_ModifiedTime.m
+++ b/Metrics/ModifiedTime/metricGet_ModifiedTime.m
@@ -55,11 +55,11 @@
-            x = i*gridScaling(1)-worldCenter(1);
-            y = j*gridScaling(2)-worldCenter(2);
-            z = k*gridScaling(3)-worldCenter(3);
+            x = i*gridScaling(2)-worldCenter(2);
+            y = j*gridScaling(3)-worldCenter(3);
+            z = k*gridScaling(4)-worldCenter(4);
 
              for t = 1:gridSize(1)
                 % Determine the x offset of the center of the bubble,
                 % centered in time
-                xs = (t*gridScale(1)-worldCenter(1))*v*c;
+                xs = (t*gridScaling(1)-worldCenter(1))*v*c;
 
                 % Find the radius from the center of the bubble
                 r = ((x-xs)^2 + y^2 + z^2)^(1/2);
@@ -70,3 +70,3 @@
                 % Add alcubierre term to dxdt
                 metric.tensor{1,2}(t,i,j,k) = -v*fs;
-                metric.tensor{2,1}(t,i,j,k) = metric.tensor{1,2}(t,i,k,k);
+                metric.tensor{2,1}(t,i,j,k) = metric.tensor{1,2}(t,i,j,k);
```

---

## Offer

We are happy to submit these as GitHub issues and/or pull requests in whatever
form the maintainers prefer — three separate small PRs (one per bug), a single
combined patch, or issues only for you to fix as you see fit. We can also share
the exact Octave reproduction scripts. Just let us know the preferred workflow.
