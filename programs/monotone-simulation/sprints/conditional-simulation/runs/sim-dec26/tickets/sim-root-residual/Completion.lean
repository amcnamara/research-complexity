import Std

namespace ResidualCompletion

theorem wholePrice (s t union rest full budget tail : Nat)
    (a : s ≤ budget) (b : t ≤ budget) (joined : union ≤ s + t)
    (omitted : rest ≤ tail) (partition : full = union + rest) :
    full ≤ 2 * budget + tail := by omega

theorem fullObstruction {W : Type} (le : W → W → Prop) (truth : W → Prop)
    (increasing : ∀ x y, le x y → truth x → truth y)
    (y : W) (h : ¬truth y) : ¬∃ x, le x y ∧ truth x := by
  rintro ⟨x,hxy,hx⟩
  exact h (increasing x y hxy hx)

theorem room (d a dist radius oldRadius exponent : Nat)
    (separated : radius < dist) (two : dist ≤ a + a)
    (counts : a ≤ d) (large : 32 * (oldRadius + exponent + 1) ≤ radius) :
    8 * exponent < d ∧ oldRadius < 2 * (d / 4 + 1) := by omega

theorem inPool {W : Type} (le : W → W → Prop) (truth : W → Prop)
    (increasing : ∀ x y, le x y → truth x → truth y) (pool : W)
    (h : ¬truth pool) (z : W) (sub : le z pool) : ¬truth z :=
  fun hz => h (increasing z pool sub hz)

/- A histogram is the count of selected outside positions in each block.
   Different low members may supply different blocks. -/
theorem histogram (n : Nat) (need supply : Nat → Nat)
    (sum : (Nat → Nat) → Nat → Nat)
    (init : ∀ f, sum f 0 = 0)
    (step : ∀ f j, sum f (j+1) = sum f j + f j)
    (offers : ∀ j, j < n → need j ≤ supply j) :
    sum need n ≤ sum supply n := by
  induction n with
  | zero => simp [init]
  | succ n ih =>
    rw [step, step supply]
    exact Nat.add_le_add (ih (fun j hj => offers j (by omega))) (offers n (by omega))

theorem smallPiece (e gap radius miss extra : Nat)
    (near : extra ≤ e) (size : miss = extra + gap) (h : gap ≤ radius) :
    miss + extra ≤ 2*e + radius := by omega

theorem eliminate (e gap radius miss extra : Nat)
    (size : miss = extra + gap) (h : gap ≤ radius)
    (live : 2*e + radius < miss + extra)
    (supply : Nat) (close : supply ≤ e)
    (matchesAll : e < extra → e+1 ≤ supply) : False := by
  have far : e < extra := by
    exact Nat.lt_of_not_ge (fun t => Nat.not_le_of_gt live (smallPiece e gap radius miss extra t size h))
  exact Nat.not_le_of_gt (matchesAll far) close

#print axioms wholePrice
#print axioms fullObstruction
#print axioms room
#print axioms inPool
#print axioms histogram
#print axioms smallPiece
#print axioms eliminate

end ResidualCompletion
