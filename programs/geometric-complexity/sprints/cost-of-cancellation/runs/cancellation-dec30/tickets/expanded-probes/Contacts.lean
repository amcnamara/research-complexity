import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-!
The common positive image and its boundary at one tested price.
There is no assumption that a particular lift of a tied point yields
the desired negative optimizer. The proof replaces its i-th component.
-/
namespace LocalContacts

variable {E I : Type*} [AddCommMonoid E] [Fintype I]
variable (P : Set E) (Q R : I → Set E)

def base : Set E :=
  {z | ∃ (p : E) (q : I → E), p ∈ P ∧ (∀ j, q j ∈ Q j) ∧ z = p + ∑ j, q j}

def joint : Set E :=
  {z | ∃ (x : E) (q : I → E), (∀ j, q j ∈ Q j) ∧
      (∀ j, x + q j ∈ R j) ∧ z = x + ∑ j, q j}

theorem contains (h : ∀ j p q, p ∈ P → q ∈ Q j → p + q ∈ R j) :
    base P Q ⊆ joint Q R := by
  rintro z ⟨p, q, hp, hq, hz⟩
  exact ⟨p, q, hq, fun j => h j p (q j) hp (hq j), hz⟩

variable [DecidableEq I]

theorem split (x : E) (q : I → E) (i : I) :
    x + ∑ j, q j = (x + q i) + ∑ j ∈ Finset.univ.erase i, q j := by
  rw [add_assoc, Finset.add_sum_erase _ _ (Finset.mem_univ i)]

/-- The hypothesis at i consists of a tight upper bound on R i and
    membership of all its tight points in P + Q i. The other lifts only
    need upper bounds on their negative terms at this price. -/
theorem contact (i : I) (w : E →+ ℝ) (b : ℝ) (a : I → ℝ)
    (hr : ∀ r ∈ R i, w r ≤ b)
    (ht : ∀ r ∈ R i, w r = b → ∃ p ∈ P, ∃ v ∈ Q i, r = p + v)
    (hq : ∀ j, ∀ v ∈ Q j, w v ≤ a j)
    {z : E} (hz : z ∈ joint Q R) :
    w z ≤ b + ∑ j ∈ Finset.univ.erase i, a j ∧
    (w z = b + ∑ j ∈ Finset.univ.erase i, a j → z ∈ base P Q) := by
  obtain ⟨x, q, h, hx, rfl⟩ := hz
  have hu := hr _ (hx i)
  have hv : (∑ j ∈ Finset.univ.erase i, w (q j)) ≤
      ∑ j ∈ Finset.univ.erase i, a j :=
    Finset.sum_le_sum (fun j _ => hq j _ (h j))
  rw [split x q i, map_add, map_sum] -- split the value in the bound
  constructor
  · exact add_le_add hu hv
  · intro he
    obtain ⟨p, hp, v, hvi, eq⟩ := ht _ (hx i) (by linarith)
    let q' : I → E := fun j => if j = i then v else q j
    refine ⟨p, q', hp, ?_, ?_⟩
    · intro j
      by_cases hji : j = i
      · subst j
        simpa [q'] using hvi
      · simpa [q', hji] using h j
    · rw [split p q' i, eq]
      have hi : q' i = v := by simp [q']
      rw [hi]
      congr 1
      exact Finset.sum_congr rfl (fun j hj => (if_neg (Finset.mem_erase.mp hj).1).symm)

#print axioms contains
#print axioms split
#print axioms contact

end LocalContacts
