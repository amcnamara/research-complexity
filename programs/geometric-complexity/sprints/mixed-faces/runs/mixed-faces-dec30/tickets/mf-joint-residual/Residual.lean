import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace JointResidual

def bit (u : Bool) : ℤ := if u then 1 else 0

def f (u b v d : Bool) : ℤ :=
  bit u * bit v + (1-bit u)*bit d + bit b*(1-bit v) - bit b*bit d

def g (u b v d : Bool) : ℤ :=
  f u b v d + 1 - bit u - bit v + bit b + bit d

def correction (u b v d : Bool) : ℤ :=
  f u b v d - bit u * bit v + bit b

theorem scores (u b v d : Bool) :
    (f u b v d = 0 ∨ f u b v d = 1) ∧ 0 ≤ g u b v d ∧
    0 ≤ correction u b v d := by
  cases u <;> cases b <;> cases v <;> cases d <;> decide

theorem frozen (u v : Bool) :
    f u false v false = bit u * bit v ∧
    g u false v false = bit (!u) * bit (!v) ∧
    correction u false v false = 0 := by
  cases u <;> cases v <;> decide

/-- For any one constraint per bank there is a zero of the first score. -/
theorem zeroCell (i j x y : Bool) :
    ∃ a c : Bool, f (if i then a else x) (if i then x else a)
                     (if j then c else y) (if j then y else c) = 0 := by
  cases i <;> cases j <;> cases x <;> cases y <;> decide

/-- The two extended scores differ only by singles and a constant. -/
theorem sameMixed (u b v d e h : Bool) :
    f u b v d + correction (!u) e (!v) h -
      (f (!u) e (!v) h + correction u b v d) =
      bit u + bit v - 1 + bit e - bit b := by
  cases u <;> cases v <;> cases b <;> cases d <;> cases e <;> cases h <;> decide

/-- Two extensions with common mask zeros can be pooled for a support cover. -/
theorem pool {I : Type*} (left : Bool → I → Prop) (right : I → Prop)
    (positive : Prop) (residual : Bool → Prop)
    (someMark : positive → ∃ t, residual t)
    (zeros : ∀ t, residual t → positive)
    (factor : ∀ t, residual t ↔ ∃ i, left t i ∧ right i) :
    positive ↔ ∃ i, (∃ t, left t i) ∧ right i := by
  constructor
  · intro hp
    obtain ⟨t, ht⟩ := someMark hp
    obtain ⟨i, hl, hr⟩ := (factor t).mp ht
    exact ⟨i, ⟨t, hl⟩, hr⟩
  · rintro ⟨i, ⟨t, hl⟩, hr⟩
    exact zeros t ((factor t).mpr ⟨i, hl, hr⟩)

theorem forcedZero (w c rest : ℝ) (hw : 0 ≤ w) (hc : 0 < c)
    (hr : 0 ≤ rest) (sum : w*c+rest = 0) : w = 0 := by
  by_contra h
  have hp := mul_pos (lt_of_le_of_ne hw (Ne.symm h)) hc
  linarith

#print axioms scores
#print axioms frozen
#print axioms zeroCell
#print axioms sameMixed
#print axioms pool
#print axioms forcedZero
end JointResidual
