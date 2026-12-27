import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.Prod
import Mathlib.Tactic.Choose

/-! The excluded-position task. U indexes rows, I indexes positions,
V indexes tables and M is the entry alphabet. C and H are the two
message alphabets. The reader observes only H, the requested row, the
excluded set and the comparison table. -/

namespace ExcludedPositions

variable {U I V M C H : Type*}

/-- A legal observer input has the specified row and either matches the
comparison table or differs from it everywhere outside the excluded set. -/
def legal (entry : V → I → M) (u : U) (v : V) (r : U) (S : Finset I) (g : V) : Prop :=
  u = r ∧ (v = g ∨ ∀ i ∉ S, entry v i ≠ entry g i)

/-- The separate code consists of the selected position and one entry. -/
theorem separate (entry : V → I → M) (x : U → I) (u : U) (v : V)
    (r : U) (S : Finset I) (g : V)
    (hp : x r ∉ S) (hq : legal entry u v r S g) :
    entry v (x u) = entry g (x u) ↔ v = g := by
  obtain ⟨rfl, h⟩ := hq
  exact ⟨fun e => h.resolve_right (fun miss => miss _ hp e), by rintro rfl; rfl⟩

def correct (d : ℕ) (entry : V → I → M) (A : (U → I) → C)
    (B : C → U → V → H) (readBit : H → U → Finset I → V → Prop) : Prop :=
  ∀ (x : U → I) u v r S g, S.card ≤ d → x r ∉ S → legal entry u v r S g →
    (readBit (B (A x) u v) r S g ↔ v = g)

/-- If two tables collide, their agreement positions must contain every
possible supplier choice at this first message and row. -/
theorem collision {d : ℕ} {entry : V → I → M} {A : (U → I) → C}
    {B : C → U → V → H} {readBit : H → U → Finset I → V → Prop}
    (ok : correct d entry A B readBit)
    {c : C} {u : U} {v w : V} (diff : v ≠ w) (same : B c u v = B c u w)
    (S : Finset I) (small : S.card ≤ d) (away : ∀ i ∉ S, entry v i ≠ entry w i) :
    ∀ x : U → I, A x = c → x u ∈ S := by
  intro x hx
  subst c
  by_contra outside
  have accept := (ok x u w u S w small outside ⟨rfl, Or.inl rfl⟩).mpr rfl
  rw [← same] at accept
  exact diff ((ok x u v u S w small outside ⟨rfl, Or.inr away⟩).mp accept)

variable [Fintype U] [Fintype I] [Fintype C]

/-- Count arbitrary cells by injecting each word into its message and a
tuple of ranks within the allowed sets for that message. -/
theorem count_cells {d : ℕ} (hd : 0 < d) (A : (U → I) → C)
    (small : ∀ c u, ∃ S : Finset I, S.card ≤ d ∧ ∀ x, A x = c → x u ∈ S) :
    Fintype.card I ^ Fintype.card U ≤ Fintype.card C * d ^ Fintype.card U := by
  classical
  choose S size contain using small
  have emb : ∀ c u, Nonempty (↥(S c u) ↪ Fin d) := by
    intro c u
    apply Function.Embedding.nonempty_of_card_le
    simpa using size c u
  let rank (c : C) (u : U) (i : I) : Fin d :=
    if hi : i ∈ S c u then (emb c u).some ⟨i, hi⟩ else ⟨0, hd⟩
  let pack (x : U → I) : C × (U → Fin d) := (A x, fun u => rank (A x) u (x u))
  have inj : Function.Injective pack := by
    intro x y h
    have hA : A x = A y := congrArg Prod.fst h
    funext u
    have e : rank (A x) u (x u) = rank (A y) u (y u) :=
      congrFun (congrArg Prod.snd h) u
    rw [← hA] at e
    have hx := contain (A x) u x rfl
    have hy := contain (A x) u y hA.symm
    simp only [rank, dif_pos hx, dif_pos hy] at e
    exact congrArg Subtype.val ((emb (A x) u).some.injective e)
  simpa only [Fintype.card_fun, Fintype.card_prod, Fintype.card_fin] using
    Fintype.card_le_of_injective pack inj

/-- The table family is a premise. The message lengths enter only through
the cardinalities of their alphabets. All partitions and decoders are allowed. -/
theorem dichotomy [Fintype V] [Fintype H] {d : ℕ} (hd : 0 < d)
    (entry : V → I → M)
    (agreement : ∀ v w, v ≠ w → ∃ S : Finset I, S.card ≤ d ∧
      ∀ i ∉ S, entry v i ≠ entry w i)
    (A : (U → I) → C) (B : C → U → V → H)
    (readBit : H → U → Finset I → V → Prop) (ok : correct d entry A B readBit) :
    Fintype.card I ^ Fintype.card U ≤ Fintype.card C * d ^ Fintype.card U ∨
    Fintype.card V ≤ Fintype.card H := by
  classical
  by_cases h : Fintype.card V ≤ Fintype.card H
  · exact Or.inr h
  left
  apply count_cells hd A
  intro c u
  have noninj : ¬ Function.Injective (B c u) :=
    fun inj => h (Fintype.card_le_of_injective _ inj)
  unfold Function.Injective at noninj
  push_neg at noninj
  obtain ⟨v, w, same, diff⟩ := noninj
  obtain ⟨S, size, away⟩ := agreement v w diff
  exact ⟨S, size, collision ok diff same S size away⟩

#print axioms separate
#print axioms collision
#print axioms count_cells
#print axioms dichotomy

end ExcludedPositions
