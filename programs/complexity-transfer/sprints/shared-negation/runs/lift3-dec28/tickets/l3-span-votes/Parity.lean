import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Nat.Choose.Sum

namespace VoteParity

open Module Submodule Finset

def budget (n r : ℕ) : ℕ := ∑ i ∈ range r, n.choose i

theorem pascal (n r : ℕ) : budget (n+1) (r+1) = budget n r + budget n (r+1) := by
  unfold budget
  rw [sum_range_succ', sum_range_succ' (fun i => Nat.choose n i)]
  simp [Nat.choose_succ_succ, sum_add_distrib, Nat.succ_eq_add_one, add_assoc]

theorem start (r : ℕ) : budget 0 (r+1) = 1 := by
  unfold budget
  rw [sum_range_succ']
  simp

variable {K V : Type} [Field K] [AddCommGroup V] [Module K V]
variable (answer : Submodule K V → ℤ) (row : ℕ → Bool → Submodule K V)

/-- Number of accepted even words minus number of accepted odd words.
    Each bit adds one of two given subspaces to the accumulating span. -/
def gap : ℕ → Submodule K V → ℤ
  | 0, S => answer S
  | n+1, S => gap n (S ⊔ row n false) - gap n (S ⊔ row n true)

variable [FiniteDimensional K V]

/-- With n+1 bits the available dimension r controls the full parity coefficient.
    The base S may already include all fixed observations. -/
theorem parity (binary : ∀ S, answer S = 0 ∨ answer S = 1)
    (U : Submodule K V) (sub : ∀ i b, row i b ≤ U)
    (n r : ℕ) (S : Submodule K V) (hs : S ≤ U)
    (cap : finrank K U ≤ finrank K S + r) :
    |gap answer row (n+1) S| ≤ (budget n r : ℤ) := by
  induction n generalizing S r
  all_goals cases r
  case zero.zero | succ.zero =>
    have hu : S = U := Submodule.eq_of_le_of_finrank_le hs (by simpa using cap)
    subst S
    rw [gap, sup_eq_left.mpr (sub _ false), sup_eq_left.mpr (sub _ true), sub_self,
      abs_zero]
    exact Int.natCast_nonneg _
  case zero.succ r =>
    rw [start, gap, gap, gap]
    rcases binary (S ⊔ row 0 false) with h | h <;>
      rcases binary (S ⊔ row 0 true) with j | j <;> rw [h, j] <;> decide
  case succ.succ n ih r =>
    rw [gap, pascal]
    by_cases e : S ⊔ row (n+1) false = S ⊔ row (n+1) true
    · rw [e, sub_self, abs_zero]
      exact Int.natCast_nonneg _
    have step (i : ℕ) (b : Bool) : S ⊔ row i b ≤ U := sup_le hs (sub i b)
    have mono (i : ℕ) (b : Bool) : finrank K S ≤ finrank K ↥(S ⊔ row i b) :=
      Submodule.finrank_mono le_sup_left
    have strict (i : ℕ) (ne : S ⊔ row i false ≠ S ⊔ row i true) :
        finrank K S < finrank K ↥(S ⊔ row i false) ∨
        finrank K S < finrank K ↥(S ⊔ row i true) := by
      by_cases h : S = S ⊔ row i false
      · right
        exact finrank_lt_finrank_of_lt (lt_of_le_of_ne le_sup_left
          (fun h' => ne (h.symm.trans h')))
      · left
        exact finrank_lt_finrank_of_lt (lt_of_le_of_ne le_sup_left h)
    refine (abs_sub _ _).trans ?_
    have both := strict (n+1) e
    have hm := mono (n+1) false
    have := mono (n+1) true
    rcases both with h | h
    · have a := ih r _ (step (n+1) false) (by omega)
      have b := ih (r+1) _ (step (n+1) true) (by omega)
      omega
    · have a := ih (r+1) _ (step (n+1) false) (by omega)
      have b := ih r _ (step (n+1) true) (by omega)
      omega

/-- If C is the exterior span and a family of k remaining vectors
    suffices to include every row choice, at most k dimensions remain. -/
theorem residual {ι : Type} [Fintype ι] (C : Submodule K V) (x : ι → V)
    (U : Submodule K V) (fit : U ≤ C ⊔ span K (Set.range x)) :
    finrank K U ≤ finrank K C + Fintype.card ι := by
  have h := Submodule.finrank_mono fit
  have he := Submodule.finrank_sup_add_finrank_inf_eq C (span K (Set.range x))
  classical
  have h' : finrank K (span K (Set.range x)) ≤ Fintype.card ι :=
    (finrank_span_le_card _).trans (by convert Fintype.card_range_le x; rw [Set.toFinset_card])
  omega

#print axioms pascal
#print axioms start
#print axioms parity
#print axioms residual
end VoteParity
