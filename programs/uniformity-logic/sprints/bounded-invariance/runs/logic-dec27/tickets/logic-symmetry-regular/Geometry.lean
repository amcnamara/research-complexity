import Std

namespace CubicGeometry

variable {V : Type}

inductive Walk (E : V → V → Prop) : V → Nat → V → Prop where
  | stay (x : V) : Walk E x 0 x
  | first {x y z : V} {n : Nat} : E x y → Walk E y n z → Walk E x (n+1) z

-- R x l r lists all occurrences with their route lengths to the
-- two ends. This is a relation, so no prior disjointness is assumed.
structure Route (E : V → V → Prop) (hub : V → Prop) (a : V)
    (R : V → Nat → Nat → Prop) : Prop where
  left : ∀ x r, R x 0 r → x = a
  interior : ∀ x l r, R x l r → 0 < l → 0 < r → ¬hub x
  lift : ∀ x y l r, R x l r → 0 < l → 0 < r → E x y →
    ∃ u v, R y u v ∧ l ≤ u+1 ∧ r ≤ v+1

variable {E : V → V → Prop} {hub : V → Prop} {a b x z : V}
variable {R : V → Nat → Nat → Prop}

-- If we reach any hub without using more than the shorter length,
-- the route must end at the designated endpoint.
theorem forced (axis : Route E hub a R) (hz : hub z)
    {n : Nat} (p : Walk E x n z) :
    ∀ l r, R x l r → n ≤ l → n < r → z = a := by
  induction p with
  | stay x =>
    intro l r hr _ pos
    cases l with
    | zero => exact axis.left _ _ hr
    | succ l => exact False.elim (axis.interior _ _ _ hr (Nat.succ_pos _) pos hz)
  | first edge rest ih =>
    intro l r hr le lt
    obtain ⟨u, v, child, left, right⟩ := axis.lift _ _ _ _ hr (by omega) (by omega) edge
    exact ih hz u v child (by omega) (by omega)

def Closest (E : V → V → Prop) (hub : V → Prop) (x a : V) : Prop :=
  hub a ∧ ∃ l, Walk E x l a ∧ ∀ b m, hub b → Walk E x m b → m ≤ l → b = a

theorem closest (axis : Route E hub a R) (ha : hub a) {l r : Nat}
    (hr : R x l r) (short : l < r) (reach : Walk E x l a) : Closest E hub x a := by
  refine ⟨ha, l, reach, ?_⟩
  intro b m hb p le
  exact forced axis hb p _ _ hr le (Nat.lt_of_le_of_lt le short)

theorem unique (p : Closest E hub x a) (q : Closest E hub x b) : a = b := by
  obtain ⟨ha, i, u, f⟩ := p
  obtain ⟨hb, j, v, g⟩ := q
  rcases Nat.le_total i j with le | le
  · exact g a i ha u le
  · exact (f b j hb v le).symm

-- Each covered vertex has an anchor (possibly on a different arm).
-- Hub roles and the inward walk give a common cell at a common hub.
theorem noOverlap {C : Type} (member : C → V → Prop)
    (anchor : ∀ c x, member c x → ∃ a, member c a ∧ Closest E hub x a)
    (identify : ∀ c d a, hub a → member c a → member d a → c = d)
    {c d : C} (hc : member c x) (hd : member d x) : c = d := by
  obtain ⟨a, ha, pa⟩ := anchor c x hc
  obtain ⟨b, hb, pb⟩ := anchor d x hd
  obtain rfl := unique pa pb
  exact identify c d a pa.1 ha hb

#print axioms forced
#print axioms closest
#print axioms unique
#print axioms noOverlap

end CubicGeometry
