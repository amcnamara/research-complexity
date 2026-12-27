import Mathlib.Data.Nat.Basic

/-! The simultaneous change argument on the merger levels in depth.md.
Both bits of each pair are measured relative to its own center. -/
namespace RoundCost

abbrev PairBits := Bool → Bool

def center : PairBits := fun _ => false
def single (b : Bool) : PairBits := fun c => decide (c = b)

/-- Hold the indicated table fixed at its earlier history. A toggle may traverse
the same center edge in either direction. -/
theorem edge (g : PairBits → Bool) (flag : Bool) {x y : PairBits}
    (hidden : g center = g (single flag))
    (allowed : x = y ∨ ((x = center ∨ x = single flag) ∧
                        (y = center ∨ y = single flag))) :
    g x = g y := by
  rcases allowed with rfl | ⟨h, k⟩
  · rfl
  rcases h with rfl | rfl <;> rcases k with rfl | rfl <;> simp [hidden]

/-- The same flag works for all toggles of its variable endpoint in a cube.
Inputs need not stay at the center before the toggle. Values of the current
level only consult strictly earlier merger values beyond their own bits.
The observation may be any function of the merger values. -/
theorem simultaneous {I O : Type} (level : I → ℕ)
    (gate : I → (I → Bool) → PairBits → Bool)
    (early : ∀ i v w, (∀ j, level j < level i → v j = w j) → gate i v = gate i w)
    (x y : I → PairBits) (v w : I → Bool) (obs : (I → Bool) → O)
    (before : ∀ i, v i = gate i v (x i)) (after : ∀ i, w i = gate i w (y i))
    (flag : I → Bool) (hidden : ∀ i, gate i v center = gate i v (single (flag i)))
    (allowed : ∀ i, x i = y i ∨
      ((x i = center ∨ x i = single (flag i)) ∧ (y i = center ∨ y i = single (flag i)))) :
    obs v = obs w := by
  have byLevel : ∀ k, ∀ i, level i = k → v i = w i := by
    intro k
    induction k using Nat.strong_induction_on with
    | h k ih =>
      intro i hi
      have tables : gate i v = gate i w :=
        early i v w fun j hj => ih (level j) (hi ▸ hj) j rfl
      calc
        v i = gate i v (x i) := before i
        _ = gate i v (y i) := edge _ _ (hidden i) (allowed i)
        _ = gate i w (y i) := congrFun tables _
        _ = w i := (after i).symm
  exact congrArg obs (funext fun i => byLevel (level i) i rfl)

#print axioms edge
#print axioms simultaneous
end RoundCost
