import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The signs in a list are the fixed bits in one color other than the
   omitted bit. The cost is the corresponding singleton error. -/
namespace SilentFaces
open Finset

def Chain (a : ℝ) : List (ℝ × ℝ) → ℝ → Prop
  | [], b => b = a
  | (s, d) :: t, b =>
      |s| = 1 ∧ ∃ v : ℝ, |v - s * a| ≤ 16 * d ∧ Chain v t b

theorem chain_error (l : List (ℝ × ℝ)) (a b : ℝ) (h : Chain a l b) :
    |b - (l.map Prod.fst).prod * a| ≤ 16 * (l.map Prod.snd).sum := by
  induction l generalizing a with
  | nil =>
    unfold Chain at h
    simp [h]
  | cons p l ih =>
    rcases p with ⟨s,d⟩
    simp only [Chain] at h
    obtain ⟨hs, v, hv, ht⟩ := h
    have prodOne : |(l.map Prod.fst).prod| = 1 := by
      clear ih hv
      induction l generalizing v with
      | nil => simp
      | cons q l ih' =>
        rcases q with ⟨r,e⟩
        simp only [Chain] at ht
        obtain ⟨hr, u, _, hu⟩ := ht
        simp only [List.map_cons, List.prod_cons, abs_mul, hr, one_mul]
        exact ih' u hu
    have herr := ih v ht
    simp only [List.map_cons, List.prod_cons, List.sum_cons]
    set w := (l.map Prod.fst).prod
    rw [show b - s * w * a = (b - w * v) + w * (v - s * a) by ring]
    apply (abs_add_le _ _).trans
    rw [abs_mul, prodOne, one_mul]
    linarith

/-- At the other endpoint the color sign times the missing-bit reading
    equals the result of adjoining all the visible signs. -/
theorem omitted_bit (l : List (ℝ × ℝ)) (a e u c : ℝ) (hu : |u| = 1)
    (hc : (l.map Prod.fst).prod = u * (1 - 2 * c))
    (h : Chain a l (u * (a - 2 * e))) :
    |e - c * a| ≤ 8 * (l.map Prod.snd).sum := by
  have hx := chain_error _ _ _ h
  rw [hc, show u * (a - 2 * e) - u * (1 - 2 * c) * a =
     u * (-(2 * (e - c * a))) by ring, abs_mul, hu, one_mul, abs_neg, abs_mul,
     abs_of_pos (by norm_num : (0:ℝ) < 2)] at hx
  linarith

/-- A single positive loss has a compulsory payer if all other rows
    strict at that atom are strict at a second atom as well. -/
theorem only_payer {I X : Type*} [Fintype I] [DecidableEq I]
    (s : I → X → ℝ) (w : I → ℝ) (i : I) (x : X) (c : ℝ)
    (hw : ∀ j, 0 ≤ w j) (hs : ∀ j y, 0 ≤ s j y)
    (hit : s i x = 1) (loss : ∑ j, w j * s j x = c)
    (ties : ∀ y, y ≠ x → ∑ j, w j * s j y = 0)
    (again : ∀ j, j ≠ i → 0 < s j x → ∃ y, y ≠ x ∧ 0 < s j y) :
    w i = c ∧ ∀ j, j ≠ i → w j * s j x = 0 := by
  have off : ∀ j, j ≠ i → w j * s j x = 0 := by
    intro j hj
    rcases (hs j x).eq_or_lt with hx | hx
    · rw [← hx, mul_zero]
    obtain ⟨y, hy, hpos⟩ := again j hj hx
    have hz := (sum_eq_zero_iff_of_nonneg
      (fun a (_ : a ∈ (univ : Finset I)) => mul_nonneg (hw a) (hs a y))).mp
        (ties y hy) j (mem_univ _)
    rw [(mul_eq_zero.mp hz).resolve_right hpos.ne', zero_mul]
  rw [sum_eq_single i (fun j _ hn => off j hn)
    (by simp), hit, mul_one] at loss
  exact ⟨loss, off⟩

/-- In a scaled positive lift, compare two different completions at a
    fixed padded translation. Each barycentric reading can use any preimage. -/
theorem padded_difference (t cost a b q : ℝ)
    (first : (1 + t) * a = 1 + t * q)
    (second : (1 + t) * b = t * q) :
    ((1 + t) * cost) * (a - b) = cost := by
  rw [show (1 + t) * cost * (a - b) =
    cost * ((1 + t) * a - (1 + t) * b) by ring, first, second]
  ring

#print axioms chain_error
#print axioms omitted_bit
#print axioms only_payer
#print axioms padded_difference
end SilentFaces
