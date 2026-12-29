import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Ring

/-! Normalize above each retained word. No correction term can have
a different projected word or bit. The index sets are independent. -/
namespace FreePolicy

variable {A B C : Type}

def addOne (s : ℤ) (f : A → ℤ) : Option A → ℤ
  | none => s
  | some x => f x

def complementList (f : A → ℤ) := addOne 1 (fun x => -f x)
def tensor (f : A → ℤ) (g : B → ℤ) (z : A × B) := f z.1 * g z.2

abbrev Tag (A B C : Type) := Option (A × Option B × Option (Option C))

-- p and q count presence of one's own and the other bit. e counts
-- existence of an earlier word. Each list is signed, even off promise.
def tagged (s : ℤ) (p : A → ℤ) (q : B → ℤ) (e : C → ℤ) : Tag A B C → ℤ :=
  addOne s (tensor p (tensor (complementList q) (complementList (addOne s e))))

theorem retain (s : ℤ) (p : A → ℤ) (q : B → ℤ) (e : C → ℤ) :
    tagged s p q e none = s := rfl

def UnitScore (f : A → ℤ) := ∀ x, (f x).natAbs ≤ 1

theorem add_safe {s : ℤ} {f : A → ℤ} (h : s.natAbs ≤ 1) (hf : UnitScore f) :
    UnitScore (addOne s f) := by
  rintro (_ | x)
  · exact h
  · exact hf x

theorem complement_safe {f : A → ℤ} (hf : UnitScore f) : UnitScore (complementList f) :=
  add_safe (by decide) (fun x => by simpa using hf x)

theorem tensor_safe {f : A → ℤ} {g : B → ℤ} (hf : UnitScore f) (hg : UnitScore g) :
    UnitScore (tensor f g) := by
  intro x
  rw [tensor, Int.natAbs_mul]
  exact (Nat.mul_le_mul (hf _) (hg _)).trans (by decide)

theorem tag_safe {s : ℤ} {p : A → ℤ} {q : B → ℤ} {e : C → ℤ}
    (hs : s.natAbs ≤ 1) (hp : UnitScore p) (hq : UnitScore q) (he : UnitScore e) :
    UnitScore (tagged s p q e) :=
  add_safe hs (tensor_safe hp (tensor_safe (complement_safe hq)
    (complement_safe (add_safe hs he))))

variable [Fintype A] [Fintype B] [Fintype C]

theorem add_sum (s : ℤ) (f : A → ℤ) :
    (∑ t, addOne s f t) = s + ∑ x, f x := Fintype.sum_option _

theorem comp_sum (f : A → ℤ) :
    (∑ t, complementList f t) = 1 - ∑ x, f x := by
  rw [complementList, add_sum, Finset.sum_neg_distrib, sub_eq_add_neg]

theorem tensor_sum (f : A → ℤ) (g : B → ℤ) :
    (∑ t, tensor f g t) = (∑ x, f x) * ∑ y, g y := by
  rw [Fintype.sum_prod_type]
  simp only [tensor, ← Finset.mul_sum, ← Finset.sum_mul]

theorem tag_sum (s : ℤ) (p : A → ℤ) (q : B → ℤ) (e : C → ℤ) :
    (∑ t, tagged s p q e t) =
      s + (∑ x, p x) * (1 - ∑ y, q y) * (1 - (s + ∑ z, e z)) := by
  rw [tagged, add_sum, tensor_sum, tensor_sum, comp_sum, comp_sum, add_sum]
  ring

-- Neither bit present, or both: the old signed contribution survives.
theorem free_sum (s : ℤ) (p : A → ℤ) (q : B → ℤ) (e : C → ℤ)
    (h : (∑ x, p x) = 0 ∨ (∑ y, q y) = 1) :
    (∑ t, tagged s p q e t) = s := by
  rw [tag_sum]
  rcases h with h | h <;> simp [h]

open Classical

-- On the forced bit take the outer sum over the old accepted words.
theorem forced_sum {ι : Type} [LinearOrder ι] (words : Finset ι) (hn : words.Nonempty)
    (s : ι → ℤ) (p : A → ℤ) (q : B → ℤ) (e : ι → C → ℤ)
    (hp : (∑ x, p x) = 1) (hq : (∑ y, q y) = 0)
    (he : ∀ w ∈ words, (∑ z, e w z) = if ∃ u ∈ words, u < w then 1 else 0) :
    (∑ w ∈ words, ∑ t, tagged (s w) p q (e w) t) = 1 := by
  let m := words.min' hn
  have hm : m ∈ words := words.min'_mem hn
  have least : ∀ w ∈ words, m ≤ w := fun w h => words.min'_le w h
  rw [Finset.sum_eq_single_of_mem m hm]
  · have no : ¬ ∃ u ∈ words, u < m := by
      rintro ⟨u, hu, hlt⟩
      exact not_lt_of_ge (least u hu) hlt
    rw [tag_sum, hp, hq, he m hm, if_neg no]
    ring
  · intro w hw ne
    have prior : ∃ u ∈ words, u < w := ⟨m, hm, lt_of_le_of_ne (least w hw) (Ne.symm ne)⟩
    rw [tag_sum, hp, hq, he w hw, if_pos prior]
    ring

#print axioms retain
#print axioms tag_safe
#print axioms tag_sum
#print axioms free_sum
#print axioms forced_sum
end FreePolicy
