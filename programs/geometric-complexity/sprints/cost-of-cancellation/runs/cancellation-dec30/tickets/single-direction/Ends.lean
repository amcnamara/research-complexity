import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/- Finite steps of the one-direction reduction. -/
namespace SingleDirection

/-- The optimizer column for a representative still has zero slack at
any row whose support is included in that of the representative. -/
theorem sameContact {I : Type} [Fintype I] (f g c : I → ℝ)
    (hf : ∀ i, 0 ≤ f i) (hc : ∀ i, 0 ≤ c i)
    (hs : ∀ i, f i = 0 → g i = 0) (hz : ∑ i, f i * c i = 0) :
    ∑ i, g i * c i = 0 := by
  have z := (Finset.sum_eq_zero_iff_of_nonneg
    (fun i _ => mul_nonneg (hf i) (hc i))).mp hz
  apply Finset.sum_eq_zero
  intro i hi
  rcases mul_eq_zero.mp (z i hi) with h | h
  · rw [hs i h, zero_mul]
  · rw [h, mul_zero]

/-- Given a uniform lower margin on the signed axial price and a
transverse upper bound, sufficiently deep labels cannot maximize. -/
theorem exclude (margin cost depth price offset : ℝ)
    (hm : 0 < margin) (hp : margin ≤ price) (hc : offset ≤ cost)
    (hd : 0 ≤ depth) (h : cost / margin < depth) :
    offset - price * depth < 0 := by
  have hh := (div_lt_iff₀ hm).mp h
  have hh' := mul_le_mul_of_nonneg_right hp hd
  linarith

/-- One lower bound for the sum caps every individual evaluation below. -/
theorem oneCut {I : Type} [Fintype I] (a u : I → ℝ) (l : ℝ)
    (h : l ≤ ∑ i, a i) (hu : ∀ i, a i ≤ u i) (j : I) :
    l - (∑ i, u i) + u j ≤ a j := by
  have hj : u j - a j ≤ ∑ i, (u i - a i) :=
    Finset.single_le_sum (f := fun i => u i - a i)
      (fun i _ => sub_nonneg.mpr (hu i)) (Finset.mem_univ j)
  rw [Finset.sum_sub_distrib] at hj
  linarith

/-- The support deficit of the hull in (7) is a minimum. -/
theorem deficit (a b p q : ℝ) :
    a + b - max (p + b) (a + q) = min (a-p) (b-q) := by
  rcases le_total (p+b) (a+q) with h | h
  · rw [max_eq_right h, min_eq_right (by linarith : b-q ≤ a-p)]
    linarith
  · rw [max_eq_left h, min_eq_left (by linarith : a-p ≤ b-q)]
    linarith

/-- The equations for the same two chosen lifts (all columns B)
at all rows W imply one paired slack equation. Each side supplies the
dual factors for its bounded outer at every price, even off its patch. -/
theorem commonColumns {W B I J : Type} [Fintype I] [Fintype J]
    (a b p q : W → ℝ) (u v e : W → B → ℝ)
    (f : W → I → ℝ) (g : W → J → ℝ) (c : B → I → ℝ) (d : B → J → ℝ)
    (hp : ∀ w, p w ≤ a w) (hq : ∀ w, q w ≤ b w)
    (cover : ∀ w, p w = a w ∨ q w = b w)
    (proj : ∀ w x, e w x = u w x + v w x)
    (ha : ∀ w x, ∑ i, f w i * c x i = a w - u w x)
    (hb : ∀ w x, ∑ j, g w j * d x j = b w - v w x) :
    ∀ w x, (∑ i, f w i * c x i) + (∑ j, g w j * d x j) =
      max (p w + b w) (a w + q w) - e w x := by
  intro w x
  rw [ha, hb, proj]
  have h := deficit (a w) (b w) (p w) (q w)
  rcases cover w with h₁ | h₂
  · rw [h₁, sub_self, min_eq_left (sub_nonneg.mpr (hq w))] at h
    rw [h₁]
    linarith
  · rw [h₂, sub_self, min_eq_right (sub_nonneg.mpr (hp w))] at h
    rw [h₂]
    linarith

/-- At one group, arbitrary axial motion has a finite support bound
exactly when the projected imbalance has zero axial component. -/
theorem freeAxis (c drift : ℝ) :
    (∃ m : ℝ, ∀ t : ℝ, c - t * drift ≤ m) ↔ drift = 0 := by
  constructor
  · rintro ⟨m, h⟩
    by_contra hd
    specialize h ((c - m - 1) / drift)
    rw [div_mul_cancel₀ _ hd] at h
    linarith
  · rintro rfl
    exact ⟨c, fun t => by simp⟩

#print axioms freeAxis
#print axioms sameContact
#print axioms exclude
#print axioms oneCut
#print axioms deficit
#print axioms commonColumns

end SingleDirection
