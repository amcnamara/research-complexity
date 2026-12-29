import Mathlib.Algebra.Group.Subgroup.Basic
import Mathlib.Data.Nat.Basic

namespace SharedAmplification

variable {X Y K : Type*} [AddCommGroup X] [AddCommGroup Y] [AddCommGroup K]

/-- After subtracting a correction in the common kernel, only the new row
    needs checking. In characteristic two this is exactly addition. -/
theorem changeRow (D : X →+ Y) (old newRow : X →+ K) (corr : K → X)
    (preserve : ∀ v, D (corr v) = 0) (fixRow : ∀ v, old (corr v) = v) (x : X) :
    (∃ v, D (x - corr v) = 0 ∧ old (x - corr v) = 0 ∧ newRow x = 0) ↔
    (D x = 0 ∧ newRow x = 0) := by
  constructor
  · rintro ⟨v,h,_,last⟩
    rw [map_sub,preserve,sub_zero] at h
    exact ⟨h,last⟩
  · rintro ⟨hx,last⟩
    exact ⟨old x,by rw [map_sub,hx,preserve,sub_zero],
      by rw [map_sub,fixRow,sub_self],last⟩

theorem mixedRank (r ρ j f rank : ℕ)
    (retained : min r ρ ≤ rank+j+f) :
    min r ρ ≤ min (rank+j) ρ + f := by omega

theorem restore (r ρ j f kept extra : ℕ)
    (retained : min r ρ ≤ kept+j+f) (dim : kept ≤ ρ)
    (random : min j (ρ-kept) ≤ extra+f) :
    min r ρ ≤ kept+extra+2*f := by omega

theorem splitErrors (s a b : ℕ) (badVersions : a < (s+1)/2)
    (badPaths : b < (s+1)/2) : a+b < s := by omega

#print axioms changeRow
#print axioms mixedRank
#print axioms restore
#print axioms splitErrors
end SharedAmplification
