import Mathlib.Combinatorics.SetFamily.Shatter
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Exact counting implications for simultaneously optimal boundary prices. -/
open Finset
namespace BoundaryPersistence

/-- Any minimizer of an aggregate shares all the minima, if jointly attainable. -/
theorem commonMinimum {E X : Type*} (U : Finset E) (f : E → X → ℝ) (x y : X)
    (win : ∀ e ∈ U, ∀ z, f e x ≤ f e z)
    (total : ∑ e ∈ U, f e y ≤ ∑ e ∈ U, f e x) :
    ∀ e ∈ U, ∀ z, f e y ≤ f e z := by
  intro e he z
  apply le_trans _ (win e he z)
  by_contra! h
  exact not_lt.mpr total (sum_lt_sum (fun r hr => win r hr y) ⟨e, he, h⟩)

lemma half (n : ℕ) : 2 * (n : ℝ) ≤ 2 ^ n := by
  suffices ∀ m : ℕ, 2 * ((m + 1 : ℕ) : ℝ) ≤ 2 ^ (m+1) by
    cases n with
    | zero => simp
    | succ m => exact this m
  intro m
  induction m with
  | zero => norm_num
  | succ m ih =>
    rw [pow_succ _ (m+1)]
    push_cast at *
    linarith [(Nat.cast_nonneg (α := ℝ) m)]

/-- On the represented edges of a single rectangle, different sets of active
labels are allowed. The local units are normalized by the number of bank words
and the number of patterns on the shattered labels of that edge. -/
theorem oneRectangle {E : Type*} (edges : Finset E) (u v : ℕ) (d : E → ℕ)
    (mass : E → ℝ) (pairs : #edges ≤ u * v)
    (bounds : ∀ e ∈ edges, mass e * (2:ℝ) ^ (d e + u + v) ≤ d e) :
    ∑ e ∈ edges, mass e ≤ 1/8 := by
  have loc (e) (he : e ∈ edges) : mass e * (2:ℝ) ^ (u + v) ≤ 1/2 := by
    have h := bounds e he
    rw [Nat.add_assoc, pow_add] at h
    apply le_of_mul_le_mul_right _ (show (0:ℝ) < 2 ^ d e by positivity)
    rw [mul_assoc, mul_comm ((2:ℝ) ^ (u+v))]
    linarith [half (d e)]
  have hsum := sum_le_sum loc
  rw [← sum_mul, sum_const, nsmul_eq_mul] at hsum
  have hp : (#edges : ℝ) ≤ (u:ℝ) * v := by exact_mod_cast pairs
  have hx := mul_le_mul (half u) (half v) (by positivity) (by positivity)
  apply le_of_mul_le_mul_right _ (show (0:ℝ) < 2 ^ (u+v) by positivity)
  rw [pow_add] at *
  linarith

/-- Sum the cover once per physical inequality. -/
theorem traceCharge {I : Type*} (slots : Finset I) (trace : ℕ) (mass : I → ℝ)
    (cover : (trace:ℝ) / 4 ≤ ∑ i ∈ slots, mass i)
    (cap : ∀ i ∈ slots, mass i ≤ 1/8) : 2 * trace ≤ #slots := by
  have hs := cover.trans (sum_le_sum cap)
  rw [sum_const, nsmul_eq_mul] at hs
  have : (2:ℝ)*trace ≤ #slots := by linarith
  exact_mod_cast this

/-- Combine the localized signed scores after the per-factor Bessel estimate.
The second moment includes all labels, even at a position with a short trace. -/
theorem localScore {I : Type*} (slots : Finset I) (trace : ℕ) (score : I → ℝ)
    (δ second : ℝ) (hd : δ ≤ 1/2)
    (low : (1-2*δ) * trace / 4 ≤ ∑ i ∈ slots, score i)
    (norm : ∑ i ∈ slots, (max 0 (score i))^2 ≤ second) :
    ((1-2*δ) * trace / 4)^2 ≤ #slots * second := by
  have h0 : 0 ≤ (1-2*δ) * trace / 4 := by
    have h : 0 ≤ 1-2*δ := by linarith
    positivity
  have h1 := low.trans (sum_le_sum (s := slots) fun i _ => le_max_right (0:ℝ) (score i))
  have h2 := sum_mul_sq_le_sq_mul_sq slots (fun _ => (1:ℝ)) (fun i => max 0 (score i))
  simp only [one_mul, one_pow, sum_const, nsmul_eq_mul, mul_one] at h2
  exact (pow_le_pow_left₀ h0 h1 2).trans (h2.trans (mul_le_mul_of_nonneg_left norm (by positivity)))

/-- The family may be encoded using all triples, with a fixed domain of
positions and zeros elsewhere. -/
theorem maskCount {A : Type*} [Fintype A] [DecidableEq A]
    (F : Finset (Finset A)) (limit : ℕ)
    (charge : ∀ s, F.Shatters s → #s ≤ limit) :
    #F ≤ ∑ j ∈ Iic limit, (Fintype.card A).choose j := by
  have le : F.vcDim ≤ limit := by
    unfold vcDim
    refine Finset.sup_le fun s hs => ?_
    exact charge s (mem_shatterer.mp hs)
  apply (card_le_card_shatterer F).trans
  apply card_shatterer_le_sum_vcDim.trans
  exact sum_le_sum_of_subset (Iic_subset_Iic.mpr le)

#print axioms commonMinimum
#print axioms half
#print axioms oneRectangle
#print axioms traceCharge
#print axioms localScore
#print axioms maskCount

end BoundaryPersistence
