import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace HiddenProduct

/-- Here x and y are the two remaining input entropies given U,Y₁,Y₂,
and xy is their joint entropy under that conditioning. -/
theorem wire (h k x y xy : ℝ) :
    h+k-xy = (h-x)+(k-y)+(x+y-xy) ∧
    h-(xy-y) = (h-x)+(x+y-xy) := by
  constructor <;> ring

theorem endpoint {r t a b d : ℝ}
    (ha : r ≤ a) (hb : t ≤ b) (hd : 0 ≤ d)
    (opt : a+b+d = r+t) :
    d = 0 ∧ a+d = r ∧ b+d = t := by
  refine ⟨?_, ?_, ?_⟩ <;> linarith

theorem seed {s t x y a b c : ℝ}
    (first : s ≤ x-a) (second : t ≤ y-b) (sub : c ≤ a+b) :
    s+t ≤ x+y-c := by
  linarith

theorem slack {r t a b d e : ℝ}
    (ha : r ≤ a) (hb : t ≤ b) (rate : a+b+d ≤ r+t+e) :
    d ≤ e ∧ a+d ≤ r+e ∧ b+d ≤ t+e := by
  refine ⟨?_, ?_, ?_⟩ <;> linarith

#print axioms wire
#print axioms endpoint
#print axioms seed
#print axioms slack
end HiddenProduct
