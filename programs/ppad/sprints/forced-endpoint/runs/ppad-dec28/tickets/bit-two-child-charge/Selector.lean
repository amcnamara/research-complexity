import Std

/- One bypass is specified before the other choice.
   The index type and block relation are arbitrary. -/
namespace Child
variable {G X B : Type}

/-- The first selector, at gate g, picks at most one paid child.
    If the second gate's large unpaid index is reached, this is
    the only block which can have an additional reader. -/
theorem bypass (pick : G → Option X) (g : G)
    (inside : X → B → Prop)
    (unique : ∀ x a b, inside x a → inside x b → a = b)
    (paid : X → Prop) (child : ∀ x b, inside x b → paid x)
    (extra : X → Prop) (one : ∀ x y, extra x → extra y → x = y)
    (u : X) (hu : ¬ paid u)
    (hit : extra u)
    (a b : B)
    (first : ∃ x, inside x a ∧ (pick g = some x ∨ extra x))
    (second : ∃ y, inside y b ∧ (pick g = some y ∨ extra y)) :
    a = b := by
  obtain ⟨x, ha, hp | he⟩ := first
  · obtain ⟨y, hb, hq | hf⟩ := second
    · have eq := Option.some.inj (hp.symm.trans hq)
      exact unique y a b (eq ▸ ha) hb
    · exact False.elim (hu ((one y u hf hit) ▸ child y b hb))
  · exact False.elim (hu ((one x u he hit) ▸ child x a ha))

/-- Under the same first choice, all missed targets rescued by
    that choice use one common coordinate. Their disjoint positions
    must therefore fit in two names. -/
theorem rescue (b w missed uncovered saved unavailable : Nat)
    (partition : missed ≤ uncovered + saved + unavailable)
    (capacity : saved*b ≤ 2*w)
    (injection : unavailable ≤ 1) :
    missed*b ≤ uncovered*b + 2*w + b := by
  have p := Nat.mul_le_mul_right b partition
  have q := Nat.mul_le_mul_right b injection
  simp only [Nat.add_mul, Nat.one_mul] at p q
  exact Nat.le_trans p (Nat.add_le_add (Nat.add_le_add_left capacity _) q)

/-- Local filter for a mixed child. Evaluate the full opposite
    record leaf using just the coordinates in Q. Its separately
    retained output must agree when transferring the witness. -/
def observe (parent mixed : Bool → Bool → Bool)
    (full localBit leaf : Bool) : Bool × Bool :=
  (parent full (mixed localBit leaf), leaf)

theorem restore {parent mixed parent' mixed' : Bool → Bool → Bool}
    {full full' localBit localBit' leaf leaf' saved : Bool}
    (atPair : leaf = saved)
    (matchOutput : observe parent' mixed' full' localBit' leaf' =
      observe parent mixed full localBit leaf) :
    parent' full' (mixed' localBit' saved) = parent full (mixed localBit saved) := by
  have value : leaf' = leaf := congrArg Prod.snd matchOutput
  have output : parent' full' (mixed' localBit' leaf') =
      parent full (mixed localBit leaf) := congrArg Prod.fst matchOutput
  rw [value, atPair] at output
  exact output

#print axioms bypass
#print axioms rescue
#print axioms restore
end Child
