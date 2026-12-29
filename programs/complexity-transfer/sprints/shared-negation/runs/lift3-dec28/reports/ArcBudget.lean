import Mathlib.Tactic

/- Aggregate the context inequalities at all indegree cutoffs.
   These estimates are independent of the particular circuit. -/
namespace LiftThree.ArcBudget
open Real Finset

noncomputable def potential (m x : ℝ) := x * (log m - log x)

theorem logStep (m x b : ℝ) (hm : 0 < m) (hx : 0 ≤ x) (hb : 0 < b) :
    log b ≤ (x+1)*b/m + potential m (x+1) - potential m x := by
  have hi : 0 < x+1 := by linarith
  have head : x * (log (x+1) - log x) ≤ 1 := by
    rcases hx.eq_or_lt with h|h
    · rw [← h]
      simp
    have l := log_le_sub_one_of_pos (div_pos hi h)
    rw [log_div hi.ne' h.ne'] at l
    have s := mul_le_mul_of_nonneg_left l hx
    rwa [mul_sub x ((x+1)/x), mul_div_cancel₀ _ h.ne', mul_one, add_sub_cancel_left] at s
  have l := log_le_sub_one_of_pos (div_pos (mul_pos hi hb) hm)
  rw [log_div (mul_pos hi hb).ne' hm.ne', log_mul hi.ne' hb.ne'] at l
  unfold potential
  linarith

theorem logTotal (m : ℕ) (hm : 0 < (m : ℝ)) (b : ℕ → ℝ) (hb : ∀ i, 0 < b i) :
    ∑ i ∈ range m, log (b (i+1)) ≤
      (∑ i ∈ range m, ((i : ℝ)+1)*b (i+1)) / (m : ℝ) := by
  have step (i : ℕ) : log (b (i+1)) ≤
      ((i : ℝ)+1)*b (i+1)/m + (potential m ↑(i+1) - potential m i) := by
    rw [Nat.cast_add, Nat.cast_one, ← add_sub_assoc]
    exact logStep m i _ hm (by positivity) (hb _)
  have h := sum_le_sum (s := range m) (fun i _ => step i)
  rw [sum_add_distrib, ← sum_div, sum_range_sub (fun i : ℕ => potential m i)] at h
  simpa [potential] using h

theorem weightTotal (m : ℕ) (b n : ℕ → ℝ) (init : b 0 = 1)
    (nonneg : ∀ i, 0 ≤ b i)
    (recurrence : ∀ i, 2*b (i+1) = b i + n i) :
    (∑ i ∈ range m, ((i : ℝ)+1)*b (i+1)) ≤
      2 + ∑ i ∈ range (m+1), ((i : ℝ)+2)*n i := by
  let f := fun i : ℕ => 2*((i : ℝ)+1)*b i
  have step (i : ℕ) : (i : ℝ)*b i =
      ((i : ℝ)+2)*n i - (f (i+1)-f i) := by
    unfold f
    push_cast
    linarith [congrArg (fun z => ((i : ℝ)+2)*z) (recurrence i)]
  have h := sum_congr (rfl : range (m+1) = range (m+1)) (fun i _ => step i)
  rw [sum_sub_distrib, sum_range_sub, sum_range_succ'] at h
  have endpos : 0 ≤ f (m+1) := by
    unfold f
    exact mul_nonneg (by positivity) (nonneg _)
  have start : f 0 = 2 := by simp [f,init]
  push_cast at h
  linarith

theorem arcBound (m e c : ℝ) (he : 0 ≤ e) (hc : 1/2 ≤ c)
    (step : (m*(m-1)/2-e)*c ≤ (2+5*e)/m) :
    m ≤ Real.sqrt (2*e)+19 := by
  by_contra! h
  have hs := Real.sqrt_nonneg (2*e)
  have hq := Real.sq_sqrt (show 0 ≤ 2*e by linarith)
  have hh : 2*e < (m-19)^2 := by
    rw [← hq]
    exact pow_lt_pow_left₀ (by linarith) hs (by decide)
  have mp : 0 < m := by linarith
  have h1 : 9*m < m*(m-1)/2-e := by nlinarith
  have h2 : (2+5*e)/m ≤ 9*m/2 := by
    rw [div_le_iff₀ mp]
    nlinarith
  nlinarith [mul_le_mul_of_nonneg_left hc (show 0 ≤ m*(m-1)/2-e by linarith)]

/-- A first change at a vertex with j inputs can use at most 2^j contexts.
    For the suffix, remove the first free one and charge the others to arcs. -/
theorem slope (j h : ℕ) (le : j ≤ h) :
    h * (2^j-1) ≤ j * (2^h-1) := by
  induction h, le using Nat.le_induction with
  | base => exact le_rfl
  | succ h hle ih =>
    have step : (h+1) * (2^h-1) ≤ h * (2^(h+1)-1) := by
      cases h with
      | zero => simp
      | succ n =>
        rw [Nat.mul_sub, Nat.mul_sub]
        have h1 : 1 ≤ 2^(n+1) := Nat.one_le_two_pow
        rw [pow_succ _ (n+1)]
        have h2 : (n+1+1)*2^(n+1) + (n+1) ≤ (n+1)*(2^(n+1)*2) + (n+1+1) := by
          nlinarith
        omega
    by_cases hn : h = 0
    · subst h
      simp at hle
      subst j
      simp
    apply Nat.le_of_mul_le_mul_left _ (Nat.pos_of_ne_zero hn)
    calc
      _ = (h+1) * (h*(2^j-1)) := by ring
      _ ≤ (h+1) * (j*(2^h-1)) := Nat.mul_le_mul_left _ ih
      _ = j*((h+1)*(2^h-1)) := by ring
      _ ≤ j*(h*(2^(h+1)-1)) := Nat.mul_le_mul_left _ step
      _ = _ := by ring

theorem suffixPrice (h : ℕ) (js : Finset ℕ) (d : ℕ → ℕ)
    (cap : ∀ i ∈ js, d i ≤ h) :
    h * (∑ i ∈ js, (2^(d i)-1)) ≤ (∑ i ∈ js, d i) * (2^h-1) := by
  rw [Finset.mul_sum, Finset.sum_mul]
  exact Finset.sum_le_sum (fun i hi => slope (d i) h (cap i hi))

#print axioms suffixPrice
#print axioms slope
#print axioms arcBound
#print axioms logStep
#print axioms logTotal
#print axioms weightTotal
end LiftThree.ArcBudget
