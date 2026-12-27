import Std

namespace Mixed

/-- Inside a parent rectangle, use its own row and column types.
    A binary cover can split by rows or by columns, choosing one child
    for each element of that side without giving either child new cells. -/
theorem partitionStep {α β : Type} (p q : α → β → Prop)
    (cp : ∀ {i j k l}, p i j → p k l → p i l)
    (cq : ∀ {i j k l}, q i j → q k l → q i l)
    (cover : ∀ i j, p i j ∨ q i j) :
    (∀ i, (∀ j, p i j) ∨ (∀ j, q i j)) ∨
    (∀ j, (∀ i, p i j) ∨ (∀ i, q i j)) := by
  classical
  by_cases h : ∀ i, (∀ j, p i j) ∨ (∀ j, q i j)
  · exact Or.inl h
  obtain ⟨i,hi⟩ := Classical.not_forall.mp h
  obtain ⟨j,hj⟩ := Classical.not_forall.mp (fun g => hi (Or.inl g) : ¬∀ j, p i j)
  obtain ⟨k,hk⟩ := Classical.not_forall.mp (fun g => hi (Or.inr g) : ¬∀ k, q i k)
  have qij := (cover i j).resolve_left hj
  have pik := (cover i k).resolve_right hk
  right
  intro l
  rcases cover i l with a | b
  · left
    intro z
    exact cp ((cover z k).resolve_right fun c => hk (cq qij c)) a
  · right
    intro z
    exact cq ((cover z j).resolve_left fun c => hj (cp pik c)) b

/- On d = 11 index the private (a,b,c) words by 110,101,111,010,001.
   Indices 3 and 4 change just a from its value at 0 and 1. -/
abbrev Slot := Fin 5

structure Box where
  mem : Slot → Slot → Prop
  cross : ∀ {i j k l}, mem i j → mem k l → mem i l

def Away (r s : Box) : Prop := ∀ {i j}, r.mem i j → s.mem i j → False
def Diag (t : Box) := t.mem 0 0 ∧ t.mem 1 1
def Clear (s : Box) := ¬s.mem 0 1 ∧ ¬s.mem 1 0

/-- Six of the forced cells already require three disjoint rectangles
    if both off-diagonal entries are excluded. -/
structure Covers (s t : Box) : Prop where
  c00 : s.mem 0 0 ∨ t.mem 0 0
  c11 : s.mem 1 1 ∨ t.mem 1 1
  c02 : s.mem 0 2 ∨ t.mem 0 2
  c12 : s.mem 1 2 ∨ t.mem 1 2
  c20 : s.mem 2 0 ∨ t.mem 2 0
  c21 : s.mem 2 1 ∨ t.mem 2 1

theorem noTwo (s t : Box) (h : Covers s t) (dis : Away s t)
    (sc : Clear s) (tc : Clear t) : False := by
  have center {u v : Box} (c : Clear v) (h11 : v.mem 1 1)
      (h02 : u.mem 0 2 ∨ v.mem 0 2) (h20 : u.mem 2 0 ∨ v.mem 2 0) :
      u.mem 2 2 :=
    u.cross (h20.resolve_right fun x => c.2 (v.cross h11 x))
      (h02.resolve_right fun x => c.1 (v.cross x h11))
  have other {u v : Box} (c : Clear v) (h00 : v.mem 0 0)
      (h12 : u.mem 1 2 ∨ v.mem 1 2) (h21 : u.mem 2 1 ∨ v.mem 2 1) :
      u.mem 2 2 :=
    u.cross (h21.resolve_right fun x => c.1 (v.cross h00 x))
      (h12.resolve_right fun x => c.2 (v.cross x h00))
  rcases h.c00 with a | a <;> rcases h.c11 with b | b
  · exact sc.1 (s.cross a b)
  · exact dis (center tc b h.c02 h.c20) (other sc a h.c12.symm h.c21.symm)
  · exact dis (other tc a h.c12 h.c21) (center sc b h.c02.symm h.c20.symm)
  · exact tc.1 (t.cross a b)

/-- The two T leaves after unfolding are t and u. Use an empty second
    box if T has just one path. The common subtree has root m (empty
    if absent) and its own single T box s (empty if absent).
    Each crossed R leaf is either unique in the full partition, or
    unique in the partition inside m. Take its box in that partition. -/
def Location (r t u m s : Box) :=
  (Away r t ∧ Away r u) ∨ ((∀ i j, r.mem i j → m.mem i j) ∧ Away r s)

theorem oneMerge (t u m s r q : Box) (cover : Covers t u) (apart : Away t u)
    (inside : m.mem 0 0 → Diag s) (outside : ¬m.mem 0 0 → Diag t)
    (rw : r.mem 0 4 ∧ r.mem 3 1) (qw : q.mem 1 3 ∧ q.mem 4 0)
    (lr : Location r t u m s) (lq : Location q t u m s) : False := by
  have r01 := r.cross rw.1 rw.2
  have q10 := q.cross qw.1 qw.2
  by_cases mark : m.mem 0 0
  · obtain ⟨a,b⟩ := inside mark
    have x := lr.resolve_right fun h => h.2 r01 (s.cross a b)
    have y := lq.resolve_right fun h => h.2 q10 (s.cross b a)
    exact noTwo t u cover apart ⟨x.1 r01,y.1 q10⟩ ⟨x.2 r01,y.2 q10⟩
  · obtain ⟨a,b⟩ := outside mark
    have x := lr.resolve_left fun h => h.1 r01 (t.cross a b)
    have y := lq.resolve_left fun h => h.1 q10 (t.cross b a)
    exact mark (m.cross (x.1 0 4 rw.1) (y.1 4 0 qw.2))

/-- Counts on one of d = 11,10,01. A lone X conflicts with either lone
    Y. If both Y counts equal one, noTwo requires at least three X. -/
theorem treeSlice (x y z : Nat) (hx : 1 ≤ x) (hy : 1 ≤ y) (hz : 1 ≤ z)
    (first : y = 1 → 2 ≤ x) (second : z = 1 → 2 ≤ x)
    (both : y = 1 → z = 1 → 3 ≤ x) : 5 ≤ x + y + z := by
  omega

/-- In a binary DAG, at most 42 nodes and at least 21 sinks
    force equality on the sink count and at most one excess edge. -/
theorem budget (i l e : Nat) (count : 21 ≤ l) (small : i + l ≤ 42)
    (incoming : i + l - 1 + e ≤ 2*i) : l = 21 ∧ e ≤ 1 := by
  omega

/-- Optimizing internal nodes alone gives 22 in the mixed case.
    Zero excess indegree means a tree. -/
theorem gateBudget (i l e : Nat) (incoming : i + l - 1 + e ≤ 2*i)
    (tree : e = 0 → 53 ≤ i + l) (total : 43 ≤ i + l) : 22 ≤ i := by
  omega

#print axioms partitionStep
#print axioms noTwo
#print axioms oneMerge
#print axioms treeSlice
#print axioms budget
#print axioms gateBudget

end Mixed
