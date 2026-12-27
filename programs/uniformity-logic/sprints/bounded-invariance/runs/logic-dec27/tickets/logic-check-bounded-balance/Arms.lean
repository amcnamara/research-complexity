import Std

namespace CheckedArm

variable {V C P : Type}

/-- Adjacency here is restricted to the vertices left after deleting leaves once. -/
inductive Walk (E : V → V → Prop) : Nat → V → V → Prop where
  | nil (x) : Walk E 0 x x
  | cons {x y z n} (step : E x y) (rest : Walk E n y z) : Walk E (n+1) x z

/-- The two successive arms form a chain of length 2k+1. Every inner
    vertex has all its remaining neighbors on the chain. For a tail
    repeat the reduced endpoint and reflect the chain to its root. Only
    backward steps from the first k positions need to exist.
    No global injectivity of the chain or distinct endpoints are assumed. -/
structure Strip (E : V → V → Prop) (hub : V → Prop) (k : Nat) (a : Nat → V) : Prop where
  start : hub (a 0)
  plain : ∀ i, 0 < i → i ≤ 2*k → ¬hub (a i)
  closed : ∀ i, 0 < i → i ≤ 2*k → ∀ y, E (a i) y → y = a (i-1) ∨ y = a (i+1)
  back : ∀ i, 0 < i → i ≤ k → E (a i) (a (i-1))

variable {E : V → V → Prop} {hub : V → Prop}
variable {k l : Nat} {a b : Nat → V}

theorem inward (ha : Strip E hub k a) {i : Nat} (small : i ≤ k) :
    Walk E i (a i) (a 0) := by
  induction i with
  | zero => exact Walk.nil _
  | succ i ih => exact Walk.cons (ha.back (i+1) (by omega) small) (ih (by omega))

/-- A walk at most as long as the inward route cannot reach a rival
    hub. The second inequality leaves enough checked chain on the right. -/
theorem firstHub (ha : Strip E hub k a) {i n : Nat} {y : V}
    (walk : Walk E n (a i) y) (goal : hub y) (left : n ≤ i) (right : i+n ≤ 2*k) :
    y = a 0 := by
  induction n generalizing i with
  | zero =>
    cases walk
    by_cases z : i = 0
    · rw [z]
    · exact False.elim ((ha.plain i (by omega) (by omega)) goal)
  | succ n ih =>
    cases walk with
    | cons edge rest =>
      rcases ha.closed i (by omega) (by omega) _ edge with e | e
      · rw [e] at rest
        exact ih rest (by omega) (by omega)
      · rw [e] at rest
        exact ih rest (by omega) (by omega)

theorem uniqueHub (ha : Strip E hub k a) (hb : Strip E hub l b)
    {i j : Nat} (hi : i ≤ k) (hj : j ≤ l) (same : a i = b j) : a 0 = b 0 := by
  rcases Nat.le_total i j with ij | ji
  · have path := inward ha hi
    rw [same] at path
    exact firstHub hb path ha.start ij (by omega)
  · have path := inward hb hj
    rw [← same] at path
    exact (firstHub ha path hb.start ji (by omega)).symm

/-- 'base' sends a deleted leaf to its neighbor and fixes all other
    positions. 'read' returns a cell at a hub by the intrinsic port
    tests there. The per-position premises are local to each checked
    cell and its joined arms. -/
def Located (E : V → V → Prop) (hub : V → Prop)
    (base : V → V) (read : V → Option C) (r : C) (x : V) : Prop :=
  ∃ k i a, Strip E hub k a ∧ i ≤ k ∧ base x = a i ∧ read (a 0) = some r

theorem separate {base : V → V} {read : V → Option C} {point : C × P → V}
    (loc : ∀ r p, Located E hub base read r (point (r,p)))
    (distinct : ∀ r p q, point (r,p) = point (r,q) → p = q) :
    ∀ u v, point u = point v → u = v := by
  rintro ⟨r,p⟩ ⟨s,q⟩ same
  obtain ⟨k,i,a,ha,hi,ea,ra⟩ := loc r p
  obtain ⟨l,j,b,hb,hj,eb,rb⟩ := loc s q
  have h := uniqueHub ha hb hi hj (ea.symm.trans ((congrArg base same).trans eb))
  have rs := Option.some.inj (ra.symm.trans ((congrArg read h).trans rb))
  subst s
  rw [distinct r p q same]

#print axioms firstHub
#print axioms uniqueHub
#print axioms separate
end CheckedArm
