import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators

namespace NameMoment

/- T is the empirical type. U remembers the omitted output columns.
   V remembers every target column tested by the equations. -/
variable {X T U V : Type} [Fintype X] [Fintype T] [Fintype U] [Fintype V]

theorem byType (pack : X → T × U × V) (inj : Function.Injective pack)
    (law : T → V → ℝ) (nn : ∀ k v, 0 ≤ law k v) (norm : ∀ k, ∑ v, law k v = 1)
    (mass : X → ℝ) (hm : ∀ x, mass x ≤ law (pack x).1 (pack x).2.2) :
    (∑ x, mass x) ≤ (Fintype.card T : ℝ) * Fintype.card U := by
  classical
  let prob := fun p : T × U × V => law p.1 p.2.2
  calc
    _ ≤ ∑ x, prob (pack x) := Finset.sum_le_sum (fun x _ => hm x)
    _ = ∑ p ∈ Finset.univ.image pack, prob p :=
      (Finset.sum_image (f := prob) (fun _ _ _ _ eq => inj eq)).symm
    _ ≤ ∑ p, prob p := Finset.sum_le_univ_sum_of_nonneg (fun p => nn _ _)
    _ = _ := by
      simp only [Fintype.sum_prod_type, prob, norm]
      simp

/- Independent output rows, possibly with different marginal laws. -/
omit [Fintype T] in
theorem productLaw {K A : Type} [Fintype K] [DecidableEq K] [Fintype A]
    (p : T → K → A → ℝ) (norm : ∀ c i, ∑ a, p c i a = 1) (c : T) :
    ∑ v : K → A, (∏ i, p c i (v i)) = 1 := by
  rw [← Fintype.prod_sum]
  simp [norm]

variable {Ω E : Type} [Fintype Ω] [Fintype E]

/- E is the space of pairs of words. For a concrete print ω, hit is
   the indicator that the specified pair satisfies all retained equations.
   Finite sums also allow conditioning on the initial path. -/
theorem moment (t : ℕ) (w : Ω → ℝ) (hit : Ω → E → ℝ)
    (pack : (Fin t → E) → T × U × V) (inj : Function.Injective pack)
    (law : T → V → ℝ) (nn : ∀ k v, 0 ≤ law k v) (norm : ∀ k, ∑ v, law k v = 1)
    (rowLaw : ∀ x : Fin t → E, (∑ o, w o * ∏ i, hit o (x i))
      ≤ law (pack x).1 (pack x).2.2) :
    (∑ o, w o * (∑ e, hit o e)^t) ≤ (Fintype.card T : ℝ) * Fintype.card U := by
  have powSum (o : Ω) :
      (∑ e, hit o e)^t = ∑ x : Fin t → E, ∏ i, hit o (x i) := by
    simpa using Fintype.prod_sum (fun (_ : Fin t) (e : E) => hit o e)
  simp only [powSum, Finset.mul_sum]
  rw [Finset.sum_comm]
  exact byType pack inj law nn norm _ rowLaw

end NameMoment
#print axioms NameMoment.byType
#print axioms NameMoment.productLaw
#print axioms NameMoment.moment
