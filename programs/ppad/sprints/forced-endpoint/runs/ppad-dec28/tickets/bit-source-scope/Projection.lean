import Std

/- No dependencies on downloaded code. -/
namespace EndpointProjection

def strict {A : Type} (s : A) (S P : A → A) : Prop :=
  P s = s ∧ S s ≠ s ∧ P (S s) = s

def answer {A : Type} (s : A) (S P : A → A) (x : A) : Prop :=
  x ≠ s ∧ ((P (S x) = x ∧ S (P x) ≠ x) ∨ (P (S x) ≠ x ∧ S (P x) = x))

section
variable {A B : Type} {s : A} {t : B} {S P : A → A} {U V : B → B}

/-- The two endpoint directions suffice for equality of colour sets,
    even before imposing agreement. -/
theorem colourSet (enc : A → B) (dec : B → A) (read : A → Bool) (wire : B → Bool)
    (lifted : ∀ x, answer s S P x → answer t U V (enc x))
    (sound : ∀ y, answer t U V y → answer s S P (dec y))
    (left : ∀ x, dec (enc x) = x)
    (proj : ∀ y, wire y = read (dec y)) (b : Bool) :
    (∃ y, answer t U V y ∧ wire y = b) ↔ (∃ x, answer s S P x ∧ read x = b) := by
  constructor
  · rintro ⟨y, hy, hb⟩
    exact ⟨dec y, sound y hy, (proj y).symm.trans hb⟩
  · rintro ⟨x, hx, hb⟩
    exact ⟨enc x, lifted x hx, by rw [proj, left, hb]⟩

theorem relabel (s : A) (S P p : A → A) (twice : ∀ x, p (p x) = x)
    (fix : p s = s) (x : A) :
    let S' := fun y => p (S (p y))
    let P' := fun y => p (P (p y))
    (strict s S' P' ↔ strict s S P) ∧
    (answer s S' P' (p x) ↔ answer s S P x) := by
  have inj : ∀ u v, p u = p v ↔ u = v := by
    intro u v
    exact ⟨fun h => by simpa only [twice] using congrArg p h, congrArg p⟩
  have eqs : ∀ u, p u = s ↔ u = s := by
    intro u
    simpa only [fix] using inj u s
  simp only [strict, answer, fix, twice, ne_eq, inj, eqs, and_self]
end

/- LSZ Thm 3.11 on one bit, V true, no check bits. T drops w.
   Phi(u,w) = (w xor (!u), u) since P is constantly false.
   P* = T after Phi inverse. -/
def smallS (x : Bool) := !x
def smallP (_ : Bool) := false
def starS (x : Bool × Bool) := (x.2 ^^ (!x.1), x.1)
def starP (x : Bool × Bool) := (x.2, false)

theorem wrongWire :
    strict false smallS smallP ∧
    strict (false, false) starS starP ∧
    (∀ x, answer false smallS smallP x ↔ x = true) ∧
    (∀ u w, answer (false, false) starS starP (u, w) ↔ u = false ∧ w = true) := by
  unfold strict answer
  decide

/- Lee Lemma 3.1, both sides of a mutual edge, by finite cases. -/
def update (bad : Bool) (q : Bool × Bool × Bool) :=
  (bad, q.1 && (!q.2.2), q.2.1)

theorem twoVisits (b c : Bool) (q : Bool × Bool × Bool) :
    update c (update b q) = q ↔
    b = false ∧ c = false ∧ q = (false, false, false) := by
  obtain ⟨i,j,k⟩ := q
  cases b <;> cases c <;> cases i <;> cases j <;> cases k <;> decide

#print axioms colourSet
#print axioms relabel
#print axioms wrongWire
#print axioms twoVisits
end EndpointProjection
