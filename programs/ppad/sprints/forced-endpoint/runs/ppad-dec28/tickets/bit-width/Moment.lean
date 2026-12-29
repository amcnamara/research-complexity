import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Matrix.Rank
import Mathlib.Tactic.NormNum

/- Each split centre marks one incident edge and one of its two ends.
   An edge marked by both centres uses a single common selector. -/
namespace Moment
open Finset

variable {E : Type} [Fintype E] [DecidableEq E]

def hits (marks : E → Bool → Bool) (d : E → Bool) :=
  ∑ e, (marks e (d e)).toNat

def count (marks : E → Bool → Bool) :=
  ∑ e, ((marks e false).toNat + (marks e true).toNat)

lemma one_edge (l r : Bool) :
    (1/2 : ℚ) ^ l.toNat + (1/2 : ℚ) ^ r.toNat ≤
    2 * (3/4 : ℚ) ^ (l.toNat + r.toNat) := by
  cases l <;> cases r <;> norm_num [Bool.toNat]

theorem moment (marks : E → Bool → Bool) :
    (∑ d : E → Bool, (1/2 : ℚ) ^ hits marks d) ≤
    2 ^ Fintype.card E * (3/4 : ℚ) ^ count marks := by
  let f : E → Bool → ℚ := fun e b => (1/2 : ℚ) ^ (marks e b).toNat
  let g : E → ℚ := fun e =>
    2 * (3/4 : ℚ) ^ ((marks e false).toNat + (marks e true).toNat)
  calc
    _ = ∑ d : E → Bool, ∏ e, f e (d e) := by
      simp only [hits, f, prod_pow_eq_pow_sum]
    _ = ∏ e, ∑ b, f e b := (Fintype.prod_sum f).symm
    _ ≤ ∏ e, g e := by
      apply prod_le_prod
      · intro e _
        exact sum_nonneg fun b _ => pow_nonneg (by norm_num : (0:ℚ) ≤ 1/2) _
      · intro e _
        rw [Fintype.sum_bool, add_comm]
        exact one_edge _ _
    _ = _ := by simp only [g, prod_mul_distrib, prod_const, card_univ,
                            prod_pow_eq_pow_sum, count]

/-- Pick one supported cell per occupied block. Soundness forces the
    two crossed cells from different blocks to vanish. One cut index
    suffices as the intermediate dimension in the resulting product. -/
theorem occupied {X Y I B K : Type} [Fintype I] [Fintype B] [Field K]
    (a : X → B → K) (b : B → Y → K) (x : I → X) (y : I → Y)
    (diag : ∀ i, (∑ t, a (x i) t * b t (y i)) ≠ 0)
    (off : ∀ i j, i ≠ j → (∑ t, a (x i) t * b t (y j)) = 0) :
    Fintype.card I ≤ Fintype.card B := by
  classical
  let w := fun i => ∑ t, a (x i) t * b t (y i)
  let L : Matrix I B K := fun i t => (w i)⁻¹ * a (x i) t
  let R : Matrix B I K := fun t i => b t (y i)
  have h : L * R = 1 := by
    ext i j
    rw [Matrix.mul_apply, Matrix.one_apply]
    simp only [L, R, mul_assoc, ← Finset.mul_sum]
    by_cases hij : i = j
    · subst j
      rw [if_pos rfl]
      exact inv_mul_cancel₀ (diag i)
    · rw [off i j hij, mul_zero, if_neg hij]
  calc
    _ = (1 : Matrix I I K).rank := Matrix.rank_one.symm
    _ = (L * R).rank := by rw [h]
    _ ≤ L.rank := Matrix.rank_mul_le_left L R
    _ ≤ _ := L.rank_le_card_width

#print axioms moment
#print axioms occupied
end Moment
