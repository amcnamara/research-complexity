import Mathlib.LinearAlgebra.Matrix.Adjugate
import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Algebraic core of the interior-volume test. Flags and their
   incidence pairing are supplied by the polyhedral argument. -/
namespace InteriorVolume
open Matrix Finset
abbrev K := ZMod 2
variable {I : Type} [Fintype I] [DecidableEq I]

theorem twice (x : K) : x + x = 0 := by
  rw [← two_mul, show (2 : K) = 0 by decide, zero_mul]

theorem adj (M : Matrix I I K) (v : I → K) :
    M.adjugate *ᵥ (M *ᵥ v) = M.det • v := by
  rw [mulVec_mulVec, adjugate_mul, smul_mulVec_assoc, one_mulVec]

def minor (k : I) (M : Matrix I I K) (i : I) :=
  (M.updateRow i (Pi.single k 1)).det

/-- Replace one row by a fixed coordinate vector and sum over rows. -/
theorem replacements (M : Matrix I I K) (h : M *ᵥ 1 = 1) (k : I) :
    M.det = ∑ i, minor k M i := by
  have a := adj M 1
  rw [h] at a
  have b := congrFun a k
  simp only [Matrix.mulVec, dotProduct, Pi.one_apply, mul_one, Pi.smul_apply,
    smul_eq_mul, adjugate_apply] at b
  exact b.symm

/-- The unique unpaired nonzero incidence contributes exactly one. -/
theorem pairSum {A : Type} [Fintype A] [DecidableEq A]
    (f : A → K) (a : A) (ha : f a = 1) (g : A → A)
    (fix : g a = a) (invol : Function.Involutive g)
    (equal : ∀ x, f (g x) = f x)
    (single : ∀ x, g x = x → f x ≠ 0 → x = a) :
    ∑ x, f x = 1 := by
  have h : ∑ x ∈ univ.erase a, f x = 0 := by
    apply Finset.sum_involution (fun x _ => g x)
    · intro x _
      exact (congrArg (fun y => f x + y) (equal x)).trans (twice (f x))
    · intro x hx hn he
      exact (mem_erase.mp hx).1 (single x he hn)
    · intro x hx
      refine mem_erase.mpr ⟨?_, mem_univ _⟩
      exact fun h => (mem_erase.mp hx).1 (invol.injective (h.trans fix.symm))
    · intro x _
      exact invol x
  rw [← add_sum_erase univ f (mem_univ a), h, add_zero, ha]

variable {F : Type} [Fintype F] [DecidableEq F]
def incidence (k : I) (M : F → Matrix I I K) (p : F × I) :=
  minor k (M p.1) p.2

theorem flagParity (M : F → Matrix I I K) (odd : ∀ f, M f *ᵥ 1 = 1)
    (k : I) (a : F × I) (ha : incidence k M a = 1)
    (g : F × I → F × I) (fix : g a = a) (invol : Function.Involutive g)
    (equal : ∀ x, incidence k M (g x) = incidence k M x)
    (single : ∀ x, g x = x → incidence k M x ≠ 0 → x = a) :
    ∑ f, (M f).det = 1 := by
  have h := pairSum (incidence k M) a ha g fix invol equal single
  rw [Fintype.sum_prod_type] at h
  exact (sum_congr rfl (fun f _ => replacements (M f) (odd f) k)).trans h

theorem boundaryZero (M : Matrix I I K) (z : I → K)
    (nz : z ≠ 0) (hz : M *ᵥ z = 0) : M.det = 0 := by
  have h := adj M z
  rw [hz, mulVec_zero] at h
  by_contra hn
  have h1 : M.det = 1 := (show ∀ x : K, x ≠ 0 → x = 1 by decide) M.det hn
  rw [h1, one_smul] at h
  exact nz h.symm

/-- All coordinates of the primitive normal and the common value are odd. -/
theorem oddRay (M : Matrix I I K) (odd : M *ᵥ 1 = 1) (hd : M.det = 1)
    (z : I → K) (c : K) (nz : z ≠ 0) (hz : M *ᵥ z = c • (1 : I → K)) :
    z = 1 ∧ c = 1 := by
  have hv := adj M z
  have hu := adj M 1
  rw [odd, hd, one_smul] at hu
  rw [hz, mulVec_smul, hu, hd, one_smul] at hv
  have hc : c ≠ 0 := by
    intro he
    rw [he, zero_smul] at hv
    exact nz hv.symm
  have h1 : c = 1 := (show ∀ x : K, x ≠ 0 → x = 1 by decide) c hc
  rw [h1, one_smul] at hv
  exact ⟨hv.symm, h1⟩

/-- Agreement modulo two of the sum and difference labels. -/
theorem signedSum (a b : K) : a-b = a+b := by
  rw [sub_eq_add_neg, neg_eq_of_add_eq_zero_right (twice b)]

theorem volumeCell (M : Matrix I I K) (odd : M *ᵥ 1 = 1) (k : I) :
    (M.updateCol k 1).det = M.det := by
  have h := adj M 1
  rw [odd, ← cramer_eq_adjugate_mulVec] at h
  simpa [cramer_apply] using congrFun h k

omit [DecidableEq F] in
/-- A nonzero full flag must occur when the total is odd. -/
theorem witness (M : F → Matrix I I K) (tot : ∑ f, (M f).det = 1) :
    ∃ f, (M f).det = 1 := by
  by_contra h
  have z (f : F) : (M f).det = 0 := by
    by_contra hn
    exact h ⟨f, (show ∀ x : K, x ≠ 0 → x = 1 by decide) _ hn⟩
  have hn : (0 : K) ≠ 1 := by decide
  exact hn ((sum_eq_zero (fun f _ => z f)).symm.trans tot)

#print axioms twice
#print axioms adj
#print axioms replacements
#print axioms pairSum
#print axioms flagParity
#print axioms boundaryZero
#print axioms oddRay
#print axioms signedSum
#print axioms volumeCell
#print axioms witness
end InteriorVolume
