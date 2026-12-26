import Mathlib.Data.Nat.Choose.Vandermonde
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite real-weight inequalities used in product.md (11)-(15). -/
namespace ParityLists
open Finset

variable {X Y : Type*}

/-- If the capped mass is at most b + Rt, reduce the total to b
by removing at most R atoms, counting fractional removals. -/
theorem removeExcess (I : Finset X) (f : X → ℝ) (b R : ℝ)
    (hf : ∀ i ∈ I, 0 < f i) (hb : 0 ≤ b) (hr : 0 ≤ R)
    (h : b ≤ ∑ i ∈ I, f i)
    (hcap : ∀ t : ℝ, 0 < t → (∑ i ∈ I, min (f i) t) ≤ b + R * t) :
    ∃ a : X → ℝ, (∀ i ∈ I, 0 ≤ a i ∧ a i ≤ 1) ∧
    (∑ i ∈ I, a i) ≤ R ∧ (∑ i ∈ I, (1-a i)*f i) = b := by
  classical
  induction I using Finset.strongInductionOn generalizing R with
  | _ I ih =>
    rcases I.eq_empty_or_nonempty with he | he
    · subst I
      simp only [sum_empty] at h
      exact ⟨fun _ => 0, by simp, by simpa using hr, by simpa using hb.antisymm h⟩
    obtain ⟨x, hx, hmax⟩ := I.exists_max_image f he
    have hp := hf x hx
    have hmaxcap := hcap (f x) hp
    have hall : (∑ i ∈ I, min (f i) (f x)) = ∑ i ∈ I, f i :=
      sum_congr rfl fun i hi => min_eq_left (hmax i hi)
    rw [hall, ← sum_erase_add I f hx] at hmaxcap
    rw [← sum_erase_add I f hx] at h
    have extend (a : X → ℝ) (v : ℝ)
        (ha : ∀ i ∈ I.erase x, 0 ≤ a i ∧ a i ≤ 1) (hv : 0 ≤ v ∧ v ≤ 1)
        (hs : (∑ i ∈ I.erase x, a i) + v ≤ R)
        (heq : (∑ i ∈ I.erase x, (1-a i)*f i) + (1-v)*f x = b) :
        ∃ a : X → ℝ, (∀ i ∈ I, 0 ≤ a i ∧ a i ≤ 1) ∧
          (∑ i ∈ I, a i) ≤ R ∧ (∑ i ∈ I, (1-a i)*f i) = b := by
      let a' := fun i => if i = x then v else a i
      have ex : a' x = v := if_pos rfl
      have ey : ∀ i ∈ I.erase x, a' i = a i :=
        fun _ hi => if_neg (mem_erase.mp hi).1
      refine ⟨a', ?_, ?_, ?_⟩
      · intro i hi
        by_cases eq : i = x
        · rwa [eq, ex]
        · rw [ey i (mem_erase.mpr ⟨eq, hi⟩)]
          exact ha i (mem_erase.mpr ⟨eq, hi⟩)
      · rw [← sum_erase_add I a' hx, ex, sum_congr rfl ey]
        exact hs
      · rw [← sum_erase_add I _ hx, ex]
        have aux : (∑ i ∈ I.erase x, (1-a' i)*f i) =
            ∑ i ∈ I.erase x, (1-a i)*f i := by
          apply sum_congr rfl
          intro i hi
          rw [ey i hi]
        rwa [aux]
    by_cases small : b ≤ ∑ i ∈ I.erase x, f i
    · have hr' : 0 ≤ R - 1 := by
        apply nonneg_of_mul_nonneg_left _ hp
        nlinarith
      have cap' : ∀ t : ℝ, 0 < t →
          (∑ i ∈ I.erase x, min (f i) t) ≤ b + (R-1)*t := by
        intro t ht
        rcases le_total t (f x) with hl | hg
        · have aux := hcap t ht
          rw [← sum_erase_add I _ hx, min_eq_right hl] at aux
          linarith
        · have aux : (∑ i ∈ I.erase x, min (f i) t) ≤ ∑ i ∈ I.erase x, f i :=
            sum_le_sum fun _ _ => min_le_left _ _
          nlinarith [mul_nonneg hr' (sub_nonneg.mpr hg)]
      obtain ⟨a, ha, hs, heq⟩ := ih (I.erase x) (erase_ssubset hx) (R-1)
        (fun i hi => hf i (mem_of_mem_erase hi)) hr' small cap'
      exact extend a 1 ha ⟨zero_le_one, le_rfl⟩ (by linarith) (by simpa using heq)
    · let v := ((∑ i ∈ I.erase x, f i) + f x - b) / f x
      have veq : v*f x = (∑ i ∈ I.erase x, f i) + f x - b :=
        div_mul_cancel₀ _ hp.ne'
      have lo : 0 ≤ v := div_nonneg (sub_nonneg.mpr h) hp.le
      have hi : v ≤ 1 := (div_le_iff₀ hp).mpr (by linarith)
      have le : v ≤ R := (div_le_iff₀ hp).mpr (by linarith)
      apply extend (fun _ => 0) v (by simp) ⟨lo, hi⟩ (by simpa using le)
      simp only [sub_zero, one_mul]
      linarith [veq]

/-- A cell need not be heavy. For a product, the part tagged in both
factors costs its fractional size times the cap, even on negative entries. -/
theorem atom (hit : Prop) [Decidable hit] {u v a b t : ℝ}
    (hu : 0 ≤ u) (hv : 0 ≤ v) (ht : 0 ≤ t)
    (ha : 0 ≤ a ∧ a ≤ 1) (hb : 0 ≤ b ∧ b ≤ 1) :
    (if hit then min (u*v) t else -(u*v)) ≤
      (if hit then (1-a)*u else -((1-a)*u))*v +
      (a*u)*(if hit then (1-b)*v else -((1-b)*v)) + t*(a*b) := by
  have h0 := mul_nonneg ha.1 hb.1
  have h1 : a*b ≤ 1 := mul_le_one₀ ha.2 hb.1 hb.2
  by_cases yes : hit
  · simp only [if_pos yes]
    have l := mul_le_mul_of_nonneg_left (min_le_left (u*v) t) (sub_nonneg.mpr h1)
    have r := mul_le_mul_of_nonneg_left (min_le_right (u*v) t) h0
    linarith
  · simp only [if_neg yes]
    linarith [mul_nonneg (mul_nonneg hu hv) h0, mul_nonneg ht h0]

/-- For a combined cell, fixing either word specifies a cell on the
other side. These section hypotheses express balance of both remainders. -/
theorem tensor (I : Finset X) (J : Finset Y)
    (hit : X → Y → Prop) [∀ i j, Decidable (hit i j)]
    (u a : X → ℝ) (v b : Y → ℝ) (t R S : ℝ)
    (ht : 0 ≤ t)
    (hu : ∀ i ∈ I, 0 ≤ u i) (hv : ∀ j ∈ J, 0 ≤ v j)
    (ha : ∀ i ∈ I, 0 ≤ a i ∧ a i ≤ 1)
    (hb : ∀ j ∈ J, 0 ≤ b j ∧ b j ≤ 1)
    (ra : (∑ i ∈ I, a i) ≤ R) (rb : (∑ j ∈ J, b j) ≤ S)
    (col : ∀ j ∈ J, (∑ i ∈ I, if hit i j then (1-a i)*u i else -((1-a i)*u i)) ≤ 0)
    (row : ∀ i ∈ I, (∑ j ∈ J, if hit i j then (1-b j)*v j else -((1-b j)*v j)) ≤ 0) :
    (∑ i ∈ I, ∑ j ∈ J, if hit i j then min (u i*v j) t else -(u i*v j)) ≤
      t * (R*S) := by
  let A := fun i j => if hit i j then (1-a i)*u i else -((1-a i)*u i)
  let B := fun i j => if hit i j then (1-b j)*v j else -((1-b j)*v j)
  have left : (∑ i ∈ I, ∑ j ∈ J, A i j * v j) ≤ 0 := by
    rw [sum_comm]
    apply sum_nonpos
    intro j hj
    rw [← sum_mul]
    exact mul_nonpos_of_nonpos_of_nonneg (col j hj) (hv j hj)
  have right : (∑ i ∈ I, ∑ j ∈ J, (a i*u i) * B i j) ≤ 0 := by
    apply sum_nonpos
    intro i hi
    rw [← mul_sum]
    exact mul_nonpos_of_nonneg_of_nonpos (mul_nonneg (ha i hi).1 (hu i hi)) (row i hi)
  have last : (∑ i ∈ I, ∑ j ∈ J, t*(a i*b j)) ≤ t*(R*S) := by
    simp only [← mul_sum, ← sum_mul]
    have a0 : 0 ≤ ∑ i ∈ I, a i := sum_nonneg fun i hi => (ha i hi).1
    have b0 : 0 ≤ ∑ j ∈ J, b j := sum_nonneg fun j hj => (hb j hj).1
    exact mul_le_mul_of_nonneg_left (mul_le_mul ra rb b0 (a0.trans ra)) ht
  calc
    _ ≤ ∑ i ∈ I, ∑ j ∈ J, (A i j * v j + (a i*u i)*B i j + t*(a i*b j)) := by
      apply sum_le_sum
      intro i hi
      apply sum_le_sum
      intro j hj
      exact atom (hit i j) (hu i hi) (hv j hj) ht (ha i hi) (hb j hj)
    _ ≤ _ := by
      simp only [sum_add_distrib]
      linarith

/-- The two exceptional cuts may use the current worst constant. -/
theorem close {R B c : ℝ} (hb : 1 ≤ B) (hc : c ≤ 2)
    (h : R^2 ≤ B^2 + c * (R-B)) : R ≤ B := by
  by_contra! hgt
  have hp : 0 < R+B-c := by linarith
  nlinarith [mul_pos (sub_pos.mpr hgt) hp]

/-- Number of pairs of central subsets with a fixed difference size 2k,
first choosing the difference and then choosing the first subset. -/
theorem cutTerm (r k : ℕ) (hk : k ≤ r / 2) :
    r.choose (2*k) * (2*k).choose k * (r-2*k).choose ((r-2*k)/2) =
      r.choose (r/2) * ((r-r/2).choose k * (r/2).choose (r/2-k)) := by
  let s := r/2
  have hs : s ≤ r-k := by dsimp [s]; omega
  have h1 := Nat.choose_mul (n := r-k) (k := s) (s := k) hs hk
  have h2 := Nat.choose_mul (n := r-k) (k := s) (s := s-k) hs (by omega)
  rw [show r-k-k = r-2*k by omega] at h1
  rw [Nat.choose_symm (n := s) hk, show r-k-(s-k) = r-s by omega,
      show s-(s-k) = k by omega] at h2
  change _ = r.choose s * ((r-s).choose k * s.choose (s-k))
  rw [Nat.choose_mul (n := r) (k := 2*k) (s := k) (by omega) (by omega),
      show 2*k-k = k by omega, show (r-2*k)/2 = s-k by dsimp [s]; omega,
      mul_assoc, ← h1, h2, Nat.choose_symm hk]
  rw [mul_comm ((r-s).choose k), ← mul_assoc, ← Nat.choose_mul (by omega : s ≤ r) hk,
      mul_assoc]

/-- Equation (14), including odd and empty block lengths. -/
theorem centralCuts (r : ℕ) :
    (∑ k ∈ range (r/2+1),
      r.choose (2*k) * (2*k).choose k * (r-2*k).choose ((r-2*k)/2)) =
        (r.choose (r/2))^2 := by
  have h := Nat.add_choose_eq (r-r/2) (r/2) (r/2)
  rw [Nat.sub_add_cancel (by omega : r/2 ≤ r),
      Finset.Nat.sum_antidiagonal_eq_sum_range_succ
        (fun i j => (r-r/2).choose i * (r/2).choose j)] at h
  rw [sq]
  conv_rhs =>
    rhs
    rw [h]
  rw [mul_sum]
  exact sum_congr rfl fun k hk => cutTerm r k (Nat.le_of_lt_succ (mem_range.mp hk))

#print axioms removeExcess
#print axioms atom
#print axioms tensor
#print axioms close
#print axioms cutTerm
#print axioms centralCuts
end ParityLists
