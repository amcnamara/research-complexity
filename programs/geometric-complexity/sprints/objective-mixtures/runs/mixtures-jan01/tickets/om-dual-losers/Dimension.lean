import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DirectDimension
open Finset Module

/-- A first negative integer contradiction on an actual row. -/
theorem impossible (a q v r t : ℝ) (ha : 0 < a) (hq : 0 ≤ q)
    (hv : v ≤ -1) (hr : 0 ≤ r) (upd : t = q*r - a*v)
    (small : |t| < a) : False := by
  have h : a ≤ q*r-a*v := by
    have := mul_le_mul_of_nonneg_left hv ha.le
    linarith [mul_nonneg hq hr]
  exact not_lt.mpr (h.trans (by rw [← upd]; exact le_abs_self t)) small

/-- At a vanishing word, a first nonzero prefix pairing forces zero scale. -/
theorem gone (a y v t : ℝ) (ha : 0 ≤ a) (hy : y = 0)
    (hv : 1 ≤ |v|) (upd : t = y - a*v)
    (small : 0 < a → |t| < a) : a = 0 := by
  by_contra hn
  have h := small (lt_of_le_of_ne ha (Ne.symm hn))
  rw [upd, hy, zero_sub, abs_neg, abs_mul, abs_of_nonneg ha] at h
  exact not_lt.mpr (le_mul_of_one_le_right ha hv) h

/-- Every vector at which a violated sign is zero is paid for by the
earlier directions. Hence the first violation is late on a large contact. -/
theorem late {E : Type*} [AddCommGroup E] [Module ℝ E] [Module.Finite ℝ E] {m h : ℕ}
    (K : Set E) (v : Fin m → E) (w : E → Fin m → ℝ)
    (hs : h ≤ finrank ℝ (Submodule.span ℝ K))
    (he : ∀ x ∈ K, x = ∑ i, w x i • v i) : h ≤ m := by
  classical
  have sub : Submodule.span ℝ K ≤ Submodule.span ℝ (Set.range v) := by
    apply Submodule.span_le.mpr
    intro x hx
    rw [he x hx]
    exact Submodule.sum_mem _ fun i _ => Submodule.smul_mem _ _ (Submodule.subset_span ⟨i, rfl⟩)
  have card := finrank_range_le_card (R := ℝ) v
  rw [Fintype.card_fin] at card
  exact hs.trans ((Submodule.finrank_mono sub).trans card)

/-- A negative value cannot occur among factors of a monic polynomial
with nonnegative lower coefficients. -/
theorem signs {I : Type*} (s : Finset I) (f : I → ℝ) (c : ℕ → ℝ)
    (hc : ∀ i, 0 ≤ c i)
    (hp : ∀ t : ℝ, (∏ j ∈ s, (t + f j)) =
      t^s.card + ∑ i ∈ range s.card, c i * t^i) :
    ∀ j ∈ s, 0 ≤ f j := by
  classical
  intro j hj
  by_contra! hn
  have ht : 0 < -f j := neg_pos.mpr hn
  have hz := hp (-f j)
  rw [prod_eq_zero hj (show -f j + f j = 0 by ring)] at hz
  have hs : 0 ≤ ∑ i ∈ range s.card, c i * (-f j)^i :=
    sum_nonneg fun i _ => mul_nonneg (hc i) (pow_nonneg ht.le i)
  linarith [pow_pos ht s.card]

/-- Enough capacity to transmit bits to a smaller scale, even when
the observed contraction has an additive defect. -/
theorem clip (a b d t : ℝ) (hb : 0 ≤ b)
    (hba : b ≤ a) (ht : 0 ≤ t) (hd : 0 ≤ d) (h : t ≤ a+d) :
    0 ≤ min b t ∧ min b t ≤ t ∧ min b t ≤ b ∧
    t-min b t ≤ a-b+d := by
  refine ⟨le_min hb ht, min_le_right _ _, min_le_left _ _, ?_⟩
  rcases le_total b t with hl | hl
  · rw [min_eq_left hl]
    linarith
  · rw [min_eq_right hl]
    linarith

theorem clean (a b t u : ℝ) (ht : 0 ≤ u)
    (hu : u ≤ t) (lo : u ≤ b) (hi : t-u ≤ a-b) :
    (b = 0 → u = 0) ∧ (b = a → u = t) := by
  constructor <;> intro h <;> linarith

#print axioms impossible
#print axioms gone
#print axioms late
#print axioms signs
#print axioms clip
#print axioms clean
end DirectDimension
