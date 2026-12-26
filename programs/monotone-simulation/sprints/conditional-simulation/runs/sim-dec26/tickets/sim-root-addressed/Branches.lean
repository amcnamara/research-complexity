import Std

/- The head takes one scalar from each real child. A branch can use
   any subset needed for acceptance, even when the child has been
   reached through several guards. -/
namespace Branches

variable {I J : Type}

abbrev Data (I : Type) := I → Prop
def sub (x y : Data I) : Prop := ∀ i, x i → y i

def keep (pool : J → Prop) (Z : J → Data I → Data I) (x : Data I) : Data I :=
  fun i => x i ∧ ∀ j, pool j → Z j x i

theorem fixEach (pool : J → Prop) (Z : J → Data I → Data I)
    (dec : ∀ j x, sub (Z j x) x) (x : Data I) (fixed : keep pool Z x = x)
    (j : J) (hj : pool j) : Z j x = x := by
  funext i
  apply propext
  constructor
  · exact dec j x i
  · intro h
    have e : keep pool Z x i := by rw [fixed]; exact h
    exact e.2 j hj

theorem retain (pool : J → Prop) (Z : J → Data I → Data I)
    (x : Data I) (all : ∀ j, pool j → Z j x = x) :
    keep pool Z x = x := by
  funext i
  apply propext
  constructor
  · exact fun hx => hx.1
  · intro hx
    exact ⟨hx, fun j hj => by rw [all j hj]; exact hx⟩

def sign (pool : J → Prop) (a : J → Nat → Nat) (t : Nat) (j : J) : Prop :=
  pool j ∧ t ≤ a j t

def down (pool : J → Prop) (a : J → Nat → Nat) : Prop :=
  ∀ j, pool j → ∀ u v, u ≤ v → v ≤ a j v → u ≤ a j u

theorem carry (pool : J → Prop) (a : J → Nat → Nat) (ord : down pool a)
    (u v : Nat) (le : u ≤ v) : sub (sign pool a v) (sign pool a u) := by
  intro j h
  exact ⟨h.1, ord j h.1 u v le h.2⟩

variable (P : Data J → Prop)
    (incr : ∀ x y, sub x y → P x → P y)
include incr

theorem low (pool : J → Prop) (a : J → Nat → Nat) (ord : down pool a)
    (m w k : Nat) (fit : w ≤ k) (accept : P pool)
    (needed : ∀ j, pool j → m-w ≤ a j (m-w)) :
    P (sign pool a (m-k)) := by
  have base : P (sign pool a (m-w)) :=
    incr _ _ (fun j hj => ⟨hj, needed j hj⟩) accept
  exact incr _ _ (carry pool a ord _ _ (by omega)) base

theorem high (pool : J → Prop) (a : J → Nat → Nat) (ord : down pool a)
    (m w k r : Nat) (fit : k+r ≤ w) (actual : Data J)
    (delivers : ∀ j, pool j → m+r-w ≤ a j (m+r-w) → actual j)
    (reject : ¬P actual) : ¬P (sign pool a (m-k)) := by
  intro yes
  have h := carry pool a ord (m+r-w) (m-k) (by omega)
  exact reject (incr _ _ (fun j hj => delivers j (h j hj).1 (h j hj).2) yes)

#print axioms fixEach
#print axioms retain
#print axioms carry
#print axioms low
#print axioms high
end Branches
