import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Tactic.Ring

/-! One parameter for a finite family of exact ray tests.
The first argument of a wire is the scale, the second the distance along a ray.
A DAG can reuse a derivation of Built at every fan-out. No size claim is made here. -/

open Filter
open scoped Topology
namespace RestrictionCheck

inductive Built : (ℝ → ℝ → ℝ) → Prop where
  | price (a b : ℝ) : Built (fun _ t => a + t * b)
  | radius (r : ℝ → ℝ) (b : ℝ) (hr : ∀ᶠ t in 𝓝[>] (0 : ℝ), r t = t * b) :
      Built (fun e t => e * r t)
  | scale (k : ℝ) {f} : Built f → Built (fun e t => k * f e t)
  | plus {f g} : Built f → Built g → Built (fun e t => f e t + g e t)
  | comp {f g} : Built f → Built g → Built (fun e t => max (f e t) (g e t))

private theorem pos : ∀ᶠ t in 𝓝[>] (0 : ℝ), 0 < t := self_mem_nhdsWithin

private theorem strict {a b : ℝ} (h : a < b) (u v : ℝ) :
    ∀ᶠ t in 𝓝[>] (0 : ℝ), a + t * u < b + t * v := by
  have L : Continuous (fun t : ℝ => a + t * u) :=
    continuous_const.add (continuous_id.mul continuous_const)
  have R : Continuous (fun t : ℝ => b + t * v) :=
    continuous_const.add (continuous_id.mul continuous_const)
  exact eventually_nhdsWithin_of_eventually_nhds
    (L.continuousAt.eventually_lt R.continuousAt (by simpa using h))

theorem exactRay {f} (hf : Built f) :
    ∃ (a : ℝ) (s : ℝ → ℝ), Continuous s ∧
      ∀ e, ∀ᶠ t in 𝓝[>] (0 : ℝ), f e t = a + t * s e := by
  induction hf with
  | price a b => exact ⟨a, fun _ => b, continuous_const, fun _ => Eventually.of_forall fun _ => rfl⟩
  | radius r b hr =>
    refine ⟨0, fun e => e * b, continuous_id.mul continuous_const, fun e => ?_⟩
    filter_upwards [hr] with t ht
    rw [ht]
    ring
  | scale k _ ih =>
    obtain ⟨a, s, hs, H⟩ := ih
    refine ⟨k*a, fun e => k * s e, continuous_const.mul hs, fun e => ?_⟩
    filter_upwards [H e] with t ht
    rw [ht]
    ring
  | plus _ _ ih ig =>
    obtain ⟨a, s, hs, H⟩ := ih
    obtain ⟨b, u, hu, I⟩ := ig
    refine ⟨a+b, fun e => s e + u e, hs.add hu, fun e => ?_⟩
    filter_upwards [H e, I e] with t ht it
    rw [ht, it]
    ring
  | comp _ _ ih ig =>
    obtain ⟨a, s, hs, H⟩ := ih
    obtain ⟨b, u, hu, I⟩ := ig
    rcases lt_trichotomy a b with h | h | h
    · refine ⟨b, u, hu, fun e => ?_⟩
      filter_upwards [H e, I e, strict h (s e) (u e)] with t ht it lt
      rw [ht, it, max_eq_right lt.le]
    · subst b
      refine ⟨a, fun e => max (s e) (u e), hs.max hu, fun e => ?_⟩
      filter_upwards [H e, I e, pos] with t ht it pt
      rw [ht, it, max_add_add_left, mul_max_of_nonneg _ _ pt.le]
    · refine ⟨a, s, hs, fun e => ?_⟩
      filter_upwards [H e, I e, strict h (u e) (s e)] with t ht it lt
      rw [ht, it, max_eq_left lt.le]

/-- If the discrepancy persists down the ray at scale zero, it persists down
the ray at every sufficiently small positive scale. The ray length can vary. -/
theorem preserve {f} (hf : Built f)
    (h : ∀ᶠ t in 𝓝[>] (0 : ℝ), f 0 t ≠ 0) :
    ∀ᶠ e in 𝓝[>] (0 : ℝ), ∀ᶠ t in 𝓝[>] (0 : ℝ), f e t ≠ 0 := by
  obtain ⟨a, s, hs, H⟩ := exactRay hf
  by_cases ha : a = 0
  · subst a
    have hn : s 0 ≠ 0 := by
      obtain ⟨t, ht, ne⟩ := ((H 0).and h).exists
      intro bad
      exact ne (by simp [ht, bad])
    filter_upwards [eventually_nhdsWithin_of_eventually_nhds
      (hs.continuousAt.eventually_ne hn)] with e he
    filter_upwards [H e, pos] with t ht pt
    rw [ht, zero_add]
    exact mul_ne_zero pt.ne' he
  · apply Eventually.of_forall
    intro e
    have C : Continuous (fun t : ℝ => a + t * s e) :=
      continuous_const.add (continuous_id.mul continuous_const)
    have E : ∀ᶠ t in 𝓝 (0 : ℝ), a + t * s e ≠ 0 :=
      C.continuousAt.eventually_ne (by simpa using ha)
    filter_upwards [H e, eventually_nhdsWithin_of_eventually_nhds E] with t ht ne
    exact ht.symm ▸ ne

theorem commonScale {ι : Type} [Finite ι] (f : ι → ℝ → ℝ → ℝ)
    (build : ∀ i, Built (f i))
    (old : ∀ i, ∀ᶠ t in 𝓝[>] (0 : ℝ), f i 0 t ≠ 0) :
    ∃ e : ℝ, 0 < e ∧ ∀ i, ∀ᶠ t in 𝓝[>] (0 : ℝ), f i e t ≠ 0 := by
  have H : ∀ᶠ e in 𝓝[>] (0 : ℝ), ∀ i, ∀ᶠ t in 𝓝[>] (0 : ℝ), f i e t ≠ 0 :=
    eventually_all.mpr fun i => preserve (build i) (old i)
  exact (pos.and H).exists

#print axioms exactRay
#print axioms preserve
#print axioms commonScale
end RestrictionCheck
