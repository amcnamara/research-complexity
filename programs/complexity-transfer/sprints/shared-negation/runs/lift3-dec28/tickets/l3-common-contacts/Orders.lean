import Mathlib.Data.Set.Basic
import Mathlib.Data.Nat.Basic

namespace Orders

abbrev Word := ℕ → Prop
def erased (x : Word) (i : ℕ) : Word := fun t => x t ∧ t ≠ i
def alternative (x : Word) (i : ℕ) (y : Word) : Prop :=
  ¬y i ∧ (∀ t, erased x i t → y t) ∧ (∀ t, t < i → y t → x t)
def safe (S : Set Word) (x : Word) (i : ℕ) : Prop :=
  ∀ y ∈ S, ¬alternative x i y

def contact (a b : Word) (i j : ℕ) : Prop :=
  i < j ∧ ¬a i ∧ b i ∧ a j ∧ ¬b j ∧
    ∀ t, t < j → ¬a t → b t → t = i

/-- Even different extensions after the erased positions suffice. -/
theorem exchange {x a b : Word} {i j : ℕ} (ij : i < j) (xi : x i) (xj : x j)
    (A : alternative x i a) (B : alternative x j b) :
    contact a b i j := by
  refine ⟨ij,A.1,B.2.1 i ⟨xi,by omega⟩,A.2.1 j ⟨xj,by omega⟩,B.1,?_⟩
  intro t tj ht tb
  by_contra ne
  exact ht (A.2.1 t ⟨B.2.2 t tj tb,ne⟩)

theorem dichotomy {S : Set Word} {x : Word} {i j : ℕ}
    (ij : i < j) (xi : x i) (xj : x j)
    (missing : ∀ a ∈ S, ∀ b ∈ S, ¬contact a b i j) :
    safe S x i ∨ safe S x j := by
  by_cases h : ∃ a ∈ S, alternative x i a
  · obtain ⟨a,ha,A⟩ := h
    exact Or.inr fun b hb B => missing a ha b hb (exchange ij xi xj A B)
  · exact Or.inl fun a ha A => h ⟨a,ha,A⟩

theorem outside {S : Set Word} {x : Word} {i : ℕ} (h : safe S x i) :
    erased x i ∉ S := by
  intro he
  exact h _ he ⟨fun p => p.2 rfl, fun _ a => a, fun _ _ a => a.1⟩

theorem different {x y : Word} {i j : ℕ} (lt : i < j)
    (e : erased x i = erased y j) : alternative x i y := by
  refine ⟨?_,?_,?_⟩
  · intro v
    have h : erased y j i := ⟨v,by omega⟩
    rw [← e] at h
    exact h.2 rfl
  · intro t h
    rw [e] at h
    exact h.1
  · intro t h v
    have a : erased y j t := ⟨v,by omega⟩
    rw [← e] at a
    exact a.1

theorem injective {S : Set Word} {x y : Word} {i j : ℕ} (xs : x ∈ S)
    (ys : y ∈ S) (xi : x i) (yj : y j) (a : safe S x i) (b : safe S y j)
    (e : erased x i = erased y j) : i = j ∧ x = y := by
  have ne₁ : ¬ i < j := fun h => a y ys (different h e)
  have ne₂ : ¬ j < i := fun h => b x xs (different h e.symm)
  have eq : i = j := by omega
  subst j
  refine ⟨rfl,?_⟩
  funext t
  apply propext
  by_cases h : t = i
  · subst t
    exact iff_of_true xi yj
  · change (x t ↔ y t)
    exact ⟨fun p => (show erased y i t from e ▸ (show erased x i t from ⟨p,h⟩)).1,
      fun p => (show erased x i t from e.symm ▸ (show erased y i t from ⟨p,h⟩)).1⟩

/-- Outside the common ordered set no gain is possible on the fibre. -/
theorem reorder {I : Type} (R : Set I) (p q : I → ℕ)
    (agree : ∀ a ∈ R, ∀ b ∈ R, p a < p b ↔ q a < q b)
    (f g : I → Prop) (fixed : ∀ a, a ∉ R → (f a ↔ g a))
    (i j : I) (hj : j ∈ R)
    (one : ∀ a ∈ R, p a < p j → ¬f a → g a → a = i) :
    ∀ a, q a < q j → ¬f a → g a → a = i := by
  intro a before no yes
  by_cases h : a ∈ R
  · exact one a h ((agree a h j hj).mpr before) no yes
  · exact False.elim (no ((fixed a h).mpr yes))

#print axioms exchange
#print axioms dichotomy
#print axioms outside
#print axioms different
#print axioms injective
#print axioms reorder
end Orders
