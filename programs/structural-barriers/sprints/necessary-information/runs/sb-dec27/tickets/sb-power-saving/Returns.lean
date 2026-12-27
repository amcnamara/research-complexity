import Midpoint

/-! Subprobability kernels. K in the midpoint argument includes
survival on one half of the path. The target uses the original
supplier weights μ and the joint law includes both halves. -/
namespace Surviving
open Finset Midpoint
noncomputable section
variable {S M : Type*} [Fintype S] [Fintype M]

theorem halfMass (q : M → ℝ) (K : M → S → ℝ)
    (hq : ∀ m, 0 ≤ q m) (hK : ∀ m i, 0 ≤ K m i)
    (hs : ∀ m, (∑ j, K m j) ≤ 1) (i : S) :
    (∑ j, joint q K i j) ≤ mass q K i := by
  unfold joint mass
  rw [sum_comm]
  apply sum_le_sum
  intro m _
  rw [← mul_sum]
  exact mul_le_of_le_one_right (mul_nonneg (hq m) (hK m i)) (hs m)

/-- Given midpoint factorization of surviving paths, a set b of
low-return starts within a with survival at least one half
has original mass at most four times the threshold. -/
theorem lowSurvivalReturn (q : M → ℝ) (K : M → S → ℝ) (μ b a : S → ℝ) (η : ℝ)
    (hq : ∀ m, 0 ≤ q m) (h1 : ∑ m, q m = 1)
    (hK : ∀ m i, 0 ≤ K m i) (hs : ∀ m, (∑ i, K m i) ≤ 1)
    (hb : ∀ i, 0 ≤ b i) (hle : ∀ i, b i ≤ a i)
    (he : 0 ≤ η)
    (alive : ∀ i, 0 < b i → μ i / 2 ≤ ∑ j, joint q K i j)
    (bad : ∀ i, 0 < b i → ∑ j, joint q K i j * a j ≤ η * μ i) :
    ∑ i, μ i * b i ≤ 4 * η := by
  have compare : ∀ i, 0 < b i → μ i ≤ 2 * mass q K i := by
    intro i hi
    linarith only [alive i hi, halfMass q K hq hK hs i]
  have weak : ∀ i, 0 < b i → ∑ j, joint q K i j * a j ≤ (2*η) * mass q K i := by
    intro i hi
    linarith only [bad i hi, mul_le_mul_of_nonneg_left (compare i hi) he]
  have half := lowReturn q K b a (2*η) hq h1 hK hb hle (by positivity) weak
  have cmp : (∑ i, μ i * b i) ≤ 2 * ∑ i, mass q K i * b i := by
    rw [mul_sum]
    apply sum_le_sum
    intro i _
    rcases (hb i).eq_or_lt with hi|hi
    · simp [← hi]
    linarith only [mul_le_mul_of_nonneg_right (compare i hi) (hb i)]
  linarith only [cmp, half]

def tail {A : Type*} [Fintype A] (p : A → ℝ) (x : ℝ) (y : A → ℝ) (t : ℝ) :=
  ∑ i, if t < |x - y i| then p i else 0

/-- Failure estimates compose at the original transition weights. -/
theorem compose (p : M → ℝ) (r : M → S → ℝ) (x : ℝ) (y : M → ℝ) (z : S → ℝ)
    (s t u v : ℝ) (hp : ∀ m, 0 ≤ p m) (hr : ∀ m i, 0 ≤ r m i)
    (p1 : (∑ m, p m) ≤ 1) (r1 : ∀ m, (∑ i, r m i) ≤ 1)
    (hv : 0 ≤ v) (first : tail p x y s ≤ u) (next : ∀ m, tail (r m) (y m) z t ≤ v) :
    tail (fun i => ∑ m, p m * r m i) x z (s+t) ≤ u + v := by
  have h : tail (fun i => ∑ m, p m * r m i) x z (s+t) ≤
      tail p x y s + (∑ m, p m) * v := by
    unfold tail
    simp only [ite_sum_zero, sum_mul]
    rw [sum_comm, ← sum_add_distrib]
    apply sum_le_sum
    intro m _
    by_cases far : s < |x - y m|
    · rw [if_pos far]
      calc
        _ ≤ ∑ i, p m * r m i := by
          apply sum_le_sum
          intro i _
          split
          · exact le_rfl
          · exact mul_nonneg (hp m) (hr m i)
        _ ≤ p m + p m * v := by
          rw [← mul_sum]
          exact le_add_of_le_of_nonneg (mul_le_of_le_one_right (hp m) (r1 m))
            (mul_nonneg (hp m) hv)
    · rw [if_neg far, zero_add]
      refine le_trans ?_ (mul_le_mul_of_nonneg_left (next m) (hp m))
      unfold tail
      rw [mul_sum]
      apply sum_le_sum
      intro i _
      by_cases fail : s+t < |x - z i|
      · have big : t < |y m - z i| := by
          linarith only [fail,not_lt.mp far, abs_sub_le x (y m) (z i)]
        rw [if_pos fail, if_pos big]
      rw [if_neg fail]
      exact mul_nonneg (hp m) (by split <;> [exact hr m i; exact le_rfl])
  exact h.trans (add_le_add first (mul_le_of_le_one_left hv p1))


variable {B : Type*}

omit [Fintype S] [Fintype M] in
/-- Detailed balance survives deleting the same edges in both directions. -/
theorem restrictEdge (p : S → ℝ) (q : M → ℝ) (F : S → M → ℝ)
    (R : M → S → ℝ) (g : S → M → ℝ)
    (bal : ∀ i m, p i * F i m = q m * R m i) (i : S) (m : M) :
    p i * (F i m * g i m) = q m * (R m i * g i m) := by
  rw [← mul_assoc, bal, mul_assoc]

omit [Fintype S] in
/-- Concatenating the forward pieces reverses the order of backward pieces. -/
theorem concatenate (p : S → ℝ) (q : M → ℝ) (u : B → ℝ)
    (F : S → M → ℝ) (R : M → S → ℝ) (A : M → B → ℝ) (C : B → M → ℝ)
    (bal : ∀ i m, p i * F i m = q m * R m i)
    (bal' : ∀ m j, q m * A m j = u j * C j m) (i : S) (j : B) :
    p i * (∑ m, F i m * A m j) = u j * ∑ m, C j m * R m i := by
  rw [mul_sum, mul_sum]
  apply sum_congr rfl
  intro m _
  rw [← mul_assoc, bal, mul_right_comm, bal', mul_assoc]

omit [Fintype S] in
theorem factor (μ : S → ℝ) (q : M → ℝ) (F : S → M → ℝ) (K : M → S → ℝ)
    (bal : ∀ i m, μ i * F i m = q m * K m i) (i j : S) :
    μ i * (∑ m, F i m * K m j) = joint q K i j := by
  unfold joint
  rw [mul_sum]
  apply sum_congr rfl
  intro m _
  rw [← mul_assoc, bal]

/-- A single surviving endpoint in the target event satisfies both tests. -/
theorem witness (p : S → ℝ) (A : Finset S) (a b s t u v : ℝ)
    (x y : S → ℝ) (hp : ∀ i, 0 ≤ p i)
    (tx : tail p a x s ≤ u) (ty : tail p b y t ≤ v)
    (hit : u+v < ∑ i ∈ A, p i) :
    ∃ i ∈ A, 0 < p i ∧ |a-x i| ≤ s ∧ |b-y i| ≤ t := by
  by_contra none
  have bad : (∑ i ∈ A, p i) ≤ tail p a x s + tail p b y t := by
    unfold tail
    rw [← sum_add_distrib]
    refine le_trans (sum_le_sum ?_) (sum_le_sum_of_subset_of_nonneg
      (subset_univ A) (fun i _ _ => ?_))
    · intro i hi
      split <;> split
      · exact le_add_of_nonneg_right (hp i)
      · exact le_add_of_nonneg_right le_rfl
      · exact le_add_of_nonneg_left le_rfl
      · rename_i hx hy
        rw [add_zero]
        exact le_of_not_gt fun pos => none ⟨i,hi,pos,not_lt.mp hx,not_lt.mp hy⟩
    · exact add_nonneg (by split <;> [exact hp i; exact le_rfl])
        (by split <;> [exact hp i; exact le_rfl])
  exact (not_le_of_gt hit) (bad.trans (add_le_add tx ty))

#print axioms halfMass
#print axioms lowSurvivalReturn
#print axioms compose
#print axioms restrictEdge
#print axioms concatenate
#print axioms factor
#print axioms witness
end
end Surviving
