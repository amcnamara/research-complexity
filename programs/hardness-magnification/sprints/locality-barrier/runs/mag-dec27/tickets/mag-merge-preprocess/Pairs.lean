import Std

namespace PreprocessPairs

/-- The sample records differences from the unflipped representative. -/
def votes : List Bool → Nat
  | [] => 0
  | b :: rest => (if b then 1 else 0) + votes rest

theorem complementary (xs : List Bool) :
    votes xs + votes (xs.map Bool.not) = xs.length := by
  induction xs with
  | nil => rfl
  | cons b xs ih =>
    cases b <;> simp only [votes, List.map_cons, List.length_cons, Bool.not_true,
      Bool.not_false, if_true, Bool.false_eq_true, if_false] <;> omega

theorem orientation (k d e : Nat) (xs : List Bool)
    (enough : xs.length = 2*k+1)
    (left : votes xs ≤ d) (right : votes (xs.map Bool.not) ≤ e)
    (close : d ≤ k ∨ e ≤ k) :
    (if votes xs > k then e else d) ≤ k := by
  have := complementary xs
  split <;> omega

variable {P I : Type}

/-- An XOR and one inspected endpoint determine the other endpoint. -/
theorem edge (x y : P → Bool) (i j : P)
    (key : (x i ^^ x j) = (y i ^^ y j)) (known : x i = y i) :
    x j = y j := by
  rw [known] at key
  cases h : y i <;> simp [h] at key <;> exact key

/-- Unpaired inputs are fixed points of mate. Flag determines the set
    of blocks in the common list. At least one endpoint of every internal
    pair is read, which also handles loops at block level. -/
theorem replay (mate : P → P) (block : P → I) (flag : I → Prop)
    (read : P → Prop) (cover : ∀ i, mate i ≠ i →
      flag (block i) → flag (block (mate i)) → read i ∨ read (mate i))
    (x y : P → Bool)
    (unpaired : ∀ i, mate i = i → x i = y i)
    (parity : ∀ i, (x (mate i) ^^ x i) = (y (mate i) ^^ y i))
    (outside : ∀ i, ¬flag (block i) → x i = y i)
    (inside : ∀ i, read i → x i = y i) :
    x = y := by
  funext i
  by_cases fixed : mate i = i
  · exact unpaired i fixed
  by_cases own : flag (block i)
  · have force := edge x y (mate i) i (parity i)
    by_cases other : flag (block (mate i))
    · rcases cover i fixed own other with a|b
      · exact inside _ a
      · exact force (inside _ b)
    · exact force (outside _ other)
  · exact outside _ own

#print axioms complementary
#print axioms orientation
#print axioms edge
#print axioms replay
end PreprocessPairs
