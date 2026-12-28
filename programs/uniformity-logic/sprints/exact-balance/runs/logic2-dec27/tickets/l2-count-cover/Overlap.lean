import Std

/-!
A pair gives one undirected edge. The two sides A and B are Boolean
membership functions. The quantities i and j in (4) are inside A B and
inside B A, while a and b are outside A B and outside B A.
-/
namespace CoverCut
variable {V : Type}
abbrev Edges (V : Type) := List (V × V)
abbrev SetOf (V : Type) := V → Bool

def join (A B : SetOf V) : SetOf V := fun v => A v || B v
def step (A : SetOf V) (e : V × V) : Nat :=
  if A e.1 = A e.2 then 0 else 1

def inner (A B : SetOf V) (e : V × V) : Nat :=
  if A e.1 && A e.2 then step B e else 0
def outer (A B : SetOf V) (e : V × V) : Nat :=
  if B e.1 || B e.2 then 0 else step A e

def cut (g : Edges V) (A : SetOf V) : Nat := (g.map (step A)).sum
def inside (g : Edges V) (A B : SetOf V) : Nat := (g.map (inner A B)).sum
def outside (g : Edges V) (A B : SetOf V) : Nat := (g.map (outer A B)).sum

private theorem single (A B : SetOf V) (e : V × V) :
    step (join A B) e + inner A B e ≤ step B e + outer A B e ∧
    step (join A B) e + inner B A e ≤ step A e + outer B A e ∧
    step (join A B) e + inner A B e + inner B A e ≤ step A e + step B e := by
  unfold inner outer step join
  cases A e.1 <;> cases A e.2 <;> cases B e.1 <;> cases B e.2 <;> decide

theorem charges (g : Edges V) (A B : SetOf V) :
    cut g (join A B) + inside g A B ≤ cut g B + outside g A B ∧
    cut g (join A B) + inside g B A ≤ cut g A + outside g B A ∧
    cut g (join A B) + inside g A B + inside g B A ≤ cut g A + cut g B := by
  unfold cut inside outside
  induction g with
  | nil => simp
  | cons e g ih =>
    have h := single A B e
    simp only [List.map_cons, List.sum_cons]
    omega

/-- Consequence of the terminal property.
An edge inside B crossing A puts a terminal of A in the intersection.
An edge outside B crossing A puts one in the difference.
Then the internal cut of A separating them has size at least two. -/
def Terminals (g : Edges V) (A : SetOf V) : Prop :=
  cut g A = 3 → ∀ B : SetOf V,
    0 < inside g B A → 0 < outside g A B → 2 ≤ inside g A B

/-- The two positive internal cuts follow from connectedness and
proper overlap. No global edge-connectivity assumption is used. -/
theorem overlap (g : Edges V) (A B : SetOf V)
    (ca : cut g A ≤ 3) (cb : cut g B ≤ 3)
    (ia : 0 < inside g A B) (ib : 0 < inside g B A)
    (ta : Terminals g A) (tb : Terminals g B) :
    cut g (join A B) ≤ 2 := by
  have h := charges g A B
  by_cases d : cut g (join A B) ≤ 2
  · exact d
  have a : 0 < outside g A B := by omega
  have b : 0 < outside g B A := by omega
  have x : cut g A = 3 → 2 ≤ inside g A B := fun e => ta e B ib a
  have y : cut g B = 3 → 2 ≤ inside g B A := fun e => tb e A ia b
  omega

#print axioms charges
#print axioms overlap
end CoverCut
