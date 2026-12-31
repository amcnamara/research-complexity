import Mathlib.Algebra.Group.Defs
import Mathlib.Data.Set.Basic

/- Before convexification, T i x means that a term has total mixed
   multiplicity i and projects to x. The multiplicity can start above zero.
   The lower bound and exact projected support are propagated together. -/
namespace ApexReview

variable {α : Type*}

structure Layer (T : ℕ → α → Prop) (d : ℕ) (P : Set α) : Prop where
  inhabited : P.Nonempty
  lower : ∀ i x, T i x → d ≤ i
  slice : ∀ x, T d x ↔ x ∈ P

variable {T U : ℕ → α → Prop} {i j : ℕ} {P Q : Set α}

theorem bypass (a : Layer T i P) (b : Layer U j Q) (h : i < j) :
    Layer (fun n x => T n x ∨ U n x) i P where
  inhabited := a.inhabited
  lower n x := Or.rec (a.lower n x) (fun e => h.le.trans (b.lower n x e))
  slice x := by
    have hn : ¬ U i x := fun e => (not_le_of_gt h) (b.lower i x e)
    simp only [hn, or_false, a.slice]

theorem tie (a : Layer T i P) (b : Layer U i Q) :
    Layer (fun n x => T n x ∨ U n x) i (P ∪ Q) where
  inhabited := a.inhabited.mono Set.subset_union_left
  lower n x := Or.rec (a.lower n x) (b.lower n x)
  slice x := or_congr (a.slice x) (b.slice x)

variable [Add α]

def addTerms (T U : ℕ → α → Prop) (d : ℕ) (z : α) : Prop :=
  ∃ n m x y, T n x ∧ U m y ∧ n + m = d ∧ x + y = z

theorem sum (a : Layer T i P) (b : Layer U j Q) :
    Layer (addTerms T U) (i + j) {z | ∃ x ∈ P, ∃ y ∈ Q, x + y = z} where
  inhabited := by
    obtain ⟨x, hx⟩ := a.inhabited
    obtain ⟨y, hy⟩ := b.inhabited
    exact ⟨x + y, x, hx, y, hy, rfl⟩
  lower d z := by
    rintro ⟨n, m, x, y, hx, hy, rfl, rfl⟩
    exact Nat.add_le_add (a.lower n x hx) (b.lower m y hy)
  slice z := by
    constructor
    · rintro ⟨n, m, x, y, hx, hy, e, rfl⟩
      have hi := a.lower n x hx
      have hj := b.lower m y hy
      have en : n = i := by omega
      have em : m = j := by omega
      subst n m
      exact ⟨x, (a.slice x).mp hx, y, (b.slice y).mp hy, rfl⟩
    · rintro ⟨x, hx, y, hy, rfl⟩
      exact ⟨i, j, x, y, (a.slice x).mpr hx, (b.slice y).mpr hy, rfl, rfl⟩

#print axioms bypass
#print axioms tie
#print axioms sum
end ApexReview
