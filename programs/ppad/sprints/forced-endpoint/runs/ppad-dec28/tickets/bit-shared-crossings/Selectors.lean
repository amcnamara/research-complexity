import Std

/- Boolean and combinatorial parts of the five-edge programming argument.
   No imported proof of a general circuit lower bound. -/
namespace Sections

/-- One direction of the conditional equality guard, eliminating a, v and g. -/
def compatible (on x y u : Bool) : Prop :=
  (((on && !u) && x) && !y) = u

theorem feedback (on x y u w : Bool) :
    ((on && x) = x ∧ compatible on x y u ∧ compatible on (!x) (!y) w) ↔
    (x = (on && y) ∧ u = false ∧ w = false) := by
  unfold compatible
  cases on <;> cases x <;> cases y <;> cases u <;> cases w <;> decide

/-- A mismatch rejects the last edge of a predecessor section. -/
theorem last_edge (d g : Bool) :
    (d && !g) = g ↔ d = false ∧ g = false := by
  cases d <;> cases g <;> decide

/-- Each input to a gate is a unary function of the corresponding free bit.
    The terminal unary map can also be arbitrary. -/
def realization (op : Bool → Bool → Bool) (a b f : Bool → Bool) (x y : Bool) :=
  f (op (a x) (b y))

/-- The mixed difference of a unary map applied to a parity gate vanishes. -/
theorem parity_rectangle (a b f : Bool → Bool) :
    let R := realization Bool.xor a b f
    (R false false ^^ R false true) = (R true false ^^ R true true) := by
  simp only [realization]
  cases h : a false <;> cases k : a true <;>
    cases l : b false <;> cases m : b true <;> simp [Bool.xor_comm]

theorem parity_cannot_collect (a b f : Bool → Bool) (z : Bool)
    (h : ∀ x y, realization Bool.xor a b f x y = (y && (x ^^ z))) : False := by
  have h' := parity_rectangle a b f
  dsimp only at h'
  simp only [h] at h'
  cases z <;> contradiction

theorem and_cannot_collect (a b f : Bool → Bool)
    (h : ∀ x y, realization Bool.and a b f x y = (x ^^ y)) : False := by
  have needed : ∀ x, a x = true := by
    intro x
    cases h₁ : a x
    · have k := h x false
      have l := h x true
      simp only [realization, h₁, Bool.false_and] at k l
      have t := k.symm.trans l
      cases x <;> contradiction
    · rfl
  have k := h false false
  have l := h true false
  simp only [realization, needed] at k l
  exact Bool.false_ne_true (k.symm.trans l)

/-- A collapsing second input loses the ternary test for some third bit. -/
theorem dependence (x : Bool)
    (h : ∀ z : Bool, (false && (x ^^ z)) = (true && (x ^^ z))) : False := by
  have k := h (!x)
  cases x <;> contradiction

/-- Order the remaining first gates by increasing topological rank.
    stop is the first free split or the sink. -/
def collision (n : Nat) (stop : Nat → Nat) (i j : Nat) : Prop :=
  i < j ∧ j < n ∧ stop i = stop j

theorem except_two_rows (n : Nat) (row stop : Nat → Nat)
    (earlier : ∀ i j, collision n stop i j →
      ∀ l, l < n → row l ≠ row i → row l ≠ row j → l < j) :
    ∃ a b : Nat, ∀ i j, collision n stop i j →
      row i = a ∨ row i = b ∨ row j = a ∨ row j = b := by
  by_cases ex : ∃ j, ∃ i, collision n stop i j
  · obtain ⟨j, h⟩ := ex
    induction j using Nat.strongRecOn with
    | ind j step =>
      obtain ⟨i, hij⟩ := h
      by_cases old : ∃ v, v < j ∧ ∃ u, collision n stop u v
      · obtain ⟨v, hv, hu⟩ := old
        exact step v hv hu
      · refine ⟨row i, row j, ?_⟩
        intro u v huv
        by_cases a : row v = row i
        · exact Or.inr (Or.inr (Or.inl a))
        by_cases b : row v = row j
        · exact Or.inr (Or.inr (Or.inr b))
        exact False.elim (old ⟨v, earlier i j hij v huv.2.1 a b, u, huv⟩)
  · exact ⟨0, 0, fun i j h => False.elim (ex ⟨j, i, h⟩)⟩

/-- Translating the surviving graph counts back to the whole circuit.
    n data inputs per side, s remaining first gates, d free splits, h
    interior gates of the free graph and g original binary gates. -/
theorem size (n s r d h g : Nat) (sub : s ≤ n)
    (stops : s ≤ d + 1 + 4*r) (wires : s + d ≤ h + 1)
    (paid : 2*n + 3*(n-s) + s + h ≤ g) :
    5*n ≤ g + 4*r + 2 := by omega

#print axioms feedback
#print axioms last_edge
#print axioms parity_cannot_collect
#print axioms and_cannot_collect
#print axioms dependence
#print axioms except_two_rows
#print axioms size

end Sections
