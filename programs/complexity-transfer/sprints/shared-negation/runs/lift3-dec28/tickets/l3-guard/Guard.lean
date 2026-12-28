import Std

/-! Producer readings are genuine only through the first wrong replacement.
    No assumption on either bit of later pairs, nor on the tail in that case. -/
namespace PrefixGuard

def gate (p z y : Bool) : Bool := (p && z) || ((p || z) && y)

def sweep : List (Bool × Bool) → Bool → Bool
  | [], y => y
  | (p,z) :: rest, y => gate p z (sweep rest y)

-- End of the cut prefix. With no error, the tail must have the target sign.
-- With an error, the colliding pair must have the target sign.
inductive Safe (sign : Bool) : List (Bool × Bool) → Bool → Prop
  | done : Safe sign [] sign
  | pass (p : Bool) {rest y} :
      Safe sign rest y → Safe sign ((p,!p) :: rest) y
  | force (rest y) : Safe sign ((sign,sign) :: rest) y

theorem firstError {sign pairs y} (h : Safe sign pairs y) : sweep pairs y = sign := by
  induction h with
  | done => rfl
  | pass p _ ih => cases p <;> simp [sweep, gate, ih]
  | force => cases sign <;> simp [sweep, gate]

-- A guard taking the observed prefix in reverse order and the next producer.
-- Evaluation here only follows a matching prefix. True/false continuations are
-- allowed to be different and need be correct only at their own tie.
abbrev Strategy := List Bool → Bool → Bool

def play (z : Strategy) (y : Bool) (u : List Bool) : List Bool → Bool
  | [] => y
  | p :: rest => gate p (z u p) (play z y (p :: u) rest)

-- Local cross demands imply correct play. At a low positive z must be true.
-- At a high negative z must be false. A first collision may stop the demands.
def legal (z : Strategy) (sign : Bool) (u : List Bool) : List Bool → Prop
  | [] => True
  | p :: rest => (p = sign ∨ z u p = sign) ∧
      (z u p = !p → legal z sign (p :: u) rest)

theorem localSuffices (z : Strategy) (s : Bool) (u ps : List Bool)
    (h : legal z s u ps) : play z s u ps = s := by
  induction ps generalizing u with
  | nil => rfl
  | cons p ps ih =>
    rw [legal] at h
    rw [play]
    by_cases eq : z u p = !p
    · rw [ih _ (h.2 eq), eq]
      cases p <;> rfl
    · have req := h.1
      cases p <;> cases s <;> cases v : z u _ <;> simp_all [gate]

-- A common history followed by a low positive and high negative. Strategies
-- are ordered whenever the prefix is the same and the producer bits ordered.
private theorem noDrop : ¬(true ≤ false) := by decide

theorem conflict (a b : Strategy)
    (ordered : ∀ u p q, p ≤ q → a u p ≤ b u q)
    (u t l r : List Bool) (x y : Bool) :
    play a x u (t ++ false :: l) ≤ play b y u (t ++ true :: r) := by
  induction t generalizing u with
  | nil =>
    have h := ordered u false true (by decide)
    simp only [List.nil_append, play]
    cases ha : a u false <;> cases hb : b u true <;> simp_all [gate, noDrop]
  | cons p t ih =>
    have h := ordered u p p (by cases p <;> decide)
    have h' := ih (p :: u)
    simp only [List.cons_append, play]
    cases p <;> cases ha : a u _ <;> cases hb : b u _ <;> simp_all [gate, noDrop]

#print axioms firstError
#print axioms localSuffices
#print axioms conflict
end PrefixGuard
