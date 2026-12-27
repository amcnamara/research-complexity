import Std

namespace Triple

variable {V : Type} (D T : V → V → Prop)

/- These are the three vertices of the canonical expansion at each source
   point. The quantified variables of the interpreted formula range over
   the entire expansion. -/
inductive Point (V : Type) where
  | zero (x : V)
  | one (x : V)
  | two (x : V)

open Point

theorem exists_point {P : Point V → Prop} :
    (∃ p, P p) ↔ (∃ x, P (zero x)) ∨ (∃ x, P (one x)) ∨ (∃ x, P (two x)) := by
  constructor
  · rintro ⟨(_|_|_), h⟩
    · exact .inl ⟨_, h⟩
    · exact .inr (.inl ⟨_, h⟩)
    · exact .inr (.inr ⟨_, h⟩)
  · rintro (⟨x,h⟩|⟨x,h⟩|⟨x,h⟩) <;> exact ⟨_,h⟩

def graph : Point V → Point V → Prop
  | zero x, one y | one x, zero y | one x, two y | two x, one y => x = y
  | two x, zero y => D x y
  | zero x, two y => D y x
  | _, _ => False

def aux : Point V → Point V → Prop
  | zero x, two y | two x, zero y | one x, two y | two x, one y => x = y
  | one x, zero y => T x y
  | zero x, one y => T y x
  | _, _ => False

def common (p q : Point V) := graph D p q ∧ aux T p q

def pair : Point V → Point V → Prop
  | one x, two y | two x, one y => x = y
  | _, _ => False

def root (p : Point V) := ¬ ∃ q, common D T p q
def cand (p q : Point V) := root D T p ∧ graph D p q ∧
  ∃ r, aux T p r ∧ common D T r q
def fork (p : Point V) := ∃ q, cand D T p q ∧ ∃ r, cand D T p r ∧ r ≠ q
def hit (q : Point V) := ∃ r, common D T q r ∧ ∃ p, cand D T p r
def pick (p q : Point V) := cand D T p q ∧ ¬ (fork D T p ∧ hit D T q)

variable (hd : ∀ x, ¬ D x x) (ht : ∀ x, ¬ T x x)
include hd ht

theorem common_edge (p q : Point V) : common D T p q ↔ pair p q := by
  cases p <;> cases q <;> simp [common, graph, aux, pair] <;>
    intro h g <;> subst_vars <;> first | exact hd _ h | exact ht _ g

theorem roots (p : Point V) : root D T p ↔ ∃ x, p = zero x := by
  cases p <;> simp [root, common_edge D T hd ht, exists_point, pair]

theorem choices (p q : Point V) :
    cand D T p q ↔ ∃ x, p = zero x ∧
      (q = one x ∨ ∃ y, q = two y ∧ D y x ∧ T y x) := by
  cases p <;> cases q <;>
    simp [cand, roots D T hd ht, exists_point, common_edge D T hd ht, pair, graph, aux,
      eq_comm]

theorem picked (isolated : ∀ y x z, D y x → T y x → D x z → T x z → False)
    (p q : Point V) : pick D T p q ↔ ∃ x, p = zero x ∧ q = one x := by
  have own (x : V) : cand D T (zero x) (one x) :=
    (choices D T hd ht _ _).mpr ⟨x, rfl, .inl rfl⟩
  constructor
  · rintro ⟨h, clean⟩
    obtain ⟨x, rfl, e|⟨y,rfl,_,_⟩⟩ := (choices D T hd ht _ _).mp h
    · exact ⟨x,rfl,e⟩
    · exact False.elim (clean ⟨⟨_,h,_,own x,by simp⟩,
        _, (common_edge D T hd ht _ _).mpr (show pair (two y) (one y) from rfl),
        _,own y⟩)
  · rintro ⟨x, rfl, rfl⟩
    refine ⟨own x, ?_⟩
    rintro ⟨⟨a,ha,b,hb,ne⟩,r,hr,p,hp⟩
    have : r = two x := by
      replace hr := (common_edge D T hd ht _ _).mp hr
      cases r <;> simp [pair] at * <;> exact hr.symm
    subst r
    obtain ⟨z,hz,dz,tz⟩ : ∃ z, p = zero z ∧ D x z ∧ T x z := by
      simpa [choices D T hd ht] using hp
    have only (w : Point V) (hw : cand D T (zero x) w) : w = one x := by
      obtain ⟨_,e,h|⟨y,_,d,t⟩⟩ := (choices D T hd ht _ _).mp hw
      · exact h.trans (congrArg one (Point.zero.inj e).symm)
      · cases e
        exact (isolated y x z d t dz tz).elim
    exact ne ((only b hb).trans (only a ha).symm)

omit hd ht in
theorem from_starts (disjoint : ∀ x y,
    (∃ u, D x u ∧ T x u) → T x y → (∃ v, D y v ∧ T y v) → False) :
    ∀ y x z, D y x → T y x → D x z → T x z → False :=
  fun y x z d t d' t' => disjoint y x ⟨x,d,t⟩ t ⟨z,d',t'⟩

#print axioms picked
#print axioms from_starts
end Triple
