import Std

/- A monotone pair of answers on t³ bits has a projection of t bits that
   keeps the empty input empty and is constant on nonempty inputs.
   Coordinates outside the chosen subtree are set to zero. -/
namespace SignedCheck

abbrev Word (I : Type) := I → Bool
abbrev Label := Bool × Bool
def Below {I} (x y : Word I) := ∀ i, x i ≤ y i
def Up {I} (h : Word I → Label) :=
  ∀ x y, Below x y → (h x).1 ≤ (h y).1 ∧ (h x).2 ≤ (h y).2
def weight (a : Label) := a.1.toNat + a.2.toNat
def NonemptyWord {I} (x : Word I) := ∃ i, x i = true

def Projection {I J} (g : Word I → Word J) :=
  (∀ j, (∀ x, g x j = false) ∨ ∃ i, ∀ x, g x j = x i) ∧
  ∀ i, ∃ j, ∀ x, g x j = x i

theorem preserves {I J} {g : Word I → Word J} (hg : Projection g) (x : Word I) :
    NonemptyWord (g x) ↔ NonemptyWord x := by
  constructor
  · rintro ⟨j,h⟩
    rcases hg.1 j with hz | ⟨i,hi⟩
    · simp [hz] at h
    · exact ⟨i, (hi x).symm.trans h⟩
  · rintro ⟨i,h⟩
    obtain ⟨j,hj⟩ := hg.2 i
    exact ⟨j, (hj x).trans h⟩

variable {I J : Type} [DecidableEq I]

def full (I : Type) : Word I := fun _ => true
def one (i : I) : Word I := fun j => decide (j = i)

private theorem rise : ∀ a b : Label, a.1 ≤ b.1 → a.2 ≤ b.2 → a ≠ b →
    weight a < weight b := by
  rintro ⟨a,b⟩ ⟨c,d⟩
  cases a <;> cases b <;> cases c <;> cases d <;> decide

-- If a proposed projection fails, some whole child has strictly lower weight.
private theorem drop {g : Word I → Word J} {h : Word J → Label}
    (hg : Projection g) (hh : Up h)
    (bad : ¬ ∀ x, NonemptyWord x → h (g x) = h (g (full I))) :
    ∃ i : I, weight (h (g (one i))) < weight (h (g (full I))) := by
  have mono (x y : Word I) (xy : Below x y) : Below (g x) (g y) := by
    intro j
    rcases hg.1 j with hz | ⟨i,hi⟩
    · simp [hz]
    · rw [hi, hi]
      exact xy i
  obtain ⟨x,hx⟩ := Classical.not_forall.mp bad
  have ne : NonemptyWord x := Classical.byContradiction fun p =>
    hx (fun n => False.elim (p n))
  have wrong : h (g x) ≠ h (g (full I)) := fun e => hx (fun _ => e)
  obtain ⟨i,hi⟩ := ne
  have a := hh _ _ (mono (one i) x (by
    intro j
    by_cases e : j = i
    · simp [one, e, hi]
    · simp [one, e]))
  have b := hh _ _ (mono x (full I) (fun _ => Bool.le_true _))
  refine ⟨i, rise _ _ (Bool.le_trans a.1 b.1) (Bool.le_trans a.2 b.2) ?_⟩
  intro eq
  rw [eq] at a
  exact wrong (Prod.ext (Bool.le_antisymm b.1 a.1) (Bool.le_antisymm b.2 a.2))

abbrev Leaf (I : Type) := I × I × I

def root (x : Word I) (w : Leaf I) := x w.1
def child (i : I) (x : Word I) (w : Leaf I) :=
  if w.1 = i then x w.2.1 else false
def grand (i j : I) (x : Word I) (w : Leaf I) :=
  if w.1 = i ∧ w.2.1 = j then x w.2.2 else false

theorem constantLabel (h : Word (Leaf I) → Label) (hh : Up h) :
    ∃ (g : Word I → Word (Leaf I)) (y : Label), Projection g ∧
      ∀ x, NonemptyWord x → h (g x) = y := by
  have r : Projection (root (I := I)) :=
    ⟨fun w => .inr ⟨w.1,fun _ => rfl⟩,fun i => ⟨(i,i,i),fun _ => rfl⟩⟩
  have c (i : I) : Projection (child i) := by
    constructor
    · intro w
      by_cases e : w.1 = i
      · exact .inr ⟨w.2.1,by simp [child,e]⟩
      · exact .inl (by simp [child,e])
    · exact fun j => ⟨(i,j,j),by simp [child]⟩
  have l (i j : I) : Projection (grand i j) := by
    constructor
    · intro w
      by_cases e : w.1 = i ∧ w.2.1 = j
      · exact .inr ⟨w.2.2,by simp [grand,e]⟩
      · exact .inl (by simp [grand,e])
    · exact fun k => ⟨(i,j,k),by simp [grand]⟩
  apply Classical.byContradiction
  intro fail
  have step (g : Word I → Word (Leaf I)) (ok : Projection g) :=
    drop ok hh (fun agree => fail ⟨g,_,ok,agree⟩)
  obtain ⟨i,a⟩ := step root r
  obtain ⟨j,b⟩ := step (child i) (c i)
  obtain ⟨_,d⟩ := step (grand i j) (l i j)
  have e₁ : root (one i) = child i (full I) := by
    funext w
    by_cases e : w.1 = i <;> simp [root, one, child, full, e]
  have e₂ : child i (one j) = grand i j (full I) := by
    funext w
    by_cases e : w.1 = i <;> by_cases f : w.2.1 = j <;> simp [child, one, grand, full, e, f]
  rw [e₁] at a
  rw [e₂] at b
  have cap : ∀ y : Label, weight y ≤ 2 := by
    rintro ⟨p,q⟩
    cases p <;> cases q <;> decide
  have := cap (h (root (full I)))
  omega

#print axioms preserves
#print axioms constantLabel

end SignedCheck
