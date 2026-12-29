import Mathlib.Data.Nat.Basic

namespace SharedAmplification

variable {F X : Type*}
abbrev Tape (F : Type*) := ℕ → F

/-- Coordinates start at one. -/
def agreesThrough (r : ℕ) (x y : Tape F) := ∀ i, 0 < i → i ≤ r → x i = y i

def edge (r w : ℕ) (x y : Tape F) :=
  ∀ i, r-w < i → i ≤ r+w → x i = y i

def band (r w : ℕ) (P : Tape F → Tape F) :=
  (∀ x y, agreesThrough r (P x) (P y) → agreesThrough (r-w) x y) ∧
  (∀ x y, agreesThrough (r+w) x y → agreesThrough r (P x) (P y))

def splice (r w : ℕ) (B Z : Tape F) : Tape F :=
  fun i => if r-w < i ∧ i ≤ r+w then Z i else B i

variable {r w s g t : ℕ} {B Z : Tape F}
  {receiver sender : Tape F → Tape F}

theorem queryAgrees (ok : band r w receiver)
    (eq : agreesThrough r (receiver Z) (receiver B)) :
    agreesThrough (r+w) Z (splice r w B Z) := by
  intro i pos hi
  unfold splice
  split
  · rfl
  · exact ok.1 Z B eq i pos (by omega)

/-- The very same record is available for every other projection,
    with no auxiliary variable at that other projection. -/
theorem queryAvailable (ok : band r w receiver) (send : band r w sender)
    (eq : agreesThrough r (receiver Z) (receiver B)) :
    agreesThrough r (sender Z) (sender (splice r w B Z)) :=
  send.2 _ _ (queryAgrees ok eq)

theorem readWhole (ok : band r w receiver)
    (eq : agreesThrough r (receiver Z) (receiver B)) (tail : edge r w Z B) :
    agreesThrough (r+w) Z B := by
  intro i pos hi
  by_cases h : i ≤ r-w
  · exact ok.1 _ _ eq i pos h
  · exact tail i (by omega) hi

/-- Identification holds for all responding versions separately, even at
    a rank guess below the true rank and with no onto hypothesis. -/
theorem sameRecord (C : X → Tape F) (permit : X → Prop)
    (ok : band r w receiver) (send : band r w sender)
    (rank : t ≤ r+g-1) (slack : g+s ≤ w)
    (inj : ∀ x y, permit x → permit y → agreesThrough (t+s) (C x) (C y) → x = y)
    (x y : X) (hx : permit x) (hy : permit y)
    (eq : agreesThrough r (receiver (C x)) (receiver B))
    (response : agreesThrough r (sender (C y)) (sender (splice r w B (C x))))
    (tail : edge r w (C y) (C x)) : y = x := by
  apply inj y x hy hx
  intro i pos hi
  have le : i ≤ r+w := by omega
  by_cases h : i ≤ r-w
  · exact (send.1 _ _ response i pos h).trans (queryAgrees ok eq i pos le).symm
  · exact tail i (by omega) le

/-- Only the last new coordinate has to be fetched. -/
theorem shift (base : edge r w Z B) (fresh : Z (r+w+1) = B (r+w+1)) :
    edge (r+1) w Z B := by
  intro i lower upper
  by_cases h : i = r+w+1
  · rw [h, fresh]
  · exact base i (by omega) (by omega)

/-- A rank profile with slack s can lose nothing at a first-stage
    midpoint except the random block loss. -/
theorem midpoint (d l U ρ : ℕ)
    (left : min d (ρ-s) ≤ l) (right : min (d+4*s) (ρ-s) ≤ U)
    (full : ρ+s ≤ d+4*s → ρ ≤ U) :
    min (d+2*s) ρ ≤ min (l+2*s) U := by omega

theorem secondBlock (d L x l U ρ f : ℕ) (hx : x ≤ L)
    (left : min d ρ ≤ l+f) (right : min (d+L) ρ ≤ U+f) :
    min (d+x) ρ ≤ min (l+x) U + f := by omega

#print axioms queryAgrees
#print axioms queryAvailable
#print axioms readWhole
#print axioms sameRecord
#print axioms shift
#print axioms midpoint
#print axioms secondBlock
end SharedAmplification
