import Digits
import Mathlib.Tactic.Positivity

namespace Winding

/-- A fixed F=q and the right branch in the only relevant residue interval. -/
theorem rightRange {q B v : ℤ} (lo : -q ≤ v)
    (odd : v%2 = 1) (even : q%2 = 0) (legal : -1-v ≤ B) (margin : B+q ≤ -3*v-2) :
    let d := (v+q+1)/2
    q ≤ B+2*H (-d) ∧ B+2*H (-d) ≤ 2*q-3 := by
  have a := size (-((v+q+1)/2))
  dsimp only
  omega

/-- A fixed F=2q on the part v<q. -/
theorem leftRange {q B v : ℤ} (lo : 0 ≤ B) (hi : v < q)
    (odd : v%2 = 1) (even : q%2 = 0) (margin : B+2*q ≤ 3*v+1) :
    0 ≤ B+2*H ((q-v)/2) ∧ B+2*H ((q-v)/2) ≤ q-2 := by
  have a := size ((q-v)/2)
  omega

def hit (q x : ℤ) : Prop := ∃ n : ℤ, x+1 = q*n

lemma nohit {q x : ℤ} (pos : 0 < q)
    (bounds : (0 ≤ x ∧ x ≤ q-2) ∨ (q ≤ x ∧ x ≤ 2*q-3)) : ¬hit q x := by
  rintro ⟨n,h⟩
  have sn : n ≤ 0 ∨ n = 1 ∨ n ≥ 2 := by omega
  rcases sn with le | one | ge
  · have := mul_nonpos_of_nonneg_of_nonpos pos.le le
    omega
  · rw [one, mul_one] at h
    omega
  · have := mul_le_mul_of_nonneg_left ge pos.le
    omega

/-- The shifted point indicator that could otherwise activate the correction
    is zero on either of the two boundary cases. -/
theorem vanish (a : ℕ) (B v : ℤ) (odd : v%2 = 1) :
    let q : ℤ := 2^(a+1)
    ((-q ≤ v ∧ v < 0 ∧ -1-v ≤ B ∧ B+q ≤ -3*v-2) ∨
      (0 ≤ B ∧ v < q ∧ B+2*q ≤ 3*v+1)) →
    ¬ hit q (B+2*H ((q-v)/2)) := by
  intro q cases
  have pos : 0 < q := by unfold q; positivity
  have even : q%2 = 0 := by unfold q; rw [pow_succ]; omega
  rcases cases with ⟨lo,_,legal,margin⟩ | ⟨lo,hi,margin⟩
  · have rg := rightRange lo odd even legal margin
    dsimp only at rg
    obtain ⟨r, hr⟩ := shift (a+1) (-((v+q+1)/2)) 1
    change H (_ + q*1) = H _ + q*r at hr
    rw [show -((v+q+1)/2)+q*1 = (q-v)/2 by omega] at hr
    rintro ⟨t,ht⟩
    apply nohit pos (Or.inr rg)
    use t-2*r
    rw [hr] at ht
    rw [mul_sub, ← ht]
    ring
  · exact nohit pos (Or.inl (leftRange lo hi odd even margin))

#print axioms rightRange
#print axioms leftRange
#print axioms vanish
end Winding
