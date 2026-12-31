import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace GroupedVariation

/-- A cover by L local certificates, h blocks each of at most s physical rows. -/
theorem unionBound {I J K : Type} [DecidableEq I] (classes : Finset K)
    (chosen : K → Finset J) (rows : K → J → Finset I)
    (L h s : ℕ) (hc : classes.card ≤ L)
    (hb : ∀ k ∈ classes, (chosen k).card ≤ h)
    (hr : ∀ k ∈ classes, ∀ j ∈ chosen k, (rows k j).card ≤ s) :
    (classes.biUnion fun k => (chosen k).biUnion (rows k)).card ≤ L * (h*s) := by
  refine (Finset.card_biUnion_le_card_mul _ _ (h*s) ?_).trans (Nat.mul_le_mul_right _ hc)
  intro k hk
  exact (Finset.card_biUnion_le_card_mul _ _ s (hr k hk)).trans
    (Nat.mul_le_mul_right _ (hb k hk))

/-- If a grouped coordinate is nonzero after readout, some original row pays. -/
theorem rawHit {I : Type} (block : Finset I) (x : I → ℝ)
    (readout : ℝ → ℝ) (hz : readout 0 = 0)
    (h : readout (∑ i ∈ block, x i) ≠ 0) : ∃ i ∈ block, x i ≠ 0 := by
  by_contra! hn
  exact h ((congrArg readout (Finset.sum_eq_zero hn)).trans hz)

/-- One combined set of marks works even though each contact chooses its class. -/
theorem combine {I J K U : Type} [DecidableEq I] (classes : Finset K)
    (chosen : K → Finset J) (rows : K → J → Finset I)
    (assign : U → K) (covers : ∀ u, assign u ∈ classes)
    (x : U → I → ℝ) (readout : K → ℝ → ℝ) (hz : ∀ k, readout k 0 = 0)
    (hit : ∀ u, ∃ j ∈ chosen (assign u),
      readout (assign u) (∑ i ∈ rows (assign u) j, x u i) ≠ 0) :
    ∀ u, ∃ i ∈ classes.biUnion (fun k => (chosen k).biUnion (rows k)), x u i ≠ 0 := by
  intro u
  obtain ⟨j, hj, paid⟩ := hit u
  obtain ⟨i, hi, hn⟩ := rawHit _ _ _ (hz (assign u)) paid
  exact ⟨i, Finset.mem_biUnion.mpr ⟨_, covers u,
    Finset.mem_biUnion.mpr ⟨j, hj, hi⟩⟩, hn⟩

/-- The envelope obstruction works also after clipping negative coordinates. -/
theorem envelope (e total approx : ℝ) (he : 2*e < 1) (h : 1 ≤ total)
    (ha : total - e ≤ approx) : e < approx := by linarith

/-- The thinning bound in a passing fraction of at least a tenth. -/
theorem budget (u t z : ℝ) (ht : 1 ≤ t) (hz : 1 ≤ z)
    (h : u / 10 ≤ 1 + 4*t*z) : u ≤ 50*t*z := by
  have h1 : 1 ≤ t*z := one_le_mul_of_one_le_of_one_le ht hz
  linarith

#print axioms unionBound
#print axioms rawHit
#print axioms combine
#print axioms envelope
#print axioms budget
end GroupedVariation

namespace GroupedVariation

/-- A single selected core pattern gates the entire tail, at every price. -/
theorem selected {I J : Type} [DecidableEq I] (S : Finset I) (T : Finset J)
    (a : I) (ha : a ∈ S) (core : I → ℝ) (tail : J → ℝ) :
    (∑ r ∈ S, ((if r = a then core r else 0) +
      ∑ i ∈ T, if r = a then tail i else 0)) = core a + ∑ i ∈ T, tail i := by
  rw [Finset.sum_eq_single_of_mem a ha]
  · simp
  · intro r _ hr
    simp [hr]

/-- Pattern subsets on a fixed block of size at most s. -/
theorem subsets {I : Type} (S : Finset I) (s : ℕ) (hs : S.card ≤ s) :
    S.powerset.card ≤ 2^s := by
  rw [Finset.card_powerset]
  exact Nat.pow_le_pow_right (by decide) hs

#print axioms selected
#print axioms subsets
end GroupedVariation
