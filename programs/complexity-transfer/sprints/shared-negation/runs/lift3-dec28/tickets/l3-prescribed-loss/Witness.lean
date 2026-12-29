import Mathlib.Data.Nat.Basic
import Mathlib.Order.Basic

namespace AllWitnesses
abbrev Word := ℕ → Prop
abbrev Relation := ℕ → ℕ → Prop

/-- Only the no-consecutive-edges implication of matching is needed. -/
structure Ordered (P : Relation) : Prop where
  forward : ∀ i j, P i j → i < j
  separate : ∀ i j k, P i j → P j k → False

def Hit (x y : Word) (i j : ℕ) : Prop :=
  i < j ∧ x j ∧ ¬y j ∧ (∀ p, p < i → (x p ↔ y p)) ∧
  (∀ p, p < j → (¬x p ∧ y p ↔ p = i))

def Low (P : Relation) (x : Word) : Prop :=
  ¬ x 0 ∧ ∀ i j, 0 < i → P i j → x j → x i

def High (P : Relation) (x : Word) : Prop :=
  x 0 ∧ ∀ j, P 0 j → x j

def least (P : Relation) : Word := fun p => p = 0 ∨ P 0 p
def topLow : Word := fun p => 0 < p
def before (P : Relation) (i : ℕ) : Word :=
  fun p => 0 < p ∧ p ≠ i ∧ ¬P i p
def after (i : ℕ) : Word := fun p => 0 < p ∧ p ≤ i

def combined (P : Relation) (S : Word → Prop) (x : Word) : Prop :=
  Low P x ∨ x = least P ∨ S x

theorem highLeast (P : Relation) : High P (least P) :=
  ⟨Or.inl rfl, fun _ edge => Or.inr edge⟩

/-- A list in the high branch can be enlarged without any prohibited hit. -/
theorem avoid {P : Relation} (ord : Ordered P) (S : Word → Prop)
    (high : ∀ x, S x → High P x)
    (safe : ∀ x y i j, S x → S y → 0 < i → P i j → ¬Hit x y i j)
    (x y : Word) (i j : ℕ)
    (sx : combined P S x) (sy : combined P S y) (edge : P i j) :
    ¬Hit x y i j := by
  intro hit
  obtain ⟨nx,gy⟩ := (hit.2.2.2.2 i hit.1).mpr rfl
  have first : 0 < i := by
    by_contra hn
    have zero : i = 0 := by omega
    subst i
    rcases sy with low | rfl | yy
    · exact low.1 gy
    · exact hit.2.2.1 ((highLeast P).2 j edge)
    · exact hit.2.2.1 ((high y yy).2 j edge)
  have realx : S x := by
    rcases sx with low | rfl | xx
    · exact False.elim (nx (low.2 i j first edge hit.2.1))
    · rcases hit.2.1 with e | mark
      · have ij := hit.1
        omega
      · exact False.elim (hit.2.2.1 (by
          rcases sy with low | rfl | yy
          · exact False.elim (low.1 ((hit.2.2.2.1 0 first).mp (Or.inl rfl)))
          · exact Or.inr mark
          · exact (high y yy).2 j mark))
    · exact xx
  rcases sy with low | rfl | yy
  · exact low.1 ((hit.2.2.2.1 0 first).mp (high x realx).1)
  · rcases gy with e | mark
    · omega
    · exact ord.separate 0 i j mark edge
  · exact safe x y i j realx yy first edge hit

theorem beforeLow {P : Relation} (ord : Ordered P) (i : ℕ) : Low P (before P i) := by
  refine ⟨fun h => (Nat.lt_irrefl _) h.1, ?_⟩
  intro u v pos edge one
  refine ⟨pos, ?_, fun e => ord.separate i u v e edge⟩
  rintro rfl
  exact one.2.2 edge

theorem afterLow {P : Relation} (ord : Ordered P) (i : ℕ) : Low P (after i) := by
  refine ⟨fun h => (Nat.lt_irrefl _) h.1, ?_⟩
  intro u v pos edge one
  exact ⟨pos,(ord.forward u v edge).le.trans one.2⟩

/-- One pair of rows for i realizes every allowed later target j. -/
theorem allLater {P : Relation} (ord : Ordered P) (i j : ℕ)
    (pos : 0 < i) (ij : i < j) (ok : ¬P i j) : Hit (before P i) (after i) i j := by
  refine ⟨ij,⟨by omega,by omega,ok⟩,fun h => (not_le_of_gt ij) h.2,?_,?_⟩
  · intro p lt
    exact ⟨fun h => ⟨h.1,lt.le⟩,fun h => ⟨h.1,lt.ne,fun e =>
      (not_lt_of_ge lt.le) (ord.forward i p e)⟩⟩
  · intro p _
    constructor
    · rintro ⟨no,hp,le⟩
      by_cases diff : p = i
      · exact diff
      exact False.elim (no ⟨hp,diff,fun e => (not_lt_of_ge le) (ord.forward i p e)⟩)
    · rintro rfl
      exact ⟨fun h => h.2.1 rfl,pos,le_rfl⟩

theorem firstLater (P : Relation) (j : ℕ) (pos : 0 < j) (ok : ¬P 0 j) :
    Hit topLow (least P) 0 j := by
  refine ⟨pos,pos,?_,fun p lt => by omega,?_⟩
  · rintro (h|h)
    · omega
    · exact ok h
  · intro p _
    exact ⟨fun h => Nat.eq_zero_of_not_pos h.1, by
      rintro rfl
      exact ⟨fun h => (Nat.lt_irrefl _) h, Or.inl rfl⟩⟩

#print axioms avoid
#print axioms beforeLow
#print axioms afterLow
#print axioms allLater
#print axioms firstLater
end AllWitnesses
