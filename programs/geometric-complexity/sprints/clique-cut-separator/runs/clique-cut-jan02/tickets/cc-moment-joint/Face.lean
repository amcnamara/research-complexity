import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace OrderedFace

-- c2,c3,c4 count filler completions. The two variables have classes
-- of sizes (a,b) and (b,a), so the rival passes both multiplicity tests.
theorem mate (a b other rem c2 c3 c4 : ℤ)
    (ha : 1 ≤ a) (hb : 1 ≤ b) (ho : 0 ≤ other) (hr : 0 ≤ rem)
    (h2 : 0 < c2) (h3 : 0 ≤ c3) (h4 : 0 ≤ c4) :
    (a+b)*c3 + a*b*c4 <
    c2 + (2*(a+b)+other-2)*c3 + ((a-1)*(b-1)+a*b+rem)*c4 := by
  have h : 0 ≤ a+b+other-2 := by linarith
  have hh : 0 ≤ (a-1)*(b-1)+rem :=
    add_nonneg (mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hb)) hr
  linarith only [h2, mul_nonneg h h3, mul_nonneg hh h4]

theorem splitPair (n rem c2 c3 c4 : ℤ) (hn : 4 ≤ n) (hr : 0 ≤ rem)
    (h2 : 0 < c2) (h3 : 0 ≤ c3) (h4 : 0 ≤ c4) :
    c3 < c2 + (n-2)*c3 + rem*c4 := by
  have h : 0 ≤ n-3 := by linarith
  linarith only [h2, mul_nonneg h h3, mul_nonneg hr h4]

-- Splitting at the smaller endpoint preserves a lower bound even when
-- the remaining quadratic still couples every other pair.
theorem endpoint (base d lo hi x : ℤ) (hx : x = 0 ∨ x = 1)
    (hl : lo ≤ d) (hh : d ≤ hi) (fixed : 0 ≤ lo ∨ hi ≤ 0) :
    base + (if 0 ≤ lo then 0 else d) ≤ base + x*d := by
  split
  · rename_i h
    rcases hx with h0 | h1 <;> simp [*, le_trans h hl]
  · rename_i h
    have hd := le_trans hh (fixed.resolve_left h)
    rcases hx with h0 | h1 <;> simp [*, hd]

theorem affine (s : Finset ℕ) (w : ℕ → ℤ) (c : ℤ) (x : ℕ → ℤ)
    (hx : ∀ i ∈ s, x i = 0 ∨ x i = 1) :
    c + ∑ i ∈ s, min 0 (w i) ≤ c + ∑ i ∈ s, x i * w i := by
  refine add_le_add le_rfl (Finset.sum_le_sum ?_)
  intro i hi
  rcases hx i hi with h | h
  · simpa only [h, zero_mul] using (min_le_left (0 : ℤ) (w i))
  · simpa only [h, one_mul] using (min_le_right (0 : ℤ) (w i))

#print axioms mate
#print axioms splitPair
#print axioms endpoint
#print axioms affine
end OrderedFace
