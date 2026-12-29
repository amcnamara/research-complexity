import Std

/- The private weight change is min(0, δ). When both exits are used
   separately, at least one must be private. The joint edge and the
   singleton shared edges realize the optimum for every sign. -/
namespace MixedPorts

def shifted (δ : Int) (privateUse : Bool) : Int :=
  if privateUse then min 0 δ else 0

theorem oneExit (l δ : Int) (p : Bool) :
    l + shifted δ p ≤ l ∧ l + shifted δ false = l := by
  unfold shifted
  cases p <;> simp <;> omega

theorem separate (l r δ : Int) (p q : Bool) (legal : p || q) :
    (l + shifted δ p) + (r + shifted δ q) ≤ l + r + δ := by
  cases p <;> cases q <;> simp [shifted] at * <;> omega

def bitScore (c a b : Int) (u v : Bool) : Int :=
  c + (if u then a else 0) + (if v then b else 0)

/-- For a given pair of flags take neither edge, a shared singleton,
    or the joint edge. This choice is independent of the weights. -/
def canonical (l r δ : Int) (u v : Bool) : Int :=
  if u then (if v then l + r + δ else l) else (if v then r else 0)

theorem exactGap (c a b L R : Int) (u v x : Bool) :
    let f := fun i j => max 0 (bitScore c a b i j)
    let h := f false false
    let l := L + (f true false - h)
    let r := R + (f false true - h)
    let δ := f true true - f true false - f false true + h
    h + canonical l r δ u v -
      ((if u then L else 0) + (if v then R else 0) +
        (if x then bitScore c a b u v else 0)) =
      (if x then max 0 (-bitScore c a b u v) else f u v) := by
  cases u <;> cases v <;> cases x <;> simp [canonical, bitScore] <;> omega

/-- For a linked pair of rows the same edge indicator covers both.
    Equality on the source port alone recovers the cross product. -/
theorem linked (edge left right source reader : Bool)
    (h₁ : left = !edge) (h₂ : right = !edge) (h₃ : right = source) :
    left = source ∧ (reader && left) = (reader && source) ∧ edge = !source := by
  rw [h₁, ← h₃, h₂]
  simp

#print axioms oneExit
#print axioms separate
#print axioms exactGap
#print axioms linked

end MixedPorts
