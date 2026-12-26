import Std

/- Cost arithmetic for a reduction from a bipartite separating host.
   Graph facts enter as the degree and simplicity inequalities below.
   No assumption about a particular construction of hard hosts is made. -/
namespace BottomCost

structure Piece where
  left : Nat
  right : Nat
  edges : Nat
  nonempty : 1 ≤ left + right
  simple : edges ≤ left * right
  leftDegree : edges ≤ 3 * left
  rightDegree : edges ≤ 3 * right

/-- For a component on v vertices, its contribution m-v+1 is at most
    2v/3. The form without subtraction also covers isolated vertices. -/
theorem component (p : Piece) : 3 * (p.edges + 1) ≤ 5 * (p.left + p.right) := by
  obtain ⟨l, r, m, pos, simple, left, right⟩ := p
  change 3 * (m+1) ≤ 5 * (l+r)
  by_cases big : 6 ≤ l+r
  · omega
  have small : l = 0 ∨ l = 1 ∨ l = 2 ∨ r = 0 ∨ r = 1 ∨ r = 2 := by omega
  rcases small with h | h | h | h | h | h <;>
    simp [h, Nat.mul_succ, Nat.succ_mul] at simple <;> omega

def vertices : List Piece → Nat
  | [] => 0
  | p :: ps => p.left + p.right + vertices ps

def count : List Piece → Nat
  | [] => 0
  | p :: ps => p.edges + count ps

def nullity (ps : List Piece) := count ps + ps.length - vertices ps

theorem bound (ps : List Piece) :
    3 * (count ps + ps.length) ≤ 5 * vertices ps := by
  induction ps with
  | nil => simp [count, vertices]
  | cons p ps ih =>
    have h := component p
    simp only [count, vertices, List.length_cons]
    omega

def side (n D : Nat) := min n (3*D/4)

theorem fits (n D : Nat) (ps : List Piece) (v : vertices ps = 2*side n D) :
    nullity ps ≤ D := by
  have h := bound ps
  unfold nullity
  unfold side at v
  omega

theorem scale (n D : Nat) :
    side n D ≤ n ∧ 3 * min n D ≤ 4 * side n D + 3 := by
  unfold side
  omega

theorem padding (ps : List Piece) (p : Piece) (a : p.left = 1)
    (b : p.right = 1) (e : p.edges = 1) :
    nullity (p :: ps) = nullity ps := by
  simp only [nullity, count, vertices, List.length_cons, a, b, e]
  omega

/-- If even the original n² input wires are charged as nodes in a
    separator, that cost is already controlled by the fan-in bound. -/
theorem nodes (s n lower : Nat) (essential : n*n ≤ s+1)
    (host : lower ≤ s + n*n + 2) : lower ≤ 2*(s+2) := by
  omega

/-- Weak and one-sided specifications agree whenever every positive
    input contains a positive input in the promise. -/
theorem promote {X : Type} (sub : X → X → Prop) (yes small accepts : X → Prop)
    (witness : ∀ x, yes x → ∃ y, sub y x ∧ small y ∧ yes y)
    (mono : ∀ y x, sub y x → accepts y → accepts x)
    (onDomain : ∀ y, small y → (accepts y ↔ yes y)) :
    (∀ x, yes x → accepts x) ∧ (∀ x, small x → ¬ yes x → ¬ accepts x) := by
  constructor
  · intro x hx
    obtain ⟨y, below, ok, hy⟩ := witness x hx
    exact mono y x below ((onDomain y ok).mpr hy)
  · exact fun x hx => mt (onDomain x hx).mp

#print axioms component
#print axioms fits
#print axioms scale
#print axioms padding
#print axioms nodes
#print axioms promote
end BottomCost
