import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic.Ring

/-! A finite sum over one probe per group remembers the entire tuple
of distinct crossed rows when different groups have cross zeros. -/

open Finset
namespace TranslationPacking
variable {G K R : Type} [Fintype G] [Fintype K] [CommSemiring R]
variable {C : G → Type} (a x : ∀ g, C g → K → R)

def value (g : G) (i : C g) (h : G) (j : C h) : R :=
  ∑ k, a g i k * x h j k

def pair (g : G) (i : C g) (h : G) (j : C h) : R :=
  value a x g i h j * value a x h j g i

def total (s : ∀ g, C g) (k l : K) : R :=
  ∑ g, a g (s g) k * x g (s g) l

/-- Pair the sum with one probe. All other groups disappear. -/
theorem read
    (apart : ∀ g h, g ≠ h → ∀ (i : C g) (j : C h), pair a x g i h j = 0)
    (s : ∀ g, C g) (h : G) (j : C h) :
    (∑ k, ∑ l, total a x s k l * (x h j k * a h j l)) =
      pair a x h (s h) h j := by
  classical
  calc
    _ = ∑ g, pair a x g (s g) h j := by
      unfold total
      simp only [sum_mul]
      conv_lhs =>
        arg 2; ext k
        rw [sum_comm]
      rw [sum_comm]
      refine sum_congr rfl fun g _ => ?_
      unfold pair value
      rw [sum_mul]
      refine sum_congr rfl fun k _ => ?_
      rw [mul_sum]
      exact sum_congr rfl fun l _ => by ring
    _ = _ := sum_eq_single_of_mem h (mem_univ _)
      (fun g _ hg => apart g h hg _ _)

/-- Restrict each group to one representative per distinct row.
The product of the numbers of representatives fits in the ambient square. -/
theorem productBound [Fintype R] {S : G → Type} [∀ g, Fintype (S g)]
    (pick : ∀ g, S g → C g)
    (apart : ∀ g h, g ≠ h → ∀ (i : C g) (j : C h), pair a x g i h j = 0)
    (distinct : ∀ g (i i' : S g), (∀ j : C g, pair a x g (pick g i) g j =
        pair a x g (pick g i') g j) → i = i') :
    (∏ g, Fintype.card (S g)) ≤ Fintype.card R ^ (Fintype.card K ^ 2) := by
  classical
  let reps : (∀ g, S g) → (∀ g, C g) := fun s g => pick g (s g)
  have inj : Function.Injective (fun s => total a x (reps s)) := by
    intro s t hst
    funext g
    apply distinct
    intro j
    change pair a x g (reps s g) g j = pair a x g (reps t g) g j
    rw [← read a x apart (reps s) g j, ← read a x apart (reps t) g j]
    rw [show total a x (reps s) = total a x (reps t) from hst]
  have h := Fintype.card_le_of_injective _ inj
  rw [Fintype.card_fun, Fintype.card_fun, Fintype.card_pi, ← pow_mul] at h
  rw [pow_two]
  exact h

omit [Fintype G] in
/-- Equal full crossed rows permit both off-diagonal entries in one
positive rectangle when the diagonal survives. -/
theorem compatible (g : G) (i j : C g)
    (agree : ∀ t : C g, pair a x g i g t = pair a x g j g t)
    (diag : pair a x g j g j ≠ 0) :
    value a x g i g j ≠ 0 ∧ value a x g j g i ≠ 0 := by
  have ne : pair a x g i g j ≠ 0 := (agree j).trans_ne diag
  unfold pair at ne
  constructor
  · exact fun h => ne (by rw [h, zero_mul])
  · exact fun h => ne (by rw [h, mul_zero])

#print axioms read
#print axioms productBound
#print axioms compatible
end TranslationPacking
