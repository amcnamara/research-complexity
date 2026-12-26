import Std

/- Pointwise logic for normalization. Ordered corrections are summarized by
   a pair of branches still inside the original masked interval. -/
namespace CellNormalize

variable {I J : Type}

def covers (f : Prop) (p : I → Prop) (q : J → Prop) :=
  (f → ∃ i, p i) ∧ (¬f → ∃ j, ¬q j)

def fullGrid (f : Prop) (p : I → Prop) (q : J → Prop) (t : I → J → Prop) :=
  covers f p q ∧ ∀ i j, p i → ¬q j → (t i j ↔ ¬f)

def clip (l u x : Prop) := l ∨ (u ∧ x)

/-- Apply common lower and upper masks to every row and column.
    The condition on surviving cells is discharged by global corrections. -/
theorem common [Nonempty I] [Nonempty J] {f l u : Prop} (p : I → Prop) (q : J → Prop) (t : I → J → Prop)
    (lower : l → f) (upper : f → u)
    (inside : ¬l → u → fullGrid f p q t) :
    fullGrid f (fun i => clip l u (p i)) (fun j => clip l u (q j)) t := by
  classical
  by_cases hl : l
  · obtain ⟨i⟩ := (inferInstance : Nonempty I)
    exact ⟨⟨fun _ => ⟨i,.inl hl⟩,fun no => False.elim (no (lower hl))⟩,
      fun _ _ _ h => False.elim (h (.inl hl))⟩
  by_cases hu : u
  · simpa [clip,hl,hu] using inside hl hu
  obtain ⟨j⟩ := (inferInstance : Nonempty J)
  have none (x : Prop) : ¬clip l u x := fun h => h.elim hl (fun a => hu a.1)
  exact ⟨⟨fun yes => False.elim (hu (upper yes)),fun _ => ⟨j,none _⟩⟩,
    fun _ _ h => False.elim (none _ h)⟩

/-- The matrix has a full winning row on ones and full losing column
    on zeros. A disagreement of its bounding branches can occur only
    where the matrix entry equals f. -/
theorem matrix (f : Prop) (h l u t : I → J → Prop)
    (won : f → ∃ i, ∀ j, h i j)
    (lost : ¬f → ∃ j, ∀ i, ¬h i j)
    (lo : ∀ i j, l i j → h i j) (hi : ∀ i j, h i j → u i j)
    (live : ∀ i j, ¬l i j → u i j → (h i j ↔ f))
    (switch : ∀ i j, h i j ↔ l i j ∨ (u i j ∧ ¬t i j)) :
    fullGrid f (fun i => ∀ j, u i j) (fun j => ∃ i, l i j) t := by
  refine ⟨⟨?_,?_⟩,?_⟩
  · intro yes
    obtain ⟨i,all⟩ := won yes
    exact ⟨i,fun j => hi i j (all j)⟩
  · intro no
    obtain ⟨j,all⟩ := lost no
    exact ⟨j,by rintro ⟨i,a⟩; exact all i (lo i j a)⟩
  intro i j pass fail
  have nl : ¬l i j := fun a => fail ⟨i,a⟩
  have e := live i j nl (pass j)
  constructor
  · intro high yes
    exact ((switch i j).mp (e.mpr yes)).elim nl (fun a => a.2 high)
  intro no
  exact Classical.byContradiction fun low =>
    no (e.mp ((switch i j).mpr (.inr ⟨pass j,low⟩)))

theorem masked [Nonempty I] [Nonempty J] {a b f : Prop} (p : I → Prop) (q : J → Prop)
    (l u t : I → J → Prop)
    (lo : a → f) (hi : f → b) (coverage : ¬a → b → covers f p q)
    (floorBound : ∀ i j, clip a b (q j) → l i j)
    (ceiling : ∀ i j, u i j → clip a b (q j ∨ p i))
    (master : ∀ i j, clip a b (q j ∨ (p i ∧ f)) ↔ l i j ∨ (u i j ∧ ¬t i j))
    (ordered : ∀ i j, l i j → u i j) :
    fullGrid f (fun i => ∀ j, u i j) (fun j => ∃ i, l i j) t := by
  apply matrix f (fun i j => clip a b (q j ∨ (p i ∧ f))) l u t _ _ _ _ _ master
  · intro yes
    by_cases ha : a
    · obtain ⟨i⟩ := (inferInstance : Nonempty I)
      exact ⟨i,fun _ => .inl ha⟩
    obtain ⟨i,hit⟩ := (coverage ha (hi yes)).1 yes
    exact ⟨i,fun _ => .inr ⟨hi yes,.inr ⟨hit,yes⟩⟩⟩
  · intro no
    have ha : ¬a := fun h => no (lo h)
    by_cases hb : b
    · obtain ⟨j,miss⟩ := (coverage ha hb).2 no
      exact ⟨j,fun _ h => h.elim ha (fun r => r.2.elim miss (fun v => no v.2))⟩
    obtain ⟨j⟩ := (inferInstance : Nonempty J)
    exact ⟨j,fun _ h => h.elim ha (fun r => hb r.1)⟩
  · exact fun i j h => (master i j).mpr (.inl h)
  · exact fun i j h => ((master i j).mp h).elim (ordered i j) And.left
  intro i j low high
  have ha : ¬a := fun y => low (floorBound i j (.inl y))
  obtain ⟨hb,other⟩ := (ceiling i j high).resolve_left ha
  have nq : ¬q j := fun hit => low (floorBound i j (.inr ⟨hb,hit⟩))
  have hp := other.resolve_left nq
  simp [clip,ha,hb,nq,hp]

/-- The direct affine implementation of a normalized cell agrees with
    its increasing description at every input. -/
theorem signal {f : Prop} {p : I → Prop} {q : J → Prop} {t : I → J → Prop}
    (grid : fullGrid f p q t) (i : I) (j : J) :
    (q j ∨ (p i ∧ ¬t i j)) ↔ q j ∨ (p i ∧ f) := by
  by_cases h : q j
  · simp [h]
  by_cases a : p i
  · simp [grid.2 i j a h]
  simp [a]

#print axioms common
#print axioms matrix
#print axioms masked
#print axioms signal
end CellNormalize
