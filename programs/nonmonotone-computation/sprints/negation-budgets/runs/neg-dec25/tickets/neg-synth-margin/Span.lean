import Std

/- Sampled weights in a central corridor. X can be taken to be the
   subtype of words in the corridor. Only threshold cuts of 2r+f
   are used. The rank need not respect the order on weights. -/
namespace Margin

variable {X : Type} (yes : X → Prop) (wt rank : X → Nat)

def uncovered (v : Nat) : Prop :=
  ∀ x y, yes x → ¬yes y → wt y ≤ v → v ≤ wt x → rank y ≤ rank x

open Classical in
noncomputable def score (i : Nat) (x : X) : Prop :=
  2*i+1 ≤ 2*rank x + (if yes x then 1 else 0)

/-- The ith odd score cut is tested on span i. A failure forces
    the lower bound on all later yes ranks to rise by one. -/
theorem span {K e : Nat} (v : Nat → Nat)
    (pos : 0 < K) (bound : ∀ x, rank x < K)
    (clean : ∀ i, 0 < i → i < K → uncovered yes wt rank (v i))
    (step : ∀ i, i < K → v i + e ≤ v (i+1)) :
    ∃ i, i < K ∧ v i + e ≤ v (i+1) ∧
      ∀ x, v i ≤ wt x → wt x ≤ v (i+1) → (score yes rank i x ↔ yes x) := by
  classical
  apply Classical.byContradiction
  intro bad
  have progress : ∀ i, i ≤ K → ∀ x, yes x → v i ≤ wt x → i ≤ rank x := by
    intro i
    induction i with
    | zero => intros; exact Nat.zero_le _
    | succ i ih =>
      intro hi x hx hv
      by_cases done : i + 1 ≤ rank x
      · exact done
      have ceiling : ∀ y, ¬yes y → wt y ≤ v (i+1) → rank y ≤ i := by
        intro y hy h
        have small := bound x
        by_cases last : i+1 = K
        · have := bound y
          omega
        have := clean (i+1) (by omega) (by omega) x y hx hy h hv
        omega
      exfalso
      apply bad
      refine ⟨i, hi, step i hi, ?_⟩
      intro y lo up
      unfold score
      by_cases h : yes y
      · have := ih (by omega) y h lo
        simp only [if_pos h]
        exact iff_of_true (by omega) h
      · have := ceiling y h up
        simp only [if_neg h]
        exact iff_of_false (by omega) h
  apply bad
  refine ⟨K-1, by omega, step _ (by omega), ?_⟩
  intro x lo _
  unfold score
  have hh := bound x
  by_cases h : yes x
  · have := progress (K-1) (by omega) x h lo
    simp only [if_pos h]
    exact iff_of_true (by omega) h
  · simp only [if_neg h]
    exact iff_of_false (by omega) h

#print axioms span
end Margin
