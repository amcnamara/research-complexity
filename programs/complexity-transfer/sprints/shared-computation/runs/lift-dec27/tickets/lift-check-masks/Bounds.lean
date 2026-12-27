import Layer
import Cover
import LogCost

namespace MaskCheck
open Masks
variable {n t k h : ℕ}

/-- The first flag means "constant". The second bit is the value at zero. -/
def table : Table ≃ (Bool × Bool) where
  toFun y := (y.2, if y.1 then y.2 else !y.2)
  invFun y := (y.1 == y.2, y.1)
  left_inv := by rintro ⟨a,b⟩; cases a <;> cases b <;> rfl
  right_inv := by rintro ⟨a,b⟩; cases a <;> cases b <;> rfl

theorem selection (x : Bool) (y : Table) :
    entry x y = (if x then (table y).2 else (table y).1) := by
  obtain ⟨a,b⟩ := y
  cases x <;> cases a <;> cases b <;> rfl

/-- The signed exponent is important. The same expression applies below t. -/
theorem layerBound (ht : 0 < t) (htn : t < n)
    (A : Set (Row n)) (B : Set (Col n))
    (gap : ∀ C, Contains A (layer t B) C → k ≤ pins C) :
    mu t A B ≤ ((n:ℚ)+1)*(1-((t:ℚ)/n)^2)^((k:ℤ)-(t:ℤ)) := by
  let q := (t:ℚ)/n
  have hn : 0 < (n:ℚ) := by exact_mod_cast ht.trans htn
  have lo : 0 < q := div_pos (by exact_mod_cast ht) hn
  have hi : q < 1 := (div_lt_one hn).mpr (by exact_mod_cast htn)
  have mode : (n:ℚ)*q = t := mul_div_cancel₀ _ hn.ne'
  change mu t A B ≤ ((n:ℚ)+1)*s q^((k:ℤ)-(t:ℤ))
  rw [zpow_sub₀ (sPos lo hi).ne', zpow_natCast, zpow_natCast, ← mul_div_assoc]
  exact (le_div_iff₀ (pow_pos (sPos lo hi) t)).mpr (exactLayer lo hi mode htn.le gap)

/-- The finite index type V enumerates rectangles. Overlaps are unrestricted.
    The answer type need not be finite, and one answer may occur many times. -/
theorem terminals {V Answer : Type} [Fintype V] (hh : 0 < h) (le : h ≤ n)
    (S : Row n → Answer → Prop)
    (hard : ∀ l C, (∀ z, Fits C z → S z l) → h ≤ pins C)
    (A : V → Set (Row n)) (B : V → Set (Col n))
    (cover : ∀ x y, ∃ i, x ∈ A i ∧ y ∈ B i)
    (valid : ∀ i, ∃ l, ∀ x ∈ A i, ∀ y ∈ B i, S (decode x y) l) :
    4*(h:ℝ)^3/(27*(n:ℝ)^2) ≤ Real.log (Fintype.card V) := by
  let q := 2*(h:ℚ)/(3*n)
  have hp : 0 < (h:ℚ) := by exact_mod_cast hh
  have hn : 0 < (n:ℚ) := by exact_mod_cast hh.trans_le le
  have le' : (h:ℚ) ≤ n := by exact_mod_cast le
  have lo : 0 < q := by dsimp [q]; positivity
  have hi : q < 1 := (div_lt_one (by positivity : 0 < 3*(n:ℚ))).mpr (by linarith)
  have choose : 3*(n:ℚ)*q = 2*h := mul_div_cancel₀ _ (by positivity)
  have price := labels lo hi S hard A B cover valid
  unfold s at price
  apply analytic (q := (q:ℝ))
  · exact_mod_cast hn
  · exact_mod_cast lo
  · exact_mod_cast hi
  · exact_mod_cast choose
  · exact_mod_cast price

end MaskCheck

#print axioms MaskCheck.selection
#print axioms MaskCheck.layerBound
#print axioms MaskCheck.terminals
