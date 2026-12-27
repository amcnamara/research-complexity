import Std

/- Total raw input semantics for a fixed bipartite graph.
   Words are subsets of the raw coordinates. No counting convention
   or circuit syntax is used in this file. -/
open scoped Classical
namespace ClipEdges

abbrev Word (I : Type) := I → Prop

variable {I A B J : Type}

def blank : Word I := fun _ => False
def join (u v : Word I) : Word I := fun i => u i ∨ v i
def meet (u v : Word I) : Word I := fun i => u i ∧ v i
def increasing (g : Word I → Prop) :=
  ∀ x y, (∀ i, x i → y i) → g x → g y

def hit (g H : Word I → Prop) (x y : Word I) :=
  (g (join x y) ∧ H (join x y)) ∨ g (meet x y)

def ballot (G : A → B → Prop) (g H : Word I → Prop)
    (left : A → Word I) (right : B → Word I) :=
  ∃ a b, G a b ∧ hit g H (left a) (right b)

theorem below {g H : Word I → Prop} (inc : increasing g)
    (x y : Word I) (v : hit g H x y) : g (join x y) := by
  rcases v with h | h
  · exact h.1
  · exact inc _ _ (fun _ hi => Or.inl hi.1) h

-- A mark may be constant or shared. The two support conditions are
-- the only facts needed about the actual endpoint wiring.
theorem placement (G : A → B → Prop) (g H : Word I → Prop)
    (inc : increasing g) (zero : ¬g blank)
    (l : J → A) (r : J → B) (w : J → Word I) (mark : J → Prop)
    (single : ∀ i, mark i → ¬g (w i))
    (compatible : ∀ i j, mark i → mark j → i ≠ j → G (l i) (r j) →
      ¬g (join (w i) (w j)))
    (left : A → Word I) (right : B → Word I)
    (ls : ∀ a, left a = blank ∨ ∃ i, mark i ∧ a = l i ∧ left a = w i)
    (rs : ∀ b, right b = blank ∨ ∃ i, mark i ∧ b = r i ∧ right b = w i) :
    ¬ballot G g H left right := by
  rintro ⟨a, b, e, h⟩
  have pass := below inc _ _ h
  rcases ls a with x | ⟨i, mi, ai, x⟩ <;>
    rcases rs b with y | ⟨j, mj, bj, y⟩ <;> rw [x, y] at pass
  · exact zero (inc _ _ (fun _ u => u.elim id id) pass)
  · exact single j mj (inc _ _ (fun _ u => u.elim False.elim id) pass)
  · exact single i mi (inc _ _ (fun _ u => u.elim id False.elim) pass)
  · by_cases eq : i = j
    · subst j
      exact single i mi (inc _ _ (fun _ u => u.elim id id) pass)
    · rw [ai, bj] at e
      exact compatible i j mi mj eq e pass

noncomputable def put (left : A → Word I) (a : A) (w : Word I) :=
  fun x => if x = a then w else left x

-- Both isolation hypotheses allow unselected edges to an empty vertex.
-- The inserted pair (a,b) need not be one of the designated pairs.
theorem insert (G : A → B → Prop) (g H : Word I → Prop)
    (inc : increasing g) (left : A → Word I) (right : B → Word I)
    (reject : ¬ballot G g H left right)
    (a : A) (b : B) (edge : G a b)
    (row : ∀ y, G a y → right y = blank)
    (col : ∀ x, G x b → left x = blank) (w : Word I) :
    ballot G g H (put left a w) (put right b w) ↔ g w := by
  constructor
  · rintro ⟨x,y,e,h⟩
    by_cases X : x = a
    · subst x
      have pass := below inc _ _ h
      by_cases Y : y = b
      · subst y
        simp only [put, if_true] at pass
        exact inc _ _ (fun _ u => u.elim id id) pass
      · simp only [put, if_true, if_neg Y, row y e] at pass
        exact inc _ _ (fun _ u => u.elim id False.elim) pass
    · by_cases Y : y = b
      · subst y
        have pass := below inc _ _ h
        simp only [put, if_true, if_neg X, col x e] at pass
        exact inc _ _ (fun _ u => u.elim False.elim id) pass
      · simp only [put, if_neg X, if_neg Y] at h
        exact (reject ⟨x,y,e,h⟩).elim
  · intro yes
    refine ⟨a,b,edge,Or.inr ?_⟩
    simp only [put, if_true]
    exact inc _ _ (fun _ h => ⟨h,h⟩) yes

#print axioms below
#print axioms placement
#print axioms insert

end ClipEdges
