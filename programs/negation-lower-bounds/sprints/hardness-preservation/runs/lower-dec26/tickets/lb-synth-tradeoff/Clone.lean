import Std

/-!
Replicate a graph with one mandatory vertex. All other vertices form a
fixed graph admitting no clique of the full size. Neighborhoods of the
mandatory vertex may depend on the input to that copy alone.
-/
namespace Clone

variable {A G J I : Type} {h : Nat}

def full (e : A → A → Prop) (f : I → A) :=
  ∀ i j, i ≠ j → e (f i) (f j)

def edges (e : A → A → Prop) (on : G → J → A → Prop) :
    (G × A ⊕ J) → (G × A ⊕ J) → Prop
  | .inl (g,x), .inl (g',y) => g = g' ∧ e x y
  | .inl (g,x), .inr j | .inr j, .inl (g,x) => on g j x
  | .inr _, .inr _ => False

private def turn (t i : Option (Fin h)) :=
  if i = none then t else if i = t then none else i

private theorem undo (t i : Option (Fin h)) : turn t (turn t i) = i := by
  unfold turn
  split <;> split <;> simp_all

/-- Any indexing of a full clique can be reindexed at its unique center. -/
theorem amplify (pos : 0 < h) (e : A → A → Prop) (on : G → J → A → Prop)
    (cap : ∀ f : Option (Fin h) → A, ¬full e f) :
    (∃ f : Option (Fin h) → (G × A ⊕ J), full (edges e on) f) ↔
    ∃ g j, ∃ p : Fin h → A, full e p ∧ ∀ i, on g j (p i) := by
  constructor
  · rintro ⟨f, adj⟩
    have center : ∃ t j, f t = .inr j := by
      refine Classical.byContradiction fun bad => ?_
      have left (i) : ∃ p, f i = .inl p := by
        cases he : f i with
        | inl x => exact ⟨x, rfl⟩
        | inr j => exact False.elim (bad ⟨i,j,he⟩)
      obtain ⟨p,hp⟩ := Classical.skolem.mp left
      apply cap (fun i => (p i).2)
      intro i l ne
      have a := adj i l ne
      rw [hp, hp] at a
      exact a.2
    obtain ⟨t,j,hj⟩ := center
    let z := fun i => f (turn t i)
    have head : z none = .inr j := by simp [z, turn, hj]
    have ok : full (edges e on) z := by
      intro i l ne
      apply adj
      intro he
      exact ne ((undo t i).symm.trans ((congrArg (turn t) he).trans (undo t l)))
    have leaf (i : Fin h) : ∃ p, z (some i) = .inl p := by
      have a := ok (some i) none (by simp)
      rw [head] at a
      cases he : z (some i) with
      | inl x => exact ⟨x,rfl⟩
      | inr b =>
        rw [he] at a
        exact False.elim a
    obtain ⟨p,hp⟩ := Classical.skolem.mp leaf
    have pair (i l : Fin h) (ne : i ≠ l) :
        (p i).1 = (p l).1 ∧ e (p i).2 (p l).2 := by
      have a := ok (some i) (some l) (fun he => ne (Option.some.inj he))
      rw [hp,hp] at a
      exact a
    let base : Fin h := ⟨0,pos⟩
    refine ⟨(p base).1,j,fun i => (p i).2,fun i l ne => (pair i l ne).2,?_⟩
    intro i
    have a := ok (some i) none (by simp)
    rw [head,hp] at a
    have same : (p base).1 = (p i).1 := by
      by_cases he : base = i
      · rw [he]
      · exact (pair base i he).1
    rw [same]
    exact a
  · rintro ⟨g,j,p,adj,test⟩
    let f : Option (Fin h) → (G × A ⊕ J)
      | none => .inr j
      | some i => .inl (g,p i)
    refine ⟨f, ?_⟩
    intro i l ne
    cases i <;> cases l <;> simp [f,edges] at ne ⊢
    · exact test _
    · exact test _
    · exact adj _ _ ne

/-- With separate panels costing at least m vertices each and two shores
of a groups of D positions, constant packing density forces D^2 = O(v). -/
theorem panels {a D v m J C : Nat} (pos : 0 < v) (data : a*D ≤ v)
    (separate : m*J ≤ v) (density : v*v ≤ C*m*(a*a*J)) :
    D*D ≤ C*v := by
  apply Nat.le_of_mul_le_mul_left _ (Nat.mul_pos pos pos)
  calc
    v*v*(D*D) ≤ C*m*(a*a*J)*(D*D) := Nat.mul_le_mul_right _ density
    _ = C*((a*D)*(a*D)*(m*J)) := by ac_rfl
    _ ≤ C*(v*v*v) := Nat.mul_le_mul_left _ (Nat.mul_le_mul (Nat.mul_le_mul data data) separate)
    _ = v*v*(C*v) := by ac_rfl

#print axioms amplify
#print axioms panels
end Clone
