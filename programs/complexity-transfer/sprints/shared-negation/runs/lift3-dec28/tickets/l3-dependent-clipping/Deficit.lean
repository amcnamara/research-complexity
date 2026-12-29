import Mathlib.Data.Finset.Prod
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Defs
import Mathlib.Tactic.Linarith

namespace DependentClipping

/-- After multiplying expectations by a common denominator, row losses
telescope even if the failed and successful laws differ. -/
theorem rowLoss (top failed : ℕ → ℕ) (e n : ℕ)
    (hstep : ∀ i < n, top (i+1) ≤ failed i + e)
    (hle : ∀ i < n, failed i ≤ top i) :
    (∑ i ∈ Finset.range n, (top i - failed i)) + top n ≤ top 0 + n * e := by
  induction n with
  | zero => simp
  | succ n ih =>
    have prev := ih (fun i hi => hstep i (by omega)) (fun i hi => hle i (by omega))
    rw [Finset.sum_range_succ, Nat.succ_mul]
    have low := hle n (by omega)
    have high := hstep n (by omega)
    omega

/-- On good columns, the suppressed word and the small deficit recover
the strictly varying reference. -/
theorem countWords {ι : Type} (good : Finset ι) (words : Finset ℕ)
    (ref actual : ι → ℕ) (d : ℕ)
    (unique : Set.InjOn ref ↑good)
    (present : ∀ i ∈ good, actual i ∈ words)
    (lo : ∀ i ∈ good, actual i ≤ ref i)
    (hi : ∀ i ∈ good, ref i - actual i < d) :
    good.card ≤ words.card * d := by
  have sub : good.card ≤ (words ×ˢ Finset.range d).card := by
    apply Finset.card_le_card_of_injOn (fun i => (actual i, ref i - actual i))
    · intro i h
      exact Finset.mem_product.mpr ⟨present i h, Finset.mem_range.mpr (hi i h)⟩
    · intro i h j k eq
      apply unique h k
      have li := lo i h
      have lj := lo j k
      change (actual i, ref i - actual i) = (actual j, ref j - actual j) at eq
      rw [Prod.mk.injEq] at eq
      omega
  simpa only [Finset.card_product, Finset.card_range] using sub

#print axioms rowLoss
#print axioms countWords
end DependentClipping
