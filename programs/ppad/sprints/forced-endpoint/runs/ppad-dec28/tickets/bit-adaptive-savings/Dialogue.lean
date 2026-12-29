import Std

namespace Dialogue

-- The state is the first reply that differed from the corresponding
-- nuisance digit. It is computed from the previous replies and the vertex.
def next (s : Option Bool) (x y : Bool) : Option Bool :=
  match s with
  | some b => some b
  | none => if x = y then none else some y

def valid (u v : Bool) : Option Bool → List Bool → List Bool → Prop
  | _, [], [] => True
  | s, x::xs, y::ys =>
      (y = u ∨ y = v ∨ y = s.getD x) ∧ valid u v (next s x y) xs ys
  | _, _, _ => False

def tailBit (init : Bool) : List Bool → Bool
  | [] => init
  | y::ys => tailBit y ys

theorem latched (u v b : Bool) (good : b = u ∨ b = v) (xs ys : List Bool)
    (ok : valid u v (some b) xs ys) :
    tailBit b ys = u ∨ tailBit b ys = v := by
  induction xs generalizing b ys with
  | nil => cases ys <;> simp_all [valid, tailBit]
  | cons x xs ih =>
    cases ys with
    | nil => simp [valid] at ok
    | cons y ys =>
      simp only [valid, Option.getD_some, next] at ok
      cases ys with
      | nil =>
        simp only [tailBit]
        rcases ok.1 with e | e | e
        · exact Or.inl e
        · exact Or.inr e
        · exact e.symm ▸ good
      | cons z zs =>
        have step : tailBit b (z :: zs) = u ∨ tailBit b (z :: zs) = v :=
          ih b good (z :: zs) ok.2
        exact step

theorem pairReply (u v init : Bool) (xs ys : List Bool)
    (ok : valid u v none xs ys) :
    xs = ys ∨ tailBit init ys = u ∨ tailBit init ys = v := by
  induction xs generalizing init ys with
  | nil => cases ys <;> simp_all [valid]
  | cons x xs ih =>
    cases ys with
    | nil => simp [valid] at ok
    | cons y ys =>
      simp only [valid, Option.getD_none] at ok
      by_cases eq : x = y
      · have h := ih y ys (by simpa [next, eq] using ok.2)
        simpa [eq, tailBit] using h
      · have good : y = u ∨ y = v := by
          rcases ok.1 with e | e | e
          · exact Or.inl e
          · exact Or.inr e
          · exact (eq e.symm).elim
        exact Or.inr (latched u v y good xs ys (by simpa [next, eq] using ok.2))

-- Complementing only the third-role value.
theorem single (u v x y z : Bool)
    (left : y = u ∨ y = v ∨ y = x)
    (flip : z = u ∨ z = v ∨ z = (!x)) :
    (y = z → y = u ∨ y = v) ∧ (y ≠ z → u = v → x = y) := by
  revert left flip
  cases u <;> cases v <;> cases x <;> cases y <;> cases z <;> decide

-- Neither diagonal gave an equal pair in either position.
theorem twoPrefixes (b c : Bool) (x f g : Fin 2 → Bool)
    (same : ∀ i, b = c → x i = f i)
    (opposite : ∀ i, b = (!c) → x i = g i) :
    x = f ∨ x = g := by
  by_cases eq : b = c
  · exact Or.inl (funext fun i => same i eq)
  have neq : b = (!c) := by cases b <;> cases c <;> simp_all
  exact Or.inr (funext fun i => opposite i neq)

def right (b c y z : Bool) : Bool :=
  if y = z then b == y else c == y

theorem selectDigit (b c y z : Bool) (e₁ e₂ : Prop)
    (h₁ : e₁ ∨ y = b ∨ y = c) (h₂ : e₂ ∨ z = b ∨ z = !c) :
    e₁ ∨ e₂ ∨ right b c y z = true := by
  rcases h₁ with e | h₁
  · exact Or.inl e
  rcases h₂ with e | h₂
  · exact Or.inr (Or.inl e)
  right
  right
  cases b <;> cases c <;> cases y <;> cases z <;> simp_all [right]

-- a and c indicate membership in the two exception lists.
-- g means that the selected digit is correct.
theorem repair (a g c u v : Bool)
    (prior : a = true ∨ g = true)
    (h : c = true ∨ u = (!a) ∨ u = g)
    (last : u = true → v = (!a) ∨ v = g ∨ v = (!c)) :
    if u && v then g = true else a = true ∨ c = true := by
  revert prior h last
  cases a <;> cases g <;> cases c <;> cases u <;> cases v <;> decide

#print axioms pairReply
#print axioms single
#print axioms twoPrefixes
#print axioms selectDigit
#print axioms repair

end Dialogue
