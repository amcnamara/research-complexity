import Std

namespace TwoCopies

/- Three independently requested equality checks on one detached component. -/
def f (b2 : Bool) (x : Fin 8) : Fin 8 :=
  if x = 0 then 1 else if x = 4 then 3 else if x = 2 ∧ b2 then 4 else 0

def g (b4 b3 : Bool) (x : Fin 8) : Fin 8 :=
  if x = 4 ∧ b4 then 2 else if x = 3 ∧ !b3 then 4 else 0

def sink {X : Type} (F G : X → X) (x : X) :=
  F (G x) = x ∧ G (F x) ≠ x

set_option maxRecDepth 8192 in
theorem source (b4 b2 b3 : Bool) (x : Fin 8) :
    g b4 b3 0 = 0 ∧ f b2 0 ≠ 0 ∧ g b4 b3 (f b2 0) = 0 ∧
    ((x.val ≥ 4 ∧ sink (f b2) (g b4 b3) x) ↔
      x = 4 ∧ b4 = true ∧ b2 = true ∧ b3 = true) := by
  unfold sink
  revert b4 b2 b3 x
  decide

/- The two names may coincide. No locality assumption on the way the
   printing chooses the names is needed for this part. -/
structure Row (I : Type) where
  a : I
  b : I
  gate : Bool → Bool → Bool

abbrev Block (I : Type) := I → Row I
abbrev Vertex (I : Type) := I → Bool

variable {I : Type}

def move (s : Block I) (u : Vertex I) : Vertex I :=
  fun j => (s j).gate (u (s j).a) (u (s j).b)

def view (r : Row I) (u : Vertex I) :=
  (u r.a, u r.b, r.gate)

def witness (s p : Block I) (u v : Vertex I) (j : I) :=
  move s u = v ∧ move p v = u ∧ move p (move s v) j ≠ v j

theorem exact (s p : Block I) (v : Vertex I) :
    sink (move s) (move p) v ↔ ∃ u j, witness s p u v j := by
  constructor
  · rintro ⟨back, fail⟩
    have ex : ∃ j, move p (move s v) j ≠ v j := by
      apply Classical.byContradiction
      intro h
      apply fail
      funext j
      exact Classical.byContradiction fun hj => h ⟨j, hj⟩
    obtain ⟨j, hj⟩ := ex
    exact ⟨move p v, j, back, rfl, hj⟩
  · rintro ⟨u, j, H, G, bad⟩
    refine ⟨G.symm ▸ H, ?_⟩
    exact fun h => bad (congrFun h j)

theorem same_move {s t : Block I} {u : Vertex I}
    (h : ∀ i, view (s i) u = view (t i) u) : move s u = move t u := by
  funext i
  let read : Bool × Bool × (Bool → Bool → Bool) → Bool :=
    fun z => z.2.2 z.1 z.2.1
  exact congrArg read (h i)

theorem preserved {s p s' p' : Block I} {u v : Vertex I} {j : I}
    (w : witness s p u v j)
    (hs : ∀ i, view (s' i) u = view (s i) u)
    (hp : ∀ i, view (p' i) v = view (p i) v)
    (hj : p' j = p j)
    (ha : s' (p j).a = s (p j).a)
    (hb : s' (p j).b = s (p j).b) :
    witness s' p' u v j := by
  refine ⟨(same_move hs).trans w.1, (same_move hp).trans w.2.1, ?_⟩
  have h : move p' (move s' v) j = move p (move s v) j := by
    simp only [move, hj, ha, hb]
  exact fun e => w.2.2 (h.symm.trans e)

#print axioms source
#print axioms exact
#print axioms preserved
end TwoCopies
