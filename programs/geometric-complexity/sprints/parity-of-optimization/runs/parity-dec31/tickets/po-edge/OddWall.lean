import Std

/- One transverse integer coordinate, oriented to increase the winning
   word's score on the wall. Slopes are measured with the same orientation
   on both sides. No assumptions on the sign of an individual slope. -/
namespace OddWall

structure Slopes where
  l : Int
  r : Int

def line (t : Int) : Slopes := ⟨t,t⟩
def plus (x y : Slopes) : Slopes := ⟨x.l + y.l, x.r + y.r⟩
def join (x y : Slopes) : Slopes := ⟨x.l,y.r⟩
def jump (x : Slopes) : Int := x.r - x.l

/-- All physical wires after the doubled inputs in a guard. A switching
    maximum can choose either slot independently on either side. -/
inductive Guard : Slopes → Prop
  | double (a : Int) : Guard (line (a+a))
  | sum {x y} : Guard x → Guard y → Guard (plus x y)
  | take {x y z} : Guard x → Guard y →
      (z.l = x.l ∨ z.l = y.l) → (z.r = x.r ∨ z.r = y.r) → Guard z

theorem guard_even {x} (hx : Guard x) : x.l % 2 = 0 ∧ x.r % 2 = 0 := by
  induction hx with
  | double a => simp only [line]; omega
  | sum _ _ ih ik => simp only [plus]; omega
  | take _ _ hl hr ih ik => omega

/-- Wires allowed before the distinguished maximum. A stable maximum
    uses the same child on both sides or two locally identical slots. -/
inductive Earlier : Slopes → Prop
  | input (a : Int) : Earlier (line a)
  | guard {x} : Guard x → Earlier x
  | sum {x y} : Earlier x → Earlier y → Earlier (plus x y)
  | stable {x y z} : Earlier x → Earlier y → (z = x ∨ z = y) → Earlier z

theorem earlier_even {x} (hx : Earlier x) : jump x % 2 = 0 := by
  induction hx with
  | input a => simp [jump, line]
  | guard h => have := guard_even h; unfold jump; omega
  | sum _ _ ih ik => simp only [jump, plus] at *; omega
  | stable _ _ h ih ik => rcases h with rfl|rfl <;> assumption

/-- Signed sample slots identical as local functions stay identical
    in the physical comparison after adding the opposite negative slot. -/
theorem open_tie (p q a b : Slopes)
    (hl : p.l - q.l = a.l - b.l) (hr : p.r - q.r = a.r - b.r) :
    plus p b = plus a q := by
  unfold plus
  congr 1 <;> omega

/-- A sample at twice the offset sees the same linear piece.
    The offset slope may be different on each side of the wall. -/
theorem continuation (scale slope offset : Int) :
    2 * (scale*slope + offset) - (scale*slope + 2*offset) = scale*slope := by
  omega

/-- Consecutive dilation retains the original slope difference. -/
theorem consecutive (scale slope offset : Int) :
    ((scale+1)*slope + offset) - (scale*slope + offset) = slope := by
  rw [Int.add_mul, Int.one_mul]
  omega

/-- Subadditivity on both sides and a common supporting slope on one. -/
theorem envelope (a b c d f : Int) (hl : a ≤ b + f) (hr : c ≤ d + f)
    (h : a = b + f ∨ c = d + f) : max (a-b) (c-d) = f := by
  omega

/-- Value identity for the pair at the last comparison, including ties. -/
theorem physical_value (a b c d : Int) :
    max (a+d) (c+b) + (b+d) = max (a-b) (c-d) + 2*(b+d) := by
  omega

theorem close_first (a b c d : Int) :
    max (a+d+(b+d)) (c+b+(b+d)) = max (a-b) (c-d) + 2*(b+d) := by
  omega

theorem parity (k a n : Int) (hk : k % 2 = 1) :
    (k*a + 2*n) % 2 = a % 2 := by
  have h := Int.mul_emod k a 2
  rw [hk, Int.one_mul] at h
  omega

/-- Last comparison with signed slopes recovered by extrapolation.
    The negative part n is common. Its jump need not vanish. -/
theorem sole_odd {ι : Type} (before : ι → Slopes) (old : Slopes)
    (k : Int) (n left right : Slopes)
    (hp : ∀ i, Earlier (before i)) (hn : Earlier n)
    (hl : left = plus n (line (k*old.l)))
    (hr : right = plus n (line (k*old.r)))
    (hk : k % 2 = 1) (ho : jump old % 2 = 1) :
    let g := join left right
    (∀ i, jump (before i) % 2 = 0) ∧
    jump left = jump n ∧ jump right = jump n ∧ jump n % 2 = 0 ∧
    jump g = jump n + k*jump old ∧ jump g % 2 = 1 ∧
    jump (plus g n) = 2*jump n + k*jump old ∧ jump (plus g n) % 2 = 1 := by
  have ne := earlier_even hn
  have prod := Int.mul_emod k (jump old) 2
  rw [hk,ho] at prod
  have kg : k * jump old = k * old.r - k * old.l := Int.mul_sub ..
  subst left right
  refine ⟨fun i => earlier_even (hp i), ?_⟩
  simp only [jump, plus, line, join] at *
  omega

/-- Add the common denominator before the switch. The physical root
    has odd jump, and even jumps at every predecessor including its slots. -/
theorem root {ι : Type} (before : ι → Slopes) (old : Slopes)
    (k : Int) (n left right : Slopes)
    (hp : ∀ i, Earlier (before i)) (hn : Earlier n)
    (hl : left = plus n (line (k*old.l)))
    (hr : right = plus n (line (k*old.r)))
    (hk : k % 2 = 1) (ho : jump old % 2 = 1) :
    let a := plus left n
    let b := plus right n
    (∀ i, jump (before i) % 2 = 0) ∧
    jump a = 2*jump n ∧ jump b = 2*jump n ∧ jump a % 2 = 0 ∧ jump b % 2 = 0 ∧
    jump (join a b) = 2*jump n + k*jump old ∧ jump (join a b) % 2 = 1 ∧
    a.l % 2 = old.l % 2 ∧ a.r % 2 = old.l % 2 ∧
    b.l % 2 = old.r % 2 ∧ b.r % 2 = old.r % 2 := by
  obtain ⟨he, _, _, _, _, _, eq, odd⟩ :=
    sole_odd before old k n left right hp hn hl hr hk ho
  refine ⟨he, ?_, ?_, ?_, ?_, eq, odd, ?_⟩
  all_goals
    have u := parity k old.l n.l hk
    have v := parity k old.r n.r hk
    simp only [hl, hr, plus, jump, line]
    omega

#print axioms guard_even
#print axioms earlier_even
#print axioms open_tie
#print axioms continuation
#print axioms consecutive
#print axioms envelope
#print axioms physical_value
#print axioms close_first
#print axioms parity
#print axioms sole_odd
#print axioms root

end OddWall
