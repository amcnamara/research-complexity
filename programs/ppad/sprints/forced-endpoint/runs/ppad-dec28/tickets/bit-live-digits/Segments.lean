import Std

namespace LiveSegments

abbrev Word (I : Type) := I → Bool
abbrev Rule (I : Type) := Word I → Word I
variable {I : Type}

def outside (A : I → Prop) (x z : Word I) := ∀ i, ¬ A i → x i = z i

-- Comparing a diagonal with the mixed setting, a difference in one
-- region cannot affect the successor outside it.
def confined (A : I → Prop) (f h : Rule I) :=
  ∀ x z, outside A x z → outside A (f x) (h z)

-- For every predecessor record we can pick a diagonal, including the
-- returned bit at the same index in the agreement.
def returns (A B : I → Prop) (p q r : Rule I) :=
  ∀ i, (¬ A i ∧ ∀ x z, outside A x z → p x i = r z i) ∨
       (¬ B i ∧ ∀ y z, outside B y z → q y i = r z i)

def valid (f g : Rule I) (x : Word I) : Nat → Prop
  | 0 => True
  | n+1 => g (f x) = x ∧ valid f g (f x) n

def changes (c : I) (f : Rule I) (x : Word I) : Nat → Nat
  | 0 => 0
  | n+1 => (if x c = f x c then 0 else 1) + changes c f (f x) n

variable {A B : I → Prop} {x y z : Word I} {f g h p q r : Rule I}

theorem crossing (close : confined A f h) (agree : outside A x z)
    (c : I) (clear : ¬ A c) (n : Nat) :
    changes c f x n = changes c h z n := by
  induction n generalizing x z with
  | zero => rfl
  | succ n ih =>
    have next := close x z agree
    rw [changes, changes, agree c clear, next c clear, ih next]

theorem step (u : p (f x) = x) (v : q (g y) = y)
    (a : outside A x z) (b : outside B y z)
    (a' : outside A (f x) (h z)) (b' : outside B (g y) (h z))
    (checks : returns A B p q r) : r (h z) = z := by
  funext i
  rcases checks i with ⟨na,l⟩ | ⟨nb,l⟩
  · rw [← l _ _ a', u]
    exact a i na
  · rw [← l _ _ b', v]
    exact b i nb

theorem survive (ca : confined A f h) (cb : confined B g h)
    (checks : returns A B p q r) (a : outside A x z) (b : outside B y z)
    {n i j : Nat} (li : n ≤ i) (lj : n ≤ j)
    (left : valid f p x i) (right : valid g q y j) :
    valid h r z n := by
  induction n generalizing i j x y z with
  | zero => trivial
  | succ n ih =>
    cases i with
    | zero => omega
    | succ i =>
      cases j with
      | zero => omega
      | succ j =>
        obtain ⟨u,left⟩ := left
        obtain ⟨v,right⟩ := right
        have a' := ca x z a
        have b' := cb y z b
        exact ⟨step u v a b a' b' checks, ih a' b' (by omega) (by omega) left right⟩

theorem splice (ca : confined A f h) (cb : confined B g h)
    (checks : returns A B p q r) (c : I) (na : ¬ A c) (nb : ¬ B c)
    {i j T : Nat} (left : valid f p x i) (right : valid g q x j)
    (one : changes c f x i = T) (two : changes c g x j = T) :
    valid h r x (min i j) ∧ changes c h x (min i j) = T := by
  have a : outside A x x := fun _ _ => rfl
  have b : outside B x x := fun _ _ => rfl
  refine ⟨survive ca cb checks a b (Nat.min_le_left _ _) (Nat.min_le_right _ _) left right, ?_⟩
  rcases Nat.le_total i j with le|le
  · rw [Nat.min_eq_left le, ← crossing ca a c na, one]
  · rw [Nat.min_eq_right le, ← crossing cb b c nb, two]

-- Replacing one coordinate of a record does not require fixed names
-- on both diagonals, only agreement with one diagonal on its actual inputs.
def depends (s : I → Prop) (u : Word I → Bool) :=
  ∀ x y : Word I, (∀ j, s j → x j = y j) → u x = u y

theorem avoid {s : I → Prop} {u v : Word I → Bool}
    (same : u = v) (locality : depends s u) (miss : ∀ j, s j → ¬ A j) :
    ∀ x z, outside A x z → u x = v z := by
  intro x z e
  rw [← same]
  exact locality x z (fun j hj => e j (miss j hj))

-- Local loop on one pair of old records in the nonzero tag.
theorem fork (a b : Bool) :
    (∃ x y : Bool, y = (x ^^ a) ∧ x = (y && b)) ↔ (a && b) = false := by
  cases a <;> cases b <;> decide

theorem reset (x y : Bool) : (y = (x ^^ false) ∧ x = (y && false)) ↔
    x = false ∧ y = false := by
  cases x <;> cases y <;> decide

#print axioms crossing
#print axioms step
#print axioms survive
#print axioms splice
#print axioms avoid
#print axioms fork
#print axioms reset
end LiveSegments
