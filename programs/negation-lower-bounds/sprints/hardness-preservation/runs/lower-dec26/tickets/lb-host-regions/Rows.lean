import Std

namespace Region.Rows

/-- Fibres in the order in which a reverse reading sees the bits.
    The two child weights are the numerators of the input probabilities. -/
abbrev Fibre := List Bool → Bool

def present : Nat → Fibre → Bool
  | 0, f => f []
  | r+1, f => present r (fun x => f (false :: x)) ||
              present r (fun x => f (true :: x))

/-- Multiply ordinary weights by seven at a split, eight if forced.
    Empty subtrees have weight zero. -/
def score (p q : Nat) : Nat → Fibre → Nat
  | 0, f => if f [] then 1 else 0
  | r+1, f =>
    let l := fun x => f (false :: x)
    let h := fun x => f (true :: x)
    (if present r h then 7 else 8) * p * score p q r l +
    (if present r l then 7 else 8) * q * score p q r h

theorem absent (p q r : Nat) (f : Fibre) (e : present r f = false) :
    score p q r f = 0 := by
  induction r generalizing f with
  | zero => simp [present] at e; simp [score,e]
  | succ r ih =>
    simp only [present, Bool.or_eq_false_iff] at e
    simp [score, ih _ e.1, ih _ e.2]

/-- Reverse moment per fibre after clearing both denominators. -/
theorem cap (p q : Nat) (a : 8*p ≤ 7*(p+q)) (b : 8*q ≤ 7*(p+q))
    (r : Nat) (f : Fibre) : score p q r f ≤ (7*(p+q))^r := by
  induction r generalizing f with
  | zero => simp [score]; split <;> decide
  | succ r ih =>
    let l := fun x => f (false :: x)
    let h := fun x => f (true :: x)
    rw [score, Nat.pow_succ, Nat.mul_comm ((7*(p+q))^r)]
    change (if present r h then 7 else 8) * p * score p q r l +
      (if present r l then 7 else 8) * q * score p q r h ≤ _
    cases el : present r l <;> cases eh : present r h
    · simp [absent p q r l el,absent p q r h eh]
    · simp only [absent p q r l el, Nat.mul_zero, Nat.zero_add, Bool.false_eq_true,
        if_false]
      exact Nat.mul_le_mul b (ih h)
    · simp only [absent p q r h eh, Nat.mul_zero, Nat.add_zero, Bool.false_eq_true,
        if_false]
      exact Nat.mul_le_mul a (ih l)
    · simp only [if_true]
      rw [Nat.mul_add 7 p q, Nat.add_mul, ← Nat.mul_add 7 p q]
      exact Nat.add_le_add (Nat.mul_le_mul_left _ (ih l)) (Nat.mul_le_mul_left _ (ih h))

variable {I A : Type}
abbrev Word (I : Type) := I → Prop

/-- An outside coordinate cannot be changed on the same label
    when only the optional coordinates and this one may move. -/
def blocked (f : Word I → A) (x r : Word I) (i : I) :=
  ¬r i ∧ ∀ y, f y = f x → (∀ j, ¬r j → j ≠ i → (y j ↔ x j)) → (y i ↔ x i)

theorem shrink (f : Word I → A) (x r s : Word I) (rs : ∀ j, r j → s j)
    (i : I) (b : blocked f x s i) : blocked f x r i :=
  ⟨fun ri => b.1 (rs _ ri), fun y e hy => b.2 y e
    (fun j ns => hy j (fun rj => ns (rs _ rj)))⟩

/-- The chosen pivot is the only witness element lost.
    The label agreement will be used to preserve a local response. -/
theorem one (f : Word I → A) (x r w : Word I) (i : I)
    (pivot : w i) (inside : ∀ j, w j → x j) (clear : ∀ j, w j → ¬r j)
    (free : ¬blocked f x r i) :
    ∃ y, f y = f x ∧ (∀ j, ¬r j → j ≠ i → (y j ↔ x j)) ∧
      (∀ j, (w j ∧ ¬y j) ↔ j = i) := by
  apply Classical.byContradiction
  intro none
  apply free
  refine ⟨clear i pivot, ?_⟩
  intro y e held
  refine ⟨fun _ => inside i pivot, fun _ => ?_⟩
  apply Classical.byContradiction
  intro ny
  apply none
  refine ⟨y,e,held,fun j => ⟨?_,?_⟩⟩
  · rintro ⟨wj,nj⟩
    exact Classical.byContradiction fun ne => nj ((held j (clear j wj) ne).mpr (inside j wj))
  · rintro rfl
    exact ⟨pivot,ny⟩

#print axioms absent
#print axioms cap
#print axioms shrink
#print axioms one

end Region.Rows
