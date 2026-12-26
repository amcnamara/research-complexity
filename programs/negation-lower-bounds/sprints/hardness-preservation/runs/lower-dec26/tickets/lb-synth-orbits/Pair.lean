import Std

/- P marks the closed neighbourhood. The query is a clique with
index type I. A visible colour with no required edges still needs a
representative. Collisions pass this trial unconditionally. -/
namespace PlantedPair
variable {V A I T : Type}
def simple {X Y : Type} (f : X → Y) : Prop :=
  ∀ x y, f x = f y → x = y

def separated (P : V → Prop) (c : V → A) : Prop :=
  ∀ x y, P x → P y → c x = c y → x = y

def actual (I : Type) (P : V → Prop) (R : V → V → Prop) : Prop :=
  ∃ w : I → V, simple w ∧ (∀ i, P (w i)) ∧
    ∀ i j, i ≠ j → R (w i) (w j)

def query (I : Type) (P : V → Prop) (R : V → V → Prop) (c : V → A) : Prop :=
  (∃ x y, P x ∧ P y ∧ c x = c y ∧ x ≠ y) ∨
    ∃ f : I → A, simple f ∧ (∀ i, ∃ x, P x ∧ c x = f i) ∧
      ∀ i j, i ≠ j → ∃ x y, P x ∧ P y ∧ c x = f i ∧ c y = f j ∧ R x y

theorem exactOn (I : Type) (P : V → Prop) (R : V → V → Prop) (h : T → V → A)
    (sep : ∃ a, separated P (h a)) :
    (∀ a, query I P R (h a)) ↔ actual I P R := by
  constructor
  · obtain ⟨a, good⟩ := sep
    intro all
    rcases all a with ⟨x,y,s,t,e,ne⟩ | ⟨f,inj,reps,pair⟩
    · exact (ne (good x y s t e)).elim
    let w (i : I) := Classical.choose (reps i)
    have spec (i : I) : P (w i) ∧ h a (w i) = f i :=
      Classical.choose_spec (reps i)
    refine ⟨w,?_,fun i => (spec i).1,?_⟩
    · intro i j eq
      apply inj
      rw [← (spec i).2,← (spec j).2,eq]
    · intro i j ne
      obtain ⟨x,y,s,t,fx,fy,edge⟩ := pair i j ne
      have ex := good x (w i) s (spec i).1 (fx.trans (spec i).2.symm)
      have ey := good y (w j) t (spec j).1 (fy.trans (spec j).2.symm)
      rwa [← ex,← ey]
  · rintro ⟨w,inj,alive,edge⟩ a
    classical
    by_cases b : simple (fun i => h a (w i))
    · exact Or.inr ⟨_,b,fun i => ⟨_,alive i,rfl⟩,
        fun i j ne => ⟨_,_,alive i,alive j,rfl,rfl,edge i j ne⟩⟩
    · apply Or.inl
      apply Classical.byContradiction
      intro bad
      apply b
      intro i j eq
      apply inj
      apply Classical.byContradiction
      intro ne
      exact bad ⟨_,_,alive i,alive j,eq,ne⟩

/-- A dual separator receives only a board (all other bits zero).
The two hypotheses about the board express the matching and Hall
certificates as support inclusions. -/
theorem restricted {E : Type} (yes no : (E → Prop) → Prop)
    (G : (E → Prop) → Prop)
    (up : ∀ X Y, (∀ e, X e → Y e) → G X → G Y)
    (plant : ∀ X, yes X → G X) (colour : ∀ X, no X → ¬ G X)
    (B : E → Prop) (m : Prop)
    (present : m → ∃ Z, no Z ∧ ∀ e, ¬ B e → Z e)
    (absent : ¬ m → ∃ Y, yes Y ∧ ∀ e, Y e → ¬ B e) :
    (¬ G (fun e => ¬ B e)) ↔ m := by
  constructor
  · intro h
    apply Classical.byContradiction
    intro fail
    obtain ⟨Y,pos,le⟩ := absent fail
    exact h (up _ _ le (plant Y pos))
  · intro h
    obtain ⟨Z,neg,le⟩ := present h
    exact fun accepted => colour Z neg (up _ _ le accepted)

#print axioms exactOn
#print axioms restricted
end PlantedPair
