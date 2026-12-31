import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

namespace ChangingSpaces
open Module Submodule

-- It suffices to work in the finite span of the readings along one path.
variable {E : Type*} [AddCommGroup E] [Module ℝ E] [FiniteDimensional ℝ E]

noncomputable def extra (U V : Submodule ℝ E) : ℕ :=
  finrank ℝ ↥(U ⊔ V) - finrank ℝ V

theorem enlarge (U : Submodule ℝ E) {V W : Submodule ℝ E} (inc : V ≤ W) :
    finrank ℝ ↥(U ⊔ W) ≤ finrank ℝ W + extra U V := by
  have eq := (U ⊔ V).finrank_sup_add_finrank_inf_eq W
  rw [sup_assoc, sup_eq_right.mpr inc] at eq
  have low := finrank_mono (show V ≤ (U ⊔ V) ⊓ W from le_inf le_sup_right inc)
  unfold extra
  omega

theorem step (A X W Y Z : Submodule ℝ E) :
    extra (Y ⊔ Z) A ≤ extra (X ⊔ W) A + extra Z W + extra Y (X ⊔ Z) := by
  let V := (X ⊔ W) ⊔ A
  have hx : X ≤ V := le_sup_of_le_left le_sup_left
  have hw : W ≤ V := le_sup_of_le_left le_sup_right
  have ha : A ≤ V := le_sup_right
  have h1 := enlarge Z hw
  have h2 := enlarge Y (show X ⊔ Z ≤ Z ⊔ V from
    sup_le (le_sup_of_le_right hx) le_sup_left)
  have h3 := finrank_mono (show (Y ⊔ Z) ⊔ A ≤ Y ⊔ (Z ⊔ V) from
    sup_le (sup_le le_sup_left (le_sup_of_le_right le_sup_left))
      (le_sup_of_le_right (le_sup_of_le_right ha)))
  change finrank ℝ ↥((Y ⊔ Z) ⊔ A) - finrank ℝ A ≤
    finrank ℝ V - finrank ℝ A + extra Z W + extra Y (X ⊔ Z)
  omega

theorem path (X W : ℕ → Submodule ℝ E) (n : ℕ) :
    extra (X n) (W 0) ≤ extra (X 0) (W 0) + ∑ j ∈ Finset.range n,
      (extra (W (j+1)) (W j) + extra (X (j+1)) (X j ⊔ W (j+1))) := by
  have aux : extra (X n ⊔ W n) (W 0) ≤ extra (X 0) (W 0) + ∑ j ∈ Finset.range n,
      (extra (W (j+1)) (W j) + extra (X (j+1)) (X j ⊔ W (j+1))) := by
    induction n with
    | zero =>
      unfold extra
      rw [sup_assoc, show W 0 ⊔ W 0 = W 0 from sup_eq_right.mpr le_rfl,
        Finset.range_zero, Finset.sum_empty, Nat.add_zero]
    | succ n ih =>
      rw [Finset.sum_range_succ]
      have h := step (W 0) (X n) (W n) (X (n+1)) (W (n+1))
      omega
  refine le_trans ?_ aux
  unfold extra
  have inc : X n ⊔ W 0 ≤ (X n ⊔ W n) ⊔ W 0 :=
    sup_le (le_sup_of_le_left le_sup_left) le_sup_right
  exact Nat.sub_le_sub_right (finrank_mono inc) _

-- Grant the entire history H of targets at every step. The outside
-- increments can be charged using only the preceding state and next target.
theorem history (X W : ℕ → Submodule ℝ E) (H : Submodule ℝ E)
    (n : ℕ) (covers : ∀ j, j ≤ n → W j ≤ H) :
    extra (X n) H ≤ extra (X 0) (W 0) + ∑ j ∈ Finset.range n,
      extra (X (j+1)) (X j ⊔ W (j+1)) := by
  induction n with
  | zero =>
    have h := enlarge (X 0) (covers 0 le_rfl)
    rw [Finset.range_zero, Finset.sum_empty, Nat.add_zero]
    change finrank ℝ ↥(X 0 ⊔ H) - finrank ℝ H ≤ extra (X 0) (W 0)
    omega
  | succ n ih =>
    have prior := ih (fun j hj => covers j (Nat.le_succ_of_le hj))
    have add := enlarge (X (n+1)) (show X n ⊔ W (n+1) ≤ X n ⊔ H from
      sup_le le_sup_left (le_sup_of_le_right (covers (n+1) le_rfl)))
    have inc := finrank_mono (show X (n+1) ⊔ H ≤ X (n+1) ⊔ (X n ⊔ H) from
      sup_le le_sup_left (le_sup_of_le_right le_sup_right))
    rw [Finset.sum_range_succ]
    unfold extra at *
    omega

-- Count only directions readable from the final graph and in the target
-- history, modulo the directions already in the initial target.
theorem retained (X P W H : Submodule ℝ E) (r B : ℕ)
    (initial : P ≤ W) (total : W ≤ H)
    (localCost : 2*r ≤ extra X P) (outside : extra X H ≤ B) :
    2*r ≤ B + (finrank ℝ ↥(X ⊓ W) - finrank ℝ ↥(X ⊓ P))
      + (finrank ℝ ↥(X ⊓ H) - finrank ℝ ↥(X ⊓ W)) := by
  have a := X.finrank_sup_add_finrank_inf_eq P
  have b := X.finrank_sup_add_finrank_inf_eq H
  have c := finrank_mono (show X ⊓ P ≤ X ⊓ W from
    le_inf inf_le_left (le_trans inf_le_right initial))
  have e := finrank_mono (show X ⊓ W ≤ X ⊓ H from
    le_inf inf_le_left (le_trans inf_le_right total))
  unfold extra at *
  omega

#print axioms enlarge
#print axioms step
#print axioms path
#print axioms history
#print axioms retained
end ChangingSpaces
