import Mathlib.Algebra.Module.BigOperators
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! Split all varying diagonal constraints at once. Other labels
retain their actual predicates. All arrays and test functions are finite
in the averaging theorem. No distributional independence is assumed. -/

noncomputable section
open scoped BigOperators Classical
namespace PairLaw

variable {I U X : Type} [AddCommGroup X]

abbrev Blocks (I U X : Type) := I → U → I → X
def read (R : Blocks I U X) (j : I) : U → X := fun u => R j u j

variable (D : Set I) (G : U → Set I)
    (outside inside : I → (U → X) → Prop)

/-- Full arrays, with a separate law on either side of the cut. -/
abbrev Arrays :=
  {R : Blocks I U X // (∀ j ∉ D, outside j (read R j)) ∧
                       (∀ j ∈ D, inside j (read R j))}

/-- Independent of the predicates used on the changed labels. -/
abbrev Base :=
  {R : Blocks I U X // (∀ j ∉ D, outside j (read R j)) ∧
                       (∀ j ∈ D, read R j = 0)}

abbrev Values := (j : D) → {x : U → X // inside j.val x}

def takeValues (R : Arrays D outside inside) : Values D inside :=
  fun j => ⟨read R.val j.val, R.property.2 _ j.property⟩

def shift (t : Values D inside) : Blocks I U X :=
  fun j u l => if h : j ∈ D then
    if l ∈ G u then 0 else (t ⟨j, h⟩).val u
  else 0

variable (miss : ∀ j ∈ D, ∀ u, j ∉ G u)
include miss

def strip (R : Arrays D outside inside) : Base D outside := by
  refine ⟨R.val - shift D G inside (takeValues D outside inside R), ?_, ?_⟩
  · intro j hj
    have h := R.property.1 j hj
    convert h using 1
    funext u
    simp [read, shift, hj]
  · intro j hj
    funext u
    simp [read, shift, hj, miss j hj u, takeValues]

def fill (C : Base D outside) (t : Values D inside) : Arrays D outside inside := by
  refine ⟨C.val + shift D G inside t, ?_, ?_⟩
  · intro j hj
    have h := C.property.1 j hj
    convert h using 1
    funext u
    simp [read, shift, hj]
  · intro j hj
    have h := (t ⟨j, hj⟩).property
    convert h using 1
    funext u
    have z := congrFun (C.property.2 j hj) u
    simp [read] at z
    simp [read, shift, hj, miss j hj u, z]

theorem recover (C : Base D outside) (t : Values D inside) :
    takeValues D outside inside (fill D G outside inside miss C t) = t := by
  funext j
  apply Subtype.ext
  funext u
  have z := congrFun (C.property.2 j.val j.property) u
  simp [read] at z
  simp [fill, takeValues, read, shift, j.property, miss _ j.property u, z]

def split :
    Arrays D outside inside ≃ Base D outside × Values D inside where
  toFun R := (strip D G outside inside miss R, takeValues D outside inside R)
  invFun p := fill D G outside inside miss p.1 p.2
  left_inv R := by
    apply Subtype.ext
    exact sub_add_cancel _ _
  right_inv p := by
    apply Prod.ext
    · change strip D G outside inside miss (fill D G outside inside miss p.1 p.2) = p.1
      apply Subtype.ext
      simp only [strip, recover D G outside inside miss]
      exact add_sub_cancel_right _ _
    · exact recover D G outside inside miss p.1 p.2

/-- On the hyperplane the complete output agrees across any two sets of
diagonal constraints if the chosen values agree away from that slot. -/
theorem sameView [Fintype I] [Fintype U] {K : Type} [Field K] [Module K X]
    (other : I → (U → X) → Prop) (C : Base D outside)
    (t : Values D inside) (r : Values D other)
    (u : U) (agree : ∀ j : D, ∀ v, v ≠ u → (t j).val v = (r j).val v)
    (z : U → I → K) (hz : (∑ l, if l ∈ G u then 0 else z u l) = 0)
    (j : I) :
    (∑ v, ∑ l, z v l • (fill D G outside inside miss C t).val j v l) =
    (∑ v, ∑ l, z v l • (fill D G outside other miss C r).val j v l) := by
  by_cases h : j ∈ D
  · have formula (P : I → (U → X) → Prop) (a : Values D P) (v : U) :
        (∑ l, z v l • (fill D G outside P miss C a).val j v l) =
        (∑ l, z v l • C.val j v l) +
          (∑ l, if l ∈ G v then 0 else z v l) • (a ⟨j, h⟩).val v := by
      rw [Finset.sum_smul, ← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro l _
      by_cases hl : l ∈ G v <;> simp [fill, shift, h, hl, smul_add]
    apply Finset.sum_congr rfl
    intro v _
    rw [formula inside t v, formula other r v]
    by_cases hv : v = u
    · simp [hv, hz]
    · rw [agree _ v hv]
  · simp [fill, shift, h]

/-- A uniform average over compatible arrays is exactly a uniform average
over common residuals followed by independent admissible diagonals. -/
theorem uniform [Fintype I] [Fintype U] [Fintype X]
    (score : Arrays D outside inside → ℝ) :
    (∑ R, score R) / Fintype.card (Arrays D outside inside) =
    (∑ C : Base D outside,
       (∑ t : Values D inside, score (fill D G outside inside miss C t)) /
         Fintype.card (Values D inside)) / Fintype.card (Base D outside) := by
  let e := split D G outside inside miss
  rw [← e.symm.sum_comp score, Fintype.sum_prod_type,
    Fintype.card_congr e, Fintype.card_prod, Nat.cast_mul, mul_comm, ← div_div]
  simp only [div_eq_mul_inv, Finset.sum_mul]
  rfl

#print axioms split
#print axioms uniform
#print axioms sameView
end PairLaw
