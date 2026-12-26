import Std

/- On one raw input, ask sees the replacement outputs in reverse order.
   It returns the next NOT input or, after q replacements, the output.
   This causal interface uses the convention of RunRead.pair. -/
namespace FaceSuffix

abbrev Source := List Bool → Bool

def actual (ask : Source) : Nat → List Bool → Nat
  | 0, xs => (ask xs).toNat
  | n+1, xs =>
    (if ask xs then 2^(n+1) else 0) + actual ask n ((!ask xs) :: xs)

def key (bit : Bool) : List Bool → Nat
  | [] => bit.toNat
  | a :: v => (if a then 2^(v.length+1) else 0) + key bit v

-- Only binary gates appear in the sweep. Each node specifies the constant
-- replacement for the corresponding NOT as well as the gate to use there.
inductive Sweep where
  | one
  | out
  | join (rest : Sweep) -- freeze true, use OR
  | meet (rest : Sweep) -- freeze false, use AND

def gates : Sweep → Nat
  | .one | .out => 0
  | .join s | .meet s => gates s + 1

def eval (ask : Source) : Sweep → List Bool → Bool
  | .one, _ => true
  | .out, xs => ask xs
  | .join s, xs => ask xs || eval ask s (true :: xs)
  | .meet s, xs => ask xs && eval ask s (false :: xs)

def fixed (bit : Bool) : List Bool → Sweep
  | [] => if bit then .out else .one
  | false :: v => .join (fixed bit v)
  | true :: v => .meet (fixed bit v)

theorem price (bit : Bool) (v : List Bool) : gates (fixed bit v) = v.length := by
  induction v with
  | nil => cases bit <;> rfl
  | cons a v ih => cases a <;> simp [fixed,gates,ih]

theorem small (ask : Source) (n : Nat) (xs : List Bool) :
    actual ask n xs < 2^(n+1) := by
  induction n generalizing xs with
  | zero => cases h : ask xs <;> simp [actual,h]
  | succ n ih =>
    have := ih ((!ask xs) :: xs)
    rw [actual, Nat.pow_succ 2 (n+1)]
    split <;> omega

theorem fits (bit : Bool) (v : List Bool) : key bit v < 2^(v.length+1) := by
  induction v with
  | nil => cases bit <;> decide
  | cons a v ih =>
    rw [List.length_cons, Nat.pow_succ 2 (v.length+1),key]
    split <;> omega

-- The design, including every forced NOT output, is fixed before ask.
theorem suffix (bit : Bool) (v : List Bool) (ask : Source) (xs : List Bool) :
    eval ask (fixed bit v) xs = true ↔ key bit v ≤ actual ask v.length xs := by
  induction v generalizing xs with
  | nil => cases bit <;> cases h : ask xs <;> simp [eval,fixed,key,actual,h]
  | cons a v ih =>
    have := fits bit v
    have := small ask v.length (true :: xs)
    cases a <;> cases h : ask xs <;> simp [fixed,eval,h,key,actual,ih] <;> omega

#print axioms price
#print axioms suffix
end FaceSuffix
