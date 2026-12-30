import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixedNorm
open Finset

/-- Taking opposite words removes all affine terms in a mixed reading. -/
theorem corner (x y a b c : ℝ) :
    let f := fun u v => u*v + a*u + b*v + c
    f x y - f (1-x) y - f x (1-y) + f (1-x) (1-y) = (2*x-1)*(2*y-1) := by
  dsimp
  ring

/-- Median price cut in norm.md §5. Index the matched slots by their owners.
All unused prices are zero, so rows in T also charge > t on incident unused slots.
The complement of K in the matched slots is J in the text. -/
theorem medianCut {I : Type*} (rows : Finset I) (a p : I → ℝ)
    (s t : ℝ) (hs : 0 ≤ s)
    (hp : ∀ i ∈ rows, 0 ≤ p i) (ha : ∀ i ∈ rows, p i ≤ a i)
    (below : rows.card ≤ 2 * (rows.filter (fun i => p i ≤ s)).card)
    (above : rows.card ≤ 2 * (rows.filter (fun i => s ≤ p i)).card) :
    ∃ T K : Finset I, T ⊆ rows ∧ K ⊆ rows ∧
      (rows.filter (fun i => 2*t < a i - p i)).card * rows.card ≤
        4*T.card*K.card ∧
      (∀ i ∈ T, t < a i) ∧ (∀ i ∈ T, ∀ j ∈ K, t < a i - p j) := by
  classical
  let H := rows.filter (fun i => 2*t < a i - p i)
  let A := H.filter (fun i => s+t < a i)
  let B := H.filter (fun i => ¬ s+t < a i)
  have part : A.card + B.card = H.card := filter_card_add_filter_neg_card_eq_card ..
  have sub : H ⊆ rows := filter_subset _ _
  by_cases h : H.card ≤ 2*A.card
  · let K := rows.filter (fun i => p i ≤ s)
    refine ⟨A, K, (filter_subset _ _).trans sub, filter_subset _ _, ?_, ?_, ?_⟩
    · calc
        H.card * rows.card ≤ (2*A.card) * (2*K.card) := Nat.mul_le_mul h below
        _ = _ := by ring
    · intro i hi
      have hi' : s+t < a i := (mem_filter.mp hi).2
      linarith
    · intro i hi j hj
      have hi' : s+t < a i := (mem_filter.mp hi).2
      have hj' : p j ≤ s := (mem_filter.mp hj).2
      linarith
  · let T := rows.filter (fun i => s ≤ p i)
    have price : ∀ j ∈ B, p j < s-t := by
      intro j hj
      obtain ⟨hjH, hjA⟩ := mem_filter.mp hj
      have hj' : 2*t < a j - p j := (mem_filter.mp hjH).2
      linarith
    have subB : B ⊆ rows := (filter_subset _ _).trans sub
    have large : H.card ≤ 2*B.card := by omega
    refine ⟨T, B, filter_subset _ _, subB, ?_, ?_, ?_⟩
    · calc
        H.card * rows.card ≤ (2*B.card) * (2*T.card) := Nat.mul_le_mul large above
        _ = _ := by ring
    · intro i hi
      obtain ⟨j, hj⟩ := card_pos.mp (show 0 < B.card by omega)
      obtain ⟨hiR, hiS⟩ := mem_filter.mp hi
      linarith [ha i hiR, hp j (subB hj), price j hj]
    · intro i hi j hj
      obtain ⟨hiR, hiS⟩ := mem_filter.mp hi
      linarith [ha i hiR, price j hj]

/-- Multiply the cut area lower bound by the incidence and edge-cost bounds. -/
theorem tail (h d area edges total rate t : ℝ) (hr : 0 ≤ rate)
    (cut : h*d ≤ 4*area) (expand : rate*area ≤ edges)
    (cost : edges*t^2 ≤ total) : rate*h*d*t^2 ≤ 4*total := by
  have h₁ := mul_le_mul_of_nonneg_left cut hr
  have h₂ : rate*h*d ≤ 4*edges := by linarith
  linarith [mul_le_mul_of_nonneg_right h₂ (sq_nonneg t)]

/-- Endpoint (5), with x = length of projected v and y = error norm. -/
theorem smallLeverage (x y trace defect ratio : ℝ) (hr : 1 ≤ ratio)
    (hd : 0 ≤ defect) (bound : x^2 ≤ 2*ratio*defect)
    (error : y^2 ≤ 2*defect) (est : trace ≤ x^2+x*y) :
    trace ≤ 4*ratio*defect := by
  linarith [sq_nonneg (x-y), mul_le_mul_of_nonneg_right hr hd]

/-- Endpoint (3)–(5) after the high-leverage terms have been projected out.
The weights times the individual defects are passed in as loss. -/
theorem requiredRank {I : Type*} (slots : Finset I) (trace loss : I → ℝ)
    (m removed ratio budget : ℝ) (hr : 0 ≤ ratio)
    (identity : (m-removed)/4 = ∑ i ∈ slots, trace i)
    (each : ∀ i ∈ slots, trace i ≤ 4*ratio*loss i)
    (total : ∑ i ∈ slots, loss i ≤ budget)
    (scale : 64*ratio*budget ≤ m) : 3*m/4 ≤ removed := by
  have h := sum_le_sum each
  rw [← mul_sum, ← identity] at h
  linarith [mul_le_mul_of_nonneg_left total hr]

/-- Nonnegative difference coefficient in (8), scaled by m. -/
theorem weight (x y delta : ℝ) (hx : 1/4 ≤ x) (hx' : x ≤ 3/4)
    (hy : 1/4 ≤ y) (hy' : y ≤ 3/4) (hd : 0 ≤ delta) (hd' : delta ≤ 1/4) :
    0 ≤ 2*(1+delta)*(x*y+(1-x)*(1-y))-delta := by
  have h : 1/8 ≤ x*y+(1-x)*(1-y) := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hx) (sub_nonneg.mpr hy),
               mul_nonneg (sub_nonneg.mpr hx') (sub_nonneg.mpr hy')]
  linarith [mul_le_mul_of_nonneg_left h hd]

#print axioms corner
#print axioms medianCut
#print axioms tail
#print axioms smallLeverage
#print axioms requiredRank
#print axioms weight

end MixedNorm
