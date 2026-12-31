import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-! Local calculations for the obstruction to simultaneous support on a face. -/
namespace FaceOrders

open Finset

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- Costs of assigning the ranks to nonnegative normal coefficients. -/
def cost (a r : ι → ℝ) := ∑ i, a i * r i

/-- No two coefficients can admit a strictly cheaper exchange. -/
theorem ordered (a r : ι → ℝ)
    (opt : ∀ i j : ι, cost a r ≤ cost a (r ∘ Equiv.swap i j))
    {i j : ι} (h : a j < a i) : r i ≤ r j := by
  have hij : i ≠ j := by intro e; subst j; exact lt_irrefl _ h
  let u := univ.erase i
  have hj : j ∈ u := mem_erase.mpr ⟨Ne.symm hij, mem_univ j⟩
  let t := u.erase j
  have hrem : ∑ k ∈ t, a k * (r ∘ Equiv.swap i j) k = ∑ k ∈ t, a k * r k := by
    refine sum_congr rfl ?_
    intro k hk
    obtain ⟨hkj, hku⟩ := mem_erase.mp hk
    obtain ⟨hki, _⟩ := mem_erase.mp hku
    simp only [Function.comp_apply, Equiv.swap_apply_of_ne_of_ne hki hkj]
  have split (v : ι → ℝ) :
      cost a v = a i * v i + (a j * v j + ∑ k ∈ t, a k * v k) := by
    unfold cost
    rw [← add_sum_erase univ (fun k => a k * v k) (mem_univ i)]
    rw [← add_sum_erase u (fun k => a k * v k) hj]
  have b := opt i j
  rw [split, split (r ∘ Equiv.swap i j), hrem] at b
  simp only [Function.comp_apply, Equiv.swap_apply_left, Equiv.swap_apply_right] at b
  by_contra! hlt
  linarith [mul_pos (sub_pos.mpr h) (sub_pos.mpr hlt)]

/-- A shared optimal rank assignment forces nested positive supports. -/
theorem nested (a b r : ι → ℝ)
    (hr : Function.Injective r)
    (oa : ∀ i j : ι, cost a r ≤ cost a (r ∘ Equiv.swap i j))
    (ob : ∀ i j : ι, cost b r ≤ cost b (r ∘ Equiv.swap i j)) :
    (∀ i, 0 < a i → 0 < b i) ∨ (∀ j, 0 < b j → 0 < a j) := by
  by_contra! bad
  obtain ⟨⟨i, ai, bi⟩, ⟨j, bj, aj⟩⟩ := bad
  have e := hr (le_antisymm (ordered a r oa (lt_of_le_of_lt aj ai))
                              (ordered b r ob (lt_of_le_of_lt bi bj)))
  subst j
  exact (not_lt.mpr bi) bj

omit [DecidableEq ι] in
/-- At a feasible old point a nonnegative weighted gap vanishes exactly on
    the tight rows of positive weight. -/
theorem zero_gap (a s : ι → ℝ) (ha : ∀ i, 0 ≤ a i) (hs : ∀ i, 0 ≤ s i) :
    cost a s = 0 ↔ ∀ i, 0 < a i → s i = 0 := by
  unfold cost
  rw [sum_eq_zero_iff_of_nonneg (fun i _ => mul_nonneg (ha i) (hs i))]
  constructor
  · intro h i hi
    exact (mul_eq_zero.mp (h i (mem_univ i))).resolve_left (ne_of_gt hi)
  · intro h i _
    rcases (ha i).eq_or_lt with hi | hi
    · rw [← hi, zero_mul]
    · rw [h i hi, mul_zero]

/-- The old support faces cannot have witnesses of both differences. -/
theorem no_cross (a b r x y : ι → ℝ)
    (ha : ∀ i, 0 ≤ a i) (hb : ∀ i, 0 ≤ b i)
    (hx : ∀ i, 0 ≤ x i) (hy : ∀ i, 0 ≤ y i)
    (hr : Function.Injective r)
    (oa : ∀ i j : ι, cost a r ≤ cost a (r ∘ Equiv.swap i j))
    (ob : ∀ i j : ι, cost b r ≤ cost b (r ∘ Equiv.swap i j))
    (ax : cost a x = 0) (by0 : cost b y = 0)
    (bx : 0 < cost b x) (ay : 0 < cost a y) : False := by
  rcases nested a b r hr oa ob with h | h
  · apply (ne_of_gt ay)
    exact (zero_gap a y ha hy).mpr fun i hi => (zero_gap b y hb hy).mp by0 i (h i hi)
  · apply (ne_of_gt bx)
    exact (zero_gap b x hb hx).mpr fun i hi => (zero_gap a x ha hx).mp ax i (h i hi)

/-- The support gap between the two prices bounds their joint loss at any one point. -/
theorem scale (s u v l p q W : ℝ)
    (pos : 0 < s) (gap : 2 * W < s * (u + v - l))
    (feas : p + q ≤ l) (left : s * (u - p) ≤ W) (right : s * (v - q) ≤ W) :
    False := by
  linarith [mul_le_mul_of_nonneg_left feas pos.le]

/-- Incomparable trades in data labels give exactly the crossed winner pattern. -/
theorem traces {α : Type*} (A B : Set α) (x y : α → ℝ)
    (hx : ∀ i, (i ∈ A → x i = 0) ∧ (i ∉ A → 1 ≤ x i))
    (hy : ∀ i, (i ∈ B → y i = 0) ∧ (i ∉ B → 1 ≤ y i))
    (ban : ∀ i j, x i = 0 → 1 ≤ y i → y j = 0 → 1 ≤ x j → False) :
    A ⊆ B ∨ B ⊆ A := by
  classical
  by_contra! h
  obtain ⟨i, ia, ib⟩ := Set.not_subset.mp h.1
  obtain ⟨j, jb, ja⟩ := Set.not_subset.mp h.2
  exact ban i j ((hx i).1 ia) ((hy i).2 ib) ((hy j).1 jb) ((hx j).2 ja)

#print axioms ordered
#print axioms nested
#print axioms zero_gap
#print axioms no_cross
#print axioms scale
#print axioms traces

end FaceOrders
