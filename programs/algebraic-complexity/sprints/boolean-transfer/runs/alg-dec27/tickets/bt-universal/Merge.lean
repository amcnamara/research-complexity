import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace UniversalMerge

def distBit (a b : Bool) : ℝ := if a = b then 0 else 1

def row (a b s t : Bool) : ℝ := if a = s ∧ b = t then 1 else 0

/-- The four oriented outer products for a single character.
The first two arguments in each row test come from one word only. -/
def four (a b c d : Bool) : ℝ :=
  row a b false false * row c d true true +
  row a b false true * row c d true false +
  row a b true false * row c d false true +
  row a b true true * row c d false false

theorem localPrice (a b c d : Bool) :
    distBit a c + distBit b d - distBit (a ^^ b) (c ^^ d) = 2 * four a b c d := by
  cases a <;> cases b <;> cases c <;> cases d <;>
    norm_num [distBit, four, row]

/-- Given the three character counts, the local gap has the required
normalization. Right labels already include the invertible linear map. -/
theorem sumPrice {I : Type} [Fintype I] (a b c d : I → Bool) (q l r out : ℝ)
    (hl : 2 * ∑ i, distBit (a i) (c i) = q * l)
    (hr : 2 * ∑ i, distBit (b i) (d i) = q * r)
    (ho : 2 * ∑ i, distBit (a i ^^ b i) (c i ^^ d i) = q * out) :
    q * (l + r - out) = 4 * ∑ i, four (a i) (b i) (c i) (d i) := by
  have eq := Finset.sum_congr (s₁ := Finset.univ) rfl
    (fun i _ => localPrice (a i) (b i) (c i) (d i))
  rw [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum] at eq
  linarith

/-- The labels of successive levels have already been averaged using
the two copies of each child list. -/
theorem layers (s : ℕ → ℝ) (k : ℕ) :
    (∑ i ∈ Finset.range k, (s i - s (i+1))) = s 0 - s k := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, ih]
    ring

/-- The approximation is always on the upper side of the target. -/
theorem interpolate (h e a c : ℝ) (he : 0 ≤ e) (hc : 0 ≤ c) (bound : c ≤ a) :
    let b := (1-e)*h + e*(h-(1-c))
    b - (h-e) = e*c ∧ 0 ≤ b - (h-e) ∧ b - (h-e) ≤ e*a := by
  dsimp
  have eq : (1-e)*h + e*(h-(1-c)) - (h-e) = e*c := by ring
  rw [eq]
  exact ⟨rfl, mul_nonneg he hc, mul_le_mul_of_nonneg_left bound he⟩

#print axioms localPrice
#print axioms sumPrice
#print axioms layers
#print axioms interpolate
end UniversalMerge
