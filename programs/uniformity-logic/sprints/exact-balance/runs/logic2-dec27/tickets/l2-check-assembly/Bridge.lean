import Std

/-!
The radius cutoff via distances in the graph with one edge deleted.
No finiteness, width or degree restriction is needed for these lemmas.
-/
namespace BallAssembly

variable {V : Type} {E : V → V → Prop} {a b x y z : V} {r d n : Nat}

inductive Walk (A : V → V → Prop) : V → V → Nat → Prop
  | nil (x) : Walk A x x 0
  | step {x y z n} : A x y → Walk A y z n → Walk A x z (n+1)

def Near (A : V → V → Prop) (d : Nat) (x y : V) : Prop :=
  ∃ n, n ≤ d ∧ Walk A x y n

def extra (A : V → V → Prop) (a b x y : V) : Prop :=
  A x y ∨ (x = a ∧ y = b) ∨ (x = b ∧ y = a)

def Sym (A : V → V → Prop) := ∀ {x y}, A x y → A y x

theorem Walk.append {m : Nat} (p : Walk E x y n) (q : Walk E y z m) :
    Walk E x z (m+n) := by
  induction p with
  | nil => exact q
  | step e _ ih => exact .step e (ih q)

theorem Walk.back (h : Sym E) (p : Walk E x y n) : Walk E y x n := by
  induction p with
  | nil => exact .nil _
  | step e _ ih =>
    rw [Nat.add_comm]
    exact ih.append (.step (h e) (.nil _))

theorem Near.flip (h : Sym E) (p : Near E d x y) : Near E d y x := by
  obtain ⟨_, le, w⟩ := p
  exact ⟨_, le, w.back h⟩

-- Even a walk using the new edge repeatedly admits a shortcut with at most one use.
theorem splitWalk (p : Walk (extra E a b) x y n) :
    Near E n x y ∨ ∃ i j, i+j+1 ≤ n ∧
      ((Walk E x a i ∧ Walk E b y j) ∨ (Walk E x b i ∧ Walk E a y j)) := by
  induction p with
  | nil => exact .inl ⟨0, Nat.le_refl _, .nil _⟩
  | @step x y z n e _ ih =>
    rcases e with e | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
    · rcases ih with ⟨m,le,w⟩ | ⟨i,j,le,⟨u,v⟩ | ⟨u,v⟩⟩
      · exact .inl ⟨m+1, by omega, .step e w⟩
      · exact .inr ⟨i+1,j, by omega, .inl ⟨.step e u,v⟩⟩
      · exact .inr ⟨i+1,j, by omega, .inr ⟨.step e u,v⟩⟩
    · rcases ih with ⟨m,le,w⟩ | ⟨i,j,le,⟨_,v⟩ | ⟨_,v⟩⟩
      · exact .inr ⟨0,m, by omega, .inl ⟨.nil _,w⟩⟩
      · exact .inr ⟨0,j, by omega, .inl ⟨.nil _,v⟩⟩
      · exact .inl ⟨j, by omega,v⟩
    · rcases ih with ⟨m,le,w⟩ | ⟨i,j,le,⟨_,v⟩ | ⟨_,v⟩⟩
      · exact .inr ⟨0,m, by omega, .inr ⟨.nil _,w⟩⟩
      · exact .inl ⟨j, by omega,v⟩
      · exact .inr ⟨0,j, by omega, .inr ⟨.nil _,v⟩⟩

-- The induced ball of the enlarged graph, with the new edge removed.
def cutBall (E : V → V → Prop) (a b : V) (r : Nat) (z u v : V) :=
  E u v ∧ Near (extra E a b) r z u ∧ Near (extra E a b) r z v

-- Within the ball, proximity to the root by an old walk is constant along old edges.
theorem propagate (h : Sym E) (far : ¬Near E (2*r) a b)
    (e : cutBall E a b r z x y) (short : Near E r z x) : Near E r z y := by
  obtain ⟨l,hl,w⟩ := short
  obtain ⟨edge,_,m,hm,p⟩ := e
  rcases splitWalk p with ⟨i,le,u⟩ | ⟨i,j,le,⟨u,v⟩ | ⟨u,v⟩⟩
  · exact ⟨i,by omega,u⟩
  · have q := ((u.back h).append w).append (.step edge (v.back h))
    exact False.elim (far ⟨_,by omega,q⟩)
  · have q := ((u.back h).append w).append (.step edge (v.back h))
    exact False.elim (far ⟨_,by omega,q.back h⟩)

theorem sameSide (h : Sym E) (far : ¬Near E (2*r) a b)
    (p : Walk (cutBall E a b r z) x y n) : Near E r z x ↔ Near E r z y := by
  induction p with
  | nil => rfl
  | step e _ ih =>
    exact Iff.trans ⟨propagate h far e, propagate h far ⟨h e.1,e.2.2,e.2.1⟩⟩ ih

theorem bridge (h : Sym E) (far : ¬Near E (2*r) a b)
    (inside : Near (extra E a b) r z a) : ¬ Walk (cutBall E a b r z) a b n := by
  intro p
  have sides := sameSide h far p
  have left : Near E r z a := by
    obtain ⟨m,hm,q⟩ := inside
    rcases splitWalk q with ⟨i,le,u⟩ | ⟨i,j,le,⟨u,_⟩ | ⟨u,_⟩⟩
    · exact ⟨i,by omega,u⟩
    · exact ⟨i,by omega,u⟩
    · exact sides.mpr ⟨i,by omega,u⟩
  obtain ⟨j,hj,v⟩ := sides.mp left
  obtain ⟨i,hi,u⟩ := left
  exact far ⟨j+i,by omega,(u.back h).append v⟩

theorem Walk.liftEdge (a b : V) (p : Walk E x y n) : Walk (extra E a b) x y n := by
  induction p with
  | nil => exact .nil _
  | step edge _ ih => exact .step (.inl edge) ih

-- l is the distance from the root to the near end before insertion.
-- The visible part attached at the far end has exactly the remaining radius.
theorem partition {l : Nat} (h : Sym E) (far : ¬Near E (2*r) a b)
    (p : Walk E z a l) (minimal : ∀ i, Walk E z a i → l ≤ i) (room : l < r) :
    Near (extra E a b) r z x ↔ Near E r z x ∨ Near E (r-l-1) b x := by
  constructor
  · rintro ⟨m,hm,q⟩
    rcases splitWalk q with ⟨i,le,u⟩ | ⟨i,j,le,⟨u,v⟩ | ⟨u,_⟩⟩
    · exact .inl ⟨i,by omega,u⟩
    · have := minimal i u
      exact .inr ⟨j,by omega,v⟩
    · exact False.elim (far ⟨i+l,by omega,(p.back h).append u⟩)
  · rintro (⟨i,hi,u⟩ | ⟨i,hi,u⟩)
    · exact ⟨i,hi,u.liftEdge a b⟩
    · exact ⟨i+1+l,by omega,(p.liftEdge a b).append
        (.step (.inr (.inl ⟨rfl,rfl⟩)) (u.liftEdge a b))⟩

-- No vertex identification or old cross edge, including at the boundary.
theorem separated {l : Nat} (h : Sym E) (far : ¬Near E (2*r) a b)
    (p : Walk E z a l) (room : l < r)
    (left : Near E r z x) (right : Near E (r-l-1) b y) : x ≠ y ∧ ¬ E x y := by
  obtain ⟨i,hi,u⟩ := left
  obtain ⟨j,hj,v⟩ := right
  have w := (p.back h).append u
  constructor
  · rintro rfl
    exact far ⟨j+(i+l),by omega,w.append (v.back h)⟩
  · intro e
    exact far ⟨j+1+(i+l),by omega,w.append (.step e (v.back h))⟩

-- E is the residual graph after removing a reserve edge a-b.
-- Insert x-b first. Even a route using x-b repeatedly cannot block a-y.
theorem switched (reserve : ¬Near E d a b) (ax : ¬Near E d a x)
    (ay : ¬Near E d a y) (xb : ¬Near E d x b) :
    (¬Near E d x b) ∧ ¬Near (extra E x b) d a y := by
  refine ⟨xb,?_⟩
  rintro ⟨m,hm,p⟩
  rcases splitWalk p with ⟨i,le,u⟩ | ⟨i,j,le,⟨u,_⟩ | ⟨u,_⟩⟩
  · exact ay ⟨i,by omega,u⟩
  · exact ax ⟨i,by omega,u⟩
  · exact reserve ⟨i,by omega,u⟩

#print axioms bridge
#print axioms partition
#print axioms separated
#print axioms switched
end BallAssembly
