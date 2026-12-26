import Mathlib.Data.Fintype.Pi
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Ring

/-!
A slot is a choice of stage, layer and odd cut. Its circuit may depend
on any pairs except the one at its own stage. Swap this pair with an
additional sample to get the weighted premise of RecountCheck.separate.
-/
namespace RecountCheck

open Finset Function

variable {I P A J : Type*} [DecidableEq I]

def exchange (i : I) : ((I → P) × P) ≃ ((I → P) × P) where
  toFun z := (update z.1 i z.2, z.1 i)
  invFun z := (update z.1 i z.2, z.1 i)
  left_inv z := by simp
  right_inv z := by simp

variable [Fintype I]

noncomputable def mass (w : P → ℝ) (z : (I → P) × P) :=
  (∏ i, w (z.1 i)) * w z.2

lemma invariant (i : I) (w : P → ℝ) (z : (I → P) × P) :
    mass w (exchange i z) = mass w z := by
  have aux : (∏ a ∈ univ.erase i, w (update z.1 i z.2 a)) =
      ∏ a ∈ univ.erase i, w (z.1 a) :=
    prod_congr rfl fun a ha => by rw [update_of_ne (mem_erase.mp ha).1]
  change (∏ a, w (update z.1 i z.2 a)) * w (z.1 i) = (∏ a, w (z.1 a)) * w z.2
  rw [← prod_erase_mul _ (fun a => w (update z.1 i z.2 a)) (mem_univ i),
    ← prod_erase_mul _ (fun a => w (z.1 a)) (mem_univ i), aux, update_self]
  ring

theorem weighted [Fintype P] [Fintype J] [Nonempty P] [Nonempty J] (d : A → P → ℝ) (g : ℝ)
    (pivot : J → I) (choose : J → (I → P) → A)
    (fixed : ∀ j x p, choose j (update x (pivot j) p) = choose j x)
    (budget : ∀ x, Fintype.card J * g ≤ ∑ j, d (choose j x) (x (pivot j)))
    (w : P → ℝ) (hw : ∀ p, 0 < w p) :
    ∃ a, g * ∑ p, w p ≤ ∑ p, w p * d a p := by
  by_contra! bad
  have hneg (a : A) : ∑ p, w p * (d a p - g) < 0 := by
    simp_rw [mul_sub]
    rw [sum_sub_distrib, ← sum_mul, mul_comm _ g]
    exact sub_neg.mpr (bad a)
  let row := fun (j : J) (z : (I → P) × P) =>
    mass w z * (d (choose j z.1) (z.1 (pivot j)) - g)
  have negative (j : J) : ∑ z, row j z < 0 := by
    rw [← (exchange (pivot j)).sum_comp (row j)]
    have changeVar (z : (I → P) × P) : row j (exchange (pivot j) z) =
        (∏ i, w (z.1 i)) * (w z.2 * (d (choose j z.1) z.2 - g)) := by
      unfold row
      rw [invariant]
      simp only [exchange, Equiv.coe_fn_mk, fixed, update_self, mass, mul_assoc]
    simp_rw [changeVar]
    rw [Fintype.sum_prod_type]
    apply sum_neg _ univ_nonempty
    intro x _
    dsimp only
    rw [← mul_sum]
    exact mul_neg_of_pos_of_neg (prod_pos fun _ _ => hw _) (hneg _)
  have harm : ∑ j, ∑ z, row j z < 0 := sum_neg (fun j _ => negative j) univ_nonempty
  rw [sum_comm] at harm
  refine (not_le.mpr harm) (sum_nonneg fun z _ => ?_)
  unfold row
  rw [← mul_sum, sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul]
  exact mul_nonneg (mul_nonneg (prod_nonneg fun _ _ => (hw _).le) (hw _).le)
    (sub_nonneg.mpr (budget _))

#print axioms invariant
#print axioms weighted

end RecountCheck
